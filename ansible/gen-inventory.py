#!/usr/bin/env python3
"""Generate Ansible inventory from cloud provider API."""
import json
import subprocess

def get_instances():
    result = subprocess.run(
        ["aws", "ec2", "describe-instances",
         "--filters", "Name=tag:Environment,Values=production"],
        capture_output=True, text=True
    )
    return json.loads(result.stdout)

if __name__ == "__main__":
    instances = get_instances()
    for r in instances.get("Reservations", []):
        for i in r["Instances"]:
            name = next((t["Value"] for t in i.get("Tags", []) if t["Key"] == "Name"), "unknown")
            print(f"{name} ansible_host={i['PrivateIpAddress']}")
