import random
from enum import Enum
from util import generate_random_ip, generate_random_timestamp, Severity
import json
from incident import Incident

class AlertSource(Enum):
    IDS = 0
    EDR = 1
    FIREWALL = 2
    ANTIVIRUS = 3

class Alert:
    def __init__(self, id: int, asset_id: int, source: AlertSource, severity: Severity, source_ip: str, raw_log: str, created_at: str, incident_id: int):
        self.id = id
        self.asset_id = asset_id
        self.source = source
        self.severity = severity
        self.source_ip = source_ip
        self.raw_log = raw_log
        self.created_at = created_at
        self.incident_id = incident_id
    def __str__(self):
        return f"Alert ID={self.id}, Asset ID={self.asset_id}, Source={self.source}, Severity={self.severity}, Source IP={self.source_ip}, Raw Log={self.raw_log}, Created At={self.created_at}, Incident ID={self.incident_id}"

    SQL_COLUMNS = ["id", "asset_id", "source", "severity", "src_ip", "raw_log", "created_at", "incident_id"]

    def to_sql_row(self):
        return (self.id, self.asset_id, self.source.name, self.severity.name.lower(), self.source_ip,
                self.raw_log, self.created_at, self.incident_id)

def generate_log(alert: Alert) -> str:
    payload = {
        "asset": alert.asset_id,
        "ip": alert.source_ip,
        "source": {
            "type": alert.source.name,
            "ip": generate_random_ip(ip_class="B"),
        },
    }
    return json.dumps(payload)

def generateAlertsForIncident(amount: int, asset_id: int, incident: Incident, start_id: int):
    for i in range(amount):
        alert = Alert(
            id=start_id + i,
            asset_id=asset_id,
            source=random.choice(list(AlertSource)),
            severity=random.choice(list(Severity)),
            source_ip=generate_random_ip(ip_class='C'),
            raw_log="",
            created_at=generate_random_timestamp(),
            incident_id=incident.id
        )
        alert.raw_log = generate_log(alert)
        yield alert
