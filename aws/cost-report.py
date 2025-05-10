#!/usr/bin/env python3
"""Generate monthly AWS cost report and send via email."""
import boto3
import json
from datetime import datetime, timedelta

def get_monthly_costs():
    client = boto3.client('ce', region_name='eu-west-1')
    end = datetime.now().strftime('%Y-%m-%d')
    start = (datetime.now().replace(day=1)).strftime('%Y-%m-%d')

    response = client.get_cost_and_usage(
        TimePeriod={'Start': start, 'End': end},
        Granularity='DAILY',
        Metrics=['UnblendedCost'],
        GroupBy=[
            {'Type': 'DIMENSION', 'Key': 'SERVICE'}
        ]
    )

    costs = {}
    for result in response['ResultsByTime']:
        for group in result['Groups']:
            service = group['Keys'][0]
            amount = float(group['Metrics']['UnblendedCost']['Amount'])
            costs[service] = costs.get(service, 0) + amount

    return dict(sorted(costs.items(), key=lambda x: x[1], reverse=True))

if __name__ == '__main__':
    costs = get_monthly_costs()
    total = sum(costs.values())
    print(f"AWS Cost Report - {datetime.now().strftime('%B %Y')}")
    print(f"{'='*50}")
    for service, amount in costs.items():
        if amount > 0.01:
            print(f"  {service:<35} ${amount:>8.2f}")
    print(f"{'='*50}")
    print(f"  {'TOTAL':<35} ${total:>8.2f}")
