import random
from analysts import Analyst, generate_analysts
from assets import generate_assets
from asset_vulnerability import generateAssetVulnerabilities
from cve import generateCves
from incident import generate_incident
from alert import generateAlertsForIncident

analysts = list(generate_analysts())
cves = list(generateCves(74))
assets = list(generate_assets())
incidents = []
alerts = []

for i in range(1, 1001):
    incidents.append(generate_incident(i, random.choice(analysts).id, random.choice(cves))) 

for incident in incidents:
    alerts.extend(generateAlertsForIncident(15, random.choice(assets).id, incident, len(alerts) + 1))

asset_vulnerabilities = list(generateAssetVulnerabilities(assets, cves))

with open("analysts.data", "w") as analyst_file:
    for analyst in analysts:
        analyst_file.write(str(analyst) + "\n")

with open("assets.data", "w") as asset_file:
    for asset in assets:
        asset_file.write(str(asset) + "\n")

with open("asset_vulnerabilities.data", "w") as av_file:
    for av in asset_vulnerabilities:
        av_file.write(str(av) + "\n")

with open("cves.data", "w") as cve_file:
    for cve in cves:
        cve_file.write(str(cve) + "\n")

with open("incidents.data", "w") as incident_file:
    for incident in incidents:
        incident_file.write(str(incident) + "\n")

with open("alerts.data", "w") as alert_file:
    for alert in alerts:
        alert_file.write(str(alert) + "\n")
