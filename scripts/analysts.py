from enum import Enum
from random import randint

class AnalystTier(Enum):
    L1 = 1
    L2 = 2
    L3 = 3

class Analyst():
    def __init__(self, id: int, full_name: str, email: str, tier: AnalystTier, db_login: str):
        self.id = id
        self.full_name = full_name
        self.email = email
        self.tier = tier
        self.db_login = db_login

    def __str__(self):
        return f"id={self.id}, {self.tier.name}, {self.full_name}, {self.email}, {self.db_login}"

    SQL_COLUMNS = ["id", "full_name", "email", "tier", "db_login"]

    def to_sql_row(self):
        return (self.id, self.full_name, self.email, self.tier.value, self.db_login)

surnames = ["Pork", "Analyst", "Switch", "Router", "Hub", "Johanson"]

def generate_analysts():
    for i, surname in enumerate(surnames):
        full_name = f"John {surname}"
        email = f"{full_name.replace(' ', '.').lower()}@orangesoc.com"
        tier = AnalystTier(randint(1, 3))
        db_login = full_name.replace(' ', '_').lower()
        yield Analyst(i + 1, full_name, email, tier, db_login)
