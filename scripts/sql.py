from typing import Iterable, TextIO

BATCH_SIZE = 500


def sql_literal(value) -> str:
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, (int, float)):
        return str(value)
    # standard_conforming_strings is on, so only single quotes need escaping
    return "'" + str(value).replace("'", "''") + "'"


def write_inserts(out: TextIO, table: str, columns: list[str], rows: Iterable[tuple]):
    header = f"INSERT INTO public.{table} ({', '.join(columns)}) VALUES\n"
    batch = []

    def flush():
        if batch:
            out.write(header)
            out.write(",\n".join(batch))
            out.write(";\n\n")
            batch.clear()

    for row in rows:
        batch.append("    (" + ", ".join(sql_literal(v) for v in row) + ")")
        if len(batch) >= BATCH_SIZE:
            flush()
    flush()


def write_sequence_reset(out: TextIO, table: str, column: str = "id"):
    out.write(
        f"SELECT pg_catalog.setval('public.{table}_{column}_seq', "
        f"COALESCE((SELECT MAX({column}) FROM public.{table}), 1), "
        f"(SELECT MAX({column}) IS NOT NULL FROM public.{table}));\n"
    )
