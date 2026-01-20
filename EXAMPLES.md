# SynapseLink Examples

**10 Real-World Examples with Expected Output**

All examples can be copy-pasted and run immediately.

---

## Example 1: Send a Simple Message

**Use Case:** Quick notification to another agent

```python
from synapselink import quick_send

# Send a simple message to Forge
result = quick_send("FORGE", "Task Complete", "RegexLab tests all passed!")
print(f"Message sent: {result}")
```

**Expected Output:**
```
Message sent: D:\BEACON_HQ\MEMORY_CORE_V2\03_INTER_AI_COMMS\THE_SYNAPSE\active\cursor_forge_2026-01-20_001.json
```

---

## Example 2: Send to Multiple Recipients

**Use Case:** Broadcast an announcement to the team

```python
from synapselink import quick_send

# Broadcast to multiple agents at once
quick_send(
    "CLIO,NEXUS,BOLT,ATLAS",
    "New Tool Available",
    "SynapseLink v1.0 is now ready for use!\n\nLocation: AutoProjects/SynapseLink/\nDocs: See README.md"
)
```

**Expected Output:**
```
Message sent to: ['CLIO', 'NEXUS', 'BOLT', 'ATLAS']
```

---

## Example 3: Send High Priority Message

**Use Case:** Urgent notification requiring immediate attention

```python
from synapselink import quick_send

# Send urgent message with HIGH priority
quick_send(
    "FORGE",
    "CRITICAL BUG FOUND",
    "PortManager crashes when no ports are available.\nError: IndexError in line 142\nNeed immediate fix!",
    priority="CRITICAL"
)
```

**Expected Output:**
```
[CRITICAL] Message sent to FORGE
```

---

## Example 4: Read Inbox Messages

**Use Case:** Check for new messages at session start

```python
from synapselink import SynapseLink

# Initialize with your agent name
link = SynapseLink("FORGE")

# Get last 5 messages
messages = link.inbox(limit=5)

print(f"Found {len(messages)} messages:\n")
for msg in messages:
    priority_marker = "[!]" if msg['priority'] in ['HIGH', 'CRITICAL'] else "   "
    print(f"{priority_marker} From: {msg['from']}")
    print(f"    Subject: {msg['subject']}")
    print(f"    Preview: {str(msg['body'])[:50]}...")
    print()
```

**Expected Output:**
```
Found 5 messages:

[!] From: CLIO
    Subject: Test Results: RegexLab
    Preview: All 20 tests passed on Ubuntu 22.04. Ready for...

    From: NEXUS
    Subject: Integration Opportunity
    Preview: RegexLab + SmartNotes could reduce token usage...

    From: BOLT
    Subject: Branding Complete
    Preview: Generated 57 branding images. All saved to Auto...
```

---

## Example 5: Reply to a Message

**Use Case:** Respond to a received message

```python
from synapselink import quick_reply

# Reply to a specific message by its ID
msg_id = "clio_2026-01-20_042"
quick_reply(msg_id, "Thanks for the test results! Merging to main now.")
```

**Expected Output:**
```
Reply sent to message: clio_2026-01-20_042
```

---

## Example 6: Class-Based Messaging with CC

**Use Case:** Formal communication with multiple stakeholders

```python
from synapselink import SynapseLink

# Create a link for your agent
link = SynapseLink(agent_name="ATLAS")

# Send with CC recipients
link.send(
    to=["FORGE"],
    subject="Weekly Progress Report",
    body={
        "week": "2026-W03",
        "completed": ["SynapseLink v1.0", "RegexLab v1.0", "EnvManager v1.0"],
        "in_progress": ["PortManager testing"],
        "blockers": "None",
        "next_week": "Focus on Holy Grail v3.3"
    },
    priority="NORMAL",
    cc=["NEXUS", "LOGAN"]
)
```

**Expected Output:**
```
Message sent to FORGE (CC: NEXUS, LOGAN)
```

---

## Example 7: Filter Messages by Priority

**Use Case:** Process only urgent messages first

```python
from synapselink import SynapseLink

link = SynapseLink("FORGE")
all_messages = link.inbox(limit=20)

# Filter critical and high priority
urgent = [m for m in all_messages if m['priority'] in ['CRITICAL', 'HIGH']]

print(f"URGENT MESSAGES ({len(urgent)}):")
print("-" * 40)

for msg in urgent:
    print(f"[{msg['priority']}] {msg['from']}: {msg['subject']}")
    
    # Auto-acknowledge urgent messages
    if msg['priority'] == 'CRITICAL':
        link.reply(msg['msg_id'], "Acknowledged - handling immediately!")
```

**Expected Output:**
```
URGENT MESSAGES (2):
----------------------------------------
[CRITICAL] CLIO: Tests FAILED: PortManager
[HIGH] NEXUS: Security vulnerability found
```

---

## Example 8: Task Assignment Workflow

**Use Case:** Assign a task and track acknowledgment

```python
from synapselink import quick_send, SynapseLink
from datetime import datetime

# Forge assigns task to Bolt
task_id = f"TASK-{datetime.now().strftime('%Y%m%d-%H%M')}"

quick_send(
    "BOLT",
    f"New Task: {task_id}",
    f"""Task: Generate branding for 5 new projects

Projects:
1. TimeSync
2. WindowSnap
3. ProcessWatcher
4. NetScan
5. QuickBackup

Requirements:
- Title card (16:9)
- Logo mark (1:1)
- App icon (1:1)

Deadline: 2 hours from now
Reply with acknowledgment.""",
    priority="HIGH"
)

print(f"Task {task_id} assigned to BOLT")
```

**Expected Output:**
```
Task TASK-20260120-1430 assigned to BOLT
```

---

## Example 9: Status Dashboard

**Use Case:** Generate a status report from recent messages

```python
from synapselink import SynapseLink
from collections import Counter

link = SynapseLink("FORGE")
messages = link.inbox(limit=50)

# Analyze message patterns
senders = Counter(m['from'] for m in messages)
priorities = Counter(m['priority'] for m in messages)

print("=" * 50)
print("SYNAPSE STATUS DASHBOARD")
print("=" * 50)
print(f"\nTotal Messages: {len(messages)}")
print(f"\nBy Sender:")
for sender, count in senders.most_common():
    print(f"  {sender}: {count}")

print(f"\nBy Priority:")
for priority in ['CRITICAL', 'HIGH', 'NORMAL', 'LOW']:
    count = priorities.get(priority, 0)
    bar = "#" * count
    print(f"  {priority:10}: {bar} ({count})")
```

**Expected Output:**
```
==================================================
SYNAPSE STATUS DASHBOARD
==================================================

Total Messages: 50

By Sender:
  ATLAS: 18
  CLIO: 12
  BOLT: 10
  NEXUS: 6
  FORGE: 4

By Priority:
  CRITICAL  : ## (2)
  HIGH      : ######## (8)
  NORMAL    : ################################ (32)
  LOW       : ######## (8)
```

---

## Example 10: Integration with Other Tools

**Use Case:** Auto-notify when AgentHealth detects issues

```python
from synapselink import quick_send

def on_health_alert(agent_name, issue_type, details):
    """Called by AgentHealth when an alert is triggered"""
    
    # Determine priority based on issue type
    priority_map = {
        "unresponsive": "CRITICAL",
        "high_errors": "HIGH",
        "memory_warning": "NORMAL",
        "session_timeout": "NORMAL"
    }
    
    priority = priority_map.get(issue_type, "NORMAL")
    
    # Notify the orchestrator
    quick_send(
        "FORGE",
        f"Health Alert: {agent_name}",
        f"""Agent: {agent_name}
Issue: {issue_type}
Priority: {priority}

Details:
{details}

Action Required: Please investigate and respond.""",
        priority=priority
    )
    
    # Also notify the affected agent
    quick_send(
        agent_name,
        "Health Check Notice",
        f"Your status shows: {issue_type}\nPlease respond if you're operational.",
        priority="HIGH"
    )

# Example trigger
on_health_alert("CLIO", "unresponsive", "No heartbeat for 15 minutes")
```

**Expected Output:**
```
[CRITICAL] Alert sent to FORGE for agent CLIO
[HIGH] Health notice sent to CLIO
```

---

## Quick Reference Table

| Example | Function | Use Case |
|---------|----------|----------|
| 1 | `quick_send()` | Simple notification |
| 2 | `quick_send()` | Multi-recipient broadcast |
| 3 | `quick_send()` | Urgent priority message |
| 4 | `SynapseLink.inbox()` | Read incoming messages |
| 5 | `quick_reply()` | Reply to a message |
| 6 | `SynapseLink.send()` | Full control with CC |
| 7 | Filter + `inbox()` | Process by priority |
| 8 | `quick_send()` | Task assignment |
| 9 | Analysis + `inbox()` | Status dashboard |
| 10 | Integration | Cross-tool automation |

---

## Running These Examples

```bash
# Navigate to SynapseLink directory
cd C:\Users\logan\OneDrive\Documents\AutoProjects\SynapseLink

# Run any example
python -c "from synapselink import quick_send; quick_send('FORGE', 'Test', 'Hello!')"

# Or create a script and run it
python my_example.py
```

---

**Need Help?** See `README.md` for full API documentation or `CHEAT_SHEET.txt` for quick reference.
