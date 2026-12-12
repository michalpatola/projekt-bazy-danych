import random

class CVE:
    def __init__(self, cve_id: str, cvss: float, published: str, description: str):
        self.cve_id = cve_id
        self.cvss = cvss
        self.published = published
        self.description = description
    def __str__(self):
        return f"CVE ID={self.cve_id}, CVSS={self.cvss}, Published={self.published}, Description={self.description}"

def generateCveId(year):
    return f"CVE-{year}-{random.randint(1000, 9999)}"
def generateCvss():
    return round(random.uniform(0, 10), 1)

def generatePublished(year):
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    return f"{year}-{month:02d}-{day:02d}"

descriptions = [
    "Critical vulnerability",
    "Privilege escalation",
    "Remote code execution",
    "Denial of service",
    "Information disclosure",
    "Authentication bypass",
    "Code injection"
]

def generateCves(amount):
    result = []
    for _ in range(amount):
        year = random.randint(2000, 2024)
        yield CVE(
            cve_id=generateCveId(year),
            cvss=generateCvss(),
            published=generatePublished(year),
            description=random.choice(descriptions)
        )
