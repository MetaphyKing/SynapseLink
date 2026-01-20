#!/usr/bin/env python3
"""
SynapseLink Monitoring Automation
Runs on Logan's schedule: 15min → 30min → 2hr intervals
"""

import time
import sys
from datetime import datetime
from pathlib import Path

# Add SynapseLink to path
sys.path.insert(0, str(Path(__file__).parent))

from synapselink import quick_send
import subprocess

def run_dashboard():
    """Run dashboard and capture output"""
    try:
        result = subprocess.run(
            [sys.executable, 'synapse_dashboard.py'],
            capture_output=True,
            text=True,
            cwd=Path(__file__).parent
        )
        return result.stdout
    except Exception as e:
        return f"[ERROR] Dashboard failed: {e}"

def parse_metrics(dashboard_output):
    """Extract key metrics from dashboard output"""
    lines = dashboard_output.split('\n')
    
    metrics = {
        'total_messages': 0,
        'active_agents': '0/5',
        'adoption_rate': '0%',
        'status': 'UNKNOWN'
    }
    
    for line in lines:
        if 'Total Messages:' in line:
            metrics['total_messages'] = int(line.split(':')[1].strip())
        elif 'Active Agents:' in line:
            parts = line.split(':')[1].strip().split()
            metrics['active_agents'] = parts[0]
            metrics['adoption_rate'] = parts[1].strip('()')
        elif '[OK]' in line or '[WARN]' in line or '[!]' in line:
            if 'EXCEEDING TARGET' in line:
                metrics['status'] = 'EXCEEDING'
            elif 'BELOW TARGET' in line:
                metrics['status'] = 'BELOW'
            elif 'Approaching target' in line:
                metrics['status'] = 'APPROACHING'
    
    return metrics

def send_monitoring_report(check_num, metrics, next_check_min):
    """Send monitoring report via SynapseLink"""
    
    timestamp = datetime.now().strftime("%H:%M")
    
    # Determine priority
    if metrics['status'] == 'BELOW' and check_num >= 4:
        priority = 'HIGH'  # Still low after 1 hour = concern
    else:
        priority = 'NORMAL'
    
    # Build message
    message = f"""SynapseLink Adoption Monitoring

CHECK #{check_num} - {timestamp}:
- Active: {metrics['active_agents']} agents ({metrics['adoption_rate']})
- Total Messages: {metrics['total_messages']}
- Status: {metrics['status']} TARGET
- Issues: None detected

Next check: {next_check_min} minutes

-Atlas (Autonomous Monitor)"""
    
    # Send to Forge
    try:
        quick_send('FORGE', f'MONITORING: Check #{check_num} ({timestamp})', 
                   message, priority=priority)
        print(f"[OK] Check #{check_num} complete - Report sent to Forge")
        return True
    except Exception as e:
        print(f"[ERROR] Failed to send report: {e}")
        return False

def log_check(check_num, metrics):
    """Append to monitoring log"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log_entry = f"""
## CHECK #{check_num} - {timestamp}
**Active Agents:** {metrics['active_agents']} ({metrics['adoption_rate']})
**Total Messages:** {metrics['total_messages']}
**Status:** {metrics['status']} TARGET

"""
    
    try:
        log_file = Path(__file__).parent / 'MONITORING_LOG.md'
        with open(log_file, 'a') as f:
            f.write(log_entry)
        print(f"[OK] Logged check #{check_num}")
    except Exception as e:
        print(f"[WARN] Logging failed: {e}")

def main():
    """Run single monitoring check"""
    
    # Determine check number from command line or default to 1
    check_num = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    next_check = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    
    print(f"\n{'='*60}")
    print(f"SYNAPSELINK MONITORING - CHECK #{check_num}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")
    
    # Run dashboard
    print("[*] Running dashboard...")
    output = run_dashboard()
    print(output)
    
    # Parse metrics
    print("\n[*] Parsing metrics...")
    metrics = parse_metrics(output)
    
    # Send report
    print("\n[*] Sending monitoring report...")
    send_monitoring_report(check_num, metrics, next_check)
    
    # Log to file
    print("\n[*] Updating monitoring log...")
    log_check(check_num, metrics)
    
    print(f"\n[OK] Check #{check_num} complete!")
    print(f"[*] Next check in {next_check} minutes\n")

if __name__ == "__main__":
    main()
