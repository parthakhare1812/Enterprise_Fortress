import boto3
import datetime
from slack_sdk import WebClient
import os

# Mock limit
BUDGET_LIMIT = 50.0 

def check_costs_and_kill():
    # 1. Connect to AWS Cost Explorer
    ce = boto3.client('ce', region_name='us-east-1')
    
    # Get costs for today
    today = datetime.date.today()
    start = today.strftime('%Y-%m-%d')
    end = (today + datetime.timedelta(days=1)).strftime('%Y-%m-%d')
    
    response = ce.get_cost_and_usage(
        TimePeriod={'Start': start, 'End': end},
        Granularity='DAILY',
        Metrics=['UnblendedCost']
    )
    
    amount = float(response['ResultsByTime'][0]['Total']['UnblendedCost']['Amount'])
    print(f"💰 Current Spend: ${amount}")

    if amount > BUDGET_LIMIT:
        print("🚨 OVER BUDGET! Initiating Kill Protocol...")
        kill_instances()
        send_slack_alert(amount)

def kill_instances():
    ec2 = boto3.resource('ec2', region_name='us-east-1')
    # Find running instances tagged 'Dev'
    instances = ec2.instances.filter(
        Filters=[{'Name': 'instance-state-name', 'Values': ['running']},
                 {'Name': 'tag:Environment', 'Values': ['Dev']}]
    )
    
    for instance in instances:
        print(f"💀 Stopping instance {instance.id}")
        instance.stop()

def send_slack_alert(amount):
    client = WebClient(token=os.environ['SLACK_BOT_TOKEN'])
    client.chat_postMessage(
        channel="#devops-alerts",
        text=f"🔥 FinOps Alert: Daily spend is ${amount}. Dev instances stopped."
    )

if __name__ == "__main__":
    # check_costs_and_kill() # Uncomment to run (requires AWS Creds)
    pass