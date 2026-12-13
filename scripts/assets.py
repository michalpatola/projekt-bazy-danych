from random import randint

class Asset:
    def __init__(self, id: int, hostname: str, ip: str, os: str, department: str, criticality: int):
        self.id = id
        self.hostname = hostname
        self.ip = ip
        self.os = os
        self.department = department
        self.criticality = criticality
    
    def __str__(self):
        return f"id={self.id}, criticality={self.criticality}, {self.hostname}, {self.ip}, {self.os}, {self.department}"

    SQL_COLUMNS = ["id", "hostname", "ip", "os", "department", "criticality"]

    def to_sql_row(self):
        return (self.id, self.hostname, self.ip, self.os, self.department, self.criticality)
    
departments = ["IT", "HR", "Finance", "SOC", "Sales", "R&D"]
network_device_os = ["Cisco IOS", "Red Hat", "PAN-OS"]
host_os = ["Windows", "Ubuntu", "macOS"]
host_hostname = ["host1", "host2", "host3", "host4", "host5"]
network_device_hostname = ["SwitchFloor1North", "SwitchFloor1South", "SwitchFloor2North", "SwitchFloor2South", "RouterFloor1", "RouterFloor2", "FWIngress", "FWEgress"]

def generate_assets():
    for i, hostname in enumerate(host_hostname):
        yield Asset(
            id=i + 1,
            hostname=hostname,
            ip=f"192.168.1.{i+1}",
            os=host_os[i % len(host_os)],
            department=departments[i % len(departments)],
            criticality=randint(1, 5)
        )
    for i, hostname in enumerate(network_device_hostname):
        yield Asset(
            id=i + 1 + len(host_hostname),
            hostname=hostname,
            ip=f"10.0.0.{i+1}",
            os=network_device_os[i % len(network_device_os)],
            department=departments[i % len(departments)],
            criticality=randint(1, 5)
        )
