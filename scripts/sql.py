from typing import Iterable, TextIO


def sql_literal(value) -> str:
    if value is None:
        return "NULL"
    if isinstance(value, (int, float)):
        return str(value)
    # standard_conforming_strings is on, so only single quotes need escaping
    return "'" + str(value).replace("'", "''") + "'"


def write_inserts(out: TextIO, table: str, columns: list[str], rows: Iterable[tuple]):
    for row in rows:
        values = ", ".join(sql_literal(v) for v in row)
        out.write(f"INSERT INTO public.{table} ({', '.join(columns)}) VALUES ({values});\n")
    out.write("\n")


def write_sequence_reset(out: TextIO, table: str):
    out.write(f"SELECT pg_catalog.setval('public.{table}_id_seq', (SELECT MAX(id) FROM public.{table}));\n")
