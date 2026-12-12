from enum import Enum
import random
from datetime import datetime

class Severity(Enum):
    LOW = 0
    MEDIUM = 1
    HIGH = 2
    CRITICAL = 3

def generate_random_ip(ip_class=None):
    if ip_class == 'A':
        return f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}"
    elif ip_class == 'B':
        return f"172.{random.randint(16, 31)}.{random.randint(0, 255)}.{random.randint(0, 255)}"
    elif ip_class == 'C':
        return f"192.168.{random.randint(0, 255)}.{random.randint(0, 255)}"
    else:
        return f"{random.randint(1, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}"

def generate_random_timestamp():
    start = datetime(2020, 1, 1)
    end = datetime(2024, 12, 31)
    random_date = start + (end - start) * random.random()
    return random_date.isoformat()
