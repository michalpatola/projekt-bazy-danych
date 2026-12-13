from enum import Enum
from util import Severity, generate_random_timestamp
import random
import json

class IncidentStatus(Enum):
    NEW = 0
    IN_PROGRESS = 1
    RESOLVED = 2
    CLOSED = 3

class Incident:
    def __init__(self, id: int, title: str, severity: Severity, status: IncidentStatus, opened_at: str, resolved_at: str, analyst_id: int, root_cause_cve: str, timeline: str):
        self.id = id
        self.title = title
        self.severity = severity
        self.status = status
        self.opened_at = opened_at
        self.resolved_at = resolved_at
        self.analyst_id = analyst_id
        self.root_cause_cve = root_cause_cve
        self.timeline = timeline
    def __str__(self):
        return f"Incident ID={self.id}, Title={self.title}, Severity={self.severity}, Status={self.status}, Opened At={self.opened_at}, Resolved At={self.resolved_at}, Analyst ID={self.analyst_id}, Root Cause CVE={self.root_cause_cve}, Timeline={self.timeline}"

    SQL_COLUMNS = ["id", "title", "severity", "status", "opened_at", "resolved_at", "analyst_id", "root_cause_cve", "timeline"]

    def to_sql_row(self):
        return (self.id, self.title, self.severity.name.lower(), self.status.name.lower(), self.opened_at,
                self.resolved_at, self.analyst_id, self.root_cause_cve, self.timeline)

def generate_timeline(timestamps, event_count):
    events = [
        {"timestamp": timestamps[0], "description": "Incident detected"},
        {"timestamp": timestamps[1], "description": "Incident investigated"},
        {"timestamp": timestamps[2], "description": "Incident resolved"},
    ]
    return json.dumps(events[:event_count])

def generate_incident(id, analyst_id, cve):
    timestamps = [generate_random_timestamp() for _ in range(3)]
    timestamps.sort()
    status = random.choice(list(IncidentStatus))
    is_resolved = status in (IncidentStatus.RESOLVED, IncidentStatus.CLOSED)
    event_count = 3 if is_resolved else (2 if status == IncidentStatus.IN_PROGRESS else 1)
    return Incident(
        id=id,
        title=f"Incident {id}",
        severity=random.choice(list(Severity)),
        status=status,
        opened_at=timestamps[0],
        resolved_at=timestamps[2] if is_resolved else None,
        analyst_id=analyst_id,
        root_cause_cve=cve.cve_id,
        timeline=generate_timeline(timestamps, event_count)
    )
