#!/usr/bin/env python3
"""
SynapseLink Adoption Dashboard
Real-time metrics for measuring team adoption and usage
"""

import json
import sys
from pathlib import Path
from datetime import datetime, timedelta
from collections import defaultdict

# Synapse paths (try both)
SYNAPSE_PATHS = [
    Path("D:/BEACON_HQ/MEMORY_CORE_V2/03_INTER_AI_COMMS/THE_SYNAPSE/active"),
    Path("/mnt/d/BEACON_HQ/MEMORY_CORE_V2/03_INTER_AI_COMMS/THE_SYNAPSE/active"),
]

def find_synapse_dir():
    """Find the active Synapse directory"""
    for path in SYNAPSE_PATHS:
        if path.exists():
            return path
    print("[ERROR] Synapse directory not found!")
    sys.exit(1)

def analyze_adoption(days=7):
    """Generate comprehensive adoption metrics"""
    
    synapse_dir = find_synapse_dir()
    
    # Data structures
    messages_by_agent = defaultdict(int)
    messages_by_day = defaultdict(int)
    messages_by_priority = defaultdict(int)
    recent_messages = []
    total_messages = 0
    
    # Analyze all messages
    cutoff_date = datetime.now() - timedelta(days=days)
    
    for msg_file in synapse_dir.glob("*.json"):
        try:
            with open(msg_file, encoding='utf-8') as f:
                msg = json.load(f)
            
            # Extract data
            sender = msg.get('from', 'UNKNOWN')
            timestamp_str = msg.get('timestamp', '')
            try:
                timestamp = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
            except:
                continue
            
            # Only count messages within time window
            if timestamp < cutoff_date:
                continue
            
            date = timestamp.date()
            priority = msg.get('priority', 'NORMAL')
            subject = msg.get('subject', 'No Subject')
            
            # Aggregate metrics
            messages_by_agent[sender] += 1
            messages_by_day[str(date)] += 1
            messages_by_priority[priority] += 1
            total_messages += 1
            
            # Store recent messages
            recent_messages.append({
                'timestamp': timestamp,
                'from': sender,
                'subject': subject,
                'priority': priority
            })
            
        except Exception as e:
            continue
    
    # Sort recent messages
    recent_messages.sort(key=lambda x: x['timestamp'], reverse=True)
    
    return {
        'total_messages': total_messages,
        'messages_by_agent': dict(messages_by_agent),
        'messages_by_day': dict(messages_by_day),
        'messages_by_priority': dict(messages_by_priority),
        'recent_messages': recent_messages[:10],
        'days_analyzed': days
    }

def print_dashboard(metrics):
    """Print beautiful dashboard"""
    
    print("\n" + "=" * 70)
    print(" " * 15 + "SYNAPSELINK ADOPTION DASHBOARD")
    print("=" * 70)
    
    # Header stats
    print(f"\n[OVERVIEW] Last {metrics['days_analyzed']} days")
    print(f"  Total Messages: {metrics['total_messages']}")
    
    # Agent adoption
    total_agents = 5  # Forge, CLIO, Nexus, Bolt, Atlas
    active_agents = len(metrics['messages_by_agent'])
    adoption_rate = (active_agents / total_agents) * 100
    
    print(f"  Active Agents: {active_agents}/{total_agents} ({adoption_rate:.0f}%)")
    
    # Goal tracking
    if adoption_rate >= 80:
        print("  [OK] EXCEEDING TARGET! (80%+ adoption)")
    elif adoption_rate >= 60:
        print("  [WARN] Approaching target (need 80%+)")
    else:
        print("  [!] BELOW TARGET (need 80%+ adoption)")
    
    # Messages by agent
    print("\n" + "-" * 70)
    print("MESSAGES BY AGENT")
    print("-" * 70)
    
    sorted_agents = sorted(metrics['messages_by_agent'].items(), 
                          key=lambda x: x[1], reverse=True)
    
    for rank, (agent, count) in enumerate(sorted_agents, 1):
        # Create bar chart
        bar_length = int((count / max(metrics['messages_by_agent'].values())) * 30)
        bar = "[" + "=" * bar_length + " " * (30 - bar_length) + "]"
        
        # Medal for top 3
        medal = ""
        if rank == 1:
            medal = "[1st]"
        elif rank == 2:
            medal = "[2nd]"
        elif rank == 3:
            medal = "[3rd]"
        
        print(f"  {medal:6s} {agent:20s} {bar} {count:3d} msgs")
    
    # Messages by day
    print("\n" + "-" * 70)
    print("MESSAGES BY DAY")
    print("-" * 70)
    
    sorted_days = sorted(metrics['messages_by_day'].items())
    for date, count in sorted_days[-7:]:  # Last 7 days
        bar_length = int((count / max(metrics['messages_by_day'].values(), default=1)) * 40)
        bar = "[" + "=" * bar_length + " " * (40 - bar_length) + "]"
        print(f"  {date:12s} {bar} {count:3d} msgs")
    
    # Average per day
    if sorted_days:
        avg_per_day = metrics['total_messages'] / len(sorted_days)
        print(f"\n  Average: {avg_per_day:.1f} messages/day")
    
    # Messages by priority
    print("\n" + "-" * 70)
    print("MESSAGES BY PRIORITY")
    print("-" * 70)
    
    for priority in ['CRITICAL', 'HIGH', 'NORMAL', 'LOW']:
        count = metrics['messages_by_priority'].get(priority, 0)
        if count > 0:
            percentage = (count / metrics['total_messages']) * 100
            print(f"  {priority:10s}: {count:3d} ({percentage:5.1f}%)")
    
    # Recent messages
    print("\n" + "-" * 70)
    print("RECENT MESSAGES (Last 10)")
    print("-" * 70)
    
    for msg in metrics['recent_messages']:
        time_str = msg['timestamp'].strftime("%m-%d %H:%M")
        priority_marker = ""
        if msg['priority'] == 'CRITICAL':
            priority_marker = "[!!!]"
        elif msg['priority'] == 'HIGH':
            priority_marker = "[!]"
        
        subject_truncated = msg['subject'][:40] + "..." if len(msg['subject']) > 40 else msg['subject']
        print(f"  {time_str} {priority_marker:6s} {msg['from']:20s} {subject_truncated}")
    
    # Recommendations
    print("\n" + "-" * 70)
    print("RECOMMENDATIONS")
    print("-" * 70)
    
    all_agents = {'CURSOR_FORGE', 'CLI_CLIO', 'VSCODE_NEXUS', 'BOLT_EXECUTOR', 'CURSOR_FORGE'}
    active_agent_names = set(metrics['messages_by_agent'].keys())
    inactive_agents = all_agents - active_agent_names
    
    if inactive_agents:
        print("  [ACTION] Inactive agents detected:")
        for agent in inactive_agents:
            print(f"    - {agent}: Send onboarding message!")
    
    if metrics['total_messages'] < 10:
        print("  [ACTION] Low message volume - encourage more usage")
    
    if adoption_rate < 80:
        print("  [ACTION] Below 80% adoption - increase training/support")
    
    if adoption_rate >= 80:
        print("  [OK] Great adoption! Keep it up!")
    
    print("\n" + "=" * 70 + "\n")

def generate_report(metrics, output_file="ADOPTION_REPORT.txt"):
    """Generate text report for Logan"""
    
    report = f"""SYNAPSELINK ADOPTION REPORT
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Period: Last {metrics['days_analyzed']} days

SUMMARY
-------
Total Messages: {metrics['total_messages']}
Active Agents: {len(metrics['messages_by_agent'])}/5 ({(len(metrics['messages_by_agent'])/5)*100:.0f}%)
Target: 80%+ adoption

AGENT BREAKDOWN
---------------
"""
    
    for agent, count in sorted(metrics['messages_by_agent'].items(), key=lambda x: x[1], reverse=True):
        report += f"{agent}: {count} messages\n"
    
    report += f"""
DAILY ACTIVITY
--------------
"""
    for date, count in sorted(metrics['messages_by_day'].items()):
        report += f"{date}: {count} messages\n"
    
    report += f"""
STATUS
------
"""
    adoption_rate = (len(metrics['messages_by_agent']) / 5) * 100
    if adoption_rate >= 80:
        report += "[OK] EXCEEDING TARGET!\n"
    else:
        report += f"[WARN] Below target ({adoption_rate:.0f}% vs 80% target)\n"
    
    # Write to file
    with open(output_file, 'w') as f:
        f.write(report)
    
    return output_file

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="SynapseLink Adoption Dashboard")
    parser.add_argument("--days", type=int, default=7, help="Number of days to analyze")
    parser.add_argument("--report", action="store_true", help="Generate text report")
    
    args = parser.parse_args()
    
    try:
        metrics = analyze_adoption(days=args.days)
        print_dashboard(metrics)
        
        if args.report:
            report_file = generate_report(metrics)
            print(f"[OK] Report saved to: {report_file}")
    
    except Exception as e:
        print(f"[ERROR] Dashboard failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
