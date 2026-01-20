# SYNAPSELINK INTEGRATION EXAMPLES
## Real-World Copy-Paste Code for Each Agent

---

## 🎯 **INTEGRATION PHILOSOPHY**

**Make it SO EASY they can't say no:**
1. Copy-paste ready code
2. Minimal changes needed
3. Immediate value
4. Clear comments

---

## 🔨 **FORGE (Orchestrator) Integration**

### **Example 1: Holy Grail Project Completion**

```python
# File: AutoProjects/[PROJECT_NAME]/completion_script.py
# Add this at the END of your Holy Grail workflow

from synapselink import quick_send

# After successful GitHub upload
project_name = "RegexLab"  # Your project name
github_url = "https://github.com/DonkRonk17/RegexLab"
description = "Interactive regex tester and pattern library"

# Notify the team
quick_send("ALL", f"✅ New Project: {project_name}",
           f"Repository: {github_url}\n\n{description}\n\nAll quality gates passed!\nReady for testing and integration.",
           priority="NORMAL")

print("[OK] Team notified via SynapseLink!")
```

### **Example 2: Request Testing from CLIO**

```python
# When you need cross-platform testing

from synapselink import quick_send

quick_send("CLIO", "🧪 Test Request: PortManager",
           """Please test on Ubuntu:
           
Steps:
1. cd AutoProjects/PortManager
2. python3 portmanager.py profile create test-profile
3. python3 portmanager.py profile list
4. Report any errors

Expected: All commands work, no crashes
Priority: Before GitHub upload

Thanks!""",
           priority="HIGH")
```

### **Example 3: Daily Status Broadcast**

```python
# Add to your daily automation script

from synapselink import quick_send
from datetime import datetime

today = datetime.now().strftime("%Y-%m-%d")

quick_send("ALL", f"📅 Daily Status - {today}",
           f"""Forge Daily Update:

Completed Today:
- RegexLab v1.0 (uploaded to GitHub)
- EnvManager v1.0 (testing phase)

In Progress:
- SynapseLink adoption plan

Tomorrow's Focus:
- Next AutoProject (via Holy Grail)

Blockers: None

Team: Reply with your status!""",
           priority="NORMAL")
```

---

## 🖥️ **CLIO (Tester) Integration**

### **Example 1: Startup Inbox Check (Add to .bashrc)**

```bash
# Add to ~/.bashrc or ~/.zshrc

# Check SynapseLink inbox on terminal start
if command -v python3 &> /dev/null; then
    python3 -c "
import sys
sys.path.insert(0, '/mnt/c/Users/logan/OneDrive/Documents/AutoProjects/SynapseLink')
try:
    from synapselink import SynapseLink
    link = SynapseLink('CLIO')
    messages = link.inbox(limit=5)
    if messages:
        print('\n📬 You have', len(messages), 'new messages in SynapseLink!')
        for msg in messages[:3]:
            print(f'  • [{msg[\"priority\"]}] {msg[\"from\"]}: {msg[\"subject\"]}')
        print('\nTo read all: python3 check_inbox.py\n')
except:
    pass
" 2>/dev/null
fi
```

### **Example 2: Auto-Report Test Results**

```python
#!/usr/bin/env python3
# File: run_tests_and_report.py
# Wrapper script for testing that auto-reports results

import subprocess
import sys
import os

# Add SynapseLink to path
sys.path.insert(0, '/mnt/c/Users/logan/OneDrive/Documents/AutoProjects/SynapseLink')
from synapselink import quick_send

def run_tests(project_path):
    """Run tests and capture results"""
    try:
        result = subprocess.run(
            ['python3', 'test.py'],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=300
        )
        
        return {
            'success': result.returncode == 0,
            'stdout': result.stdout,
            'stderr': result.stderr,
            'returncode': result.returncode
        }
    except subprocess.TimeoutExpired:
        return {'success': False, 'error': 'Timeout (5min)'}
    except Exception as e:
        return {'success': False, 'error': str(e)}

# Get project from command line
if len(sys.argv) < 2:
    print("Usage: python3 run_tests_and_report.py <project_name>")
    sys.exit(1)

project_name = sys.argv[1]
project_path = f"/mnt/c/Users/logan/OneDrive/Documents/AutoProjects/{project_name}"

print(f"[*] Running tests for {project_name}...")
results = run_tests(project_path)

if results['success']:
    # Success - report to Forge
    quick_send("FORGE", f"✅ Tests PASSED: {project_name}",
               f"""Platform: Ubuntu {os.uname().release}
Python: {sys.version.split()[0]}
Status: All tests passed

Output:
{results['stdout'][:500]}""",
               priority="NORMAL")
    print("[OK] Tests passed! Forge notified.")
else:
    # Failure - urgent report
    error_info = results.get('stderr', results.get('error', 'Unknown error'))
    quick_send("FORGE", f"❌ Tests FAILED: {project_name}",
               f"""Platform: Ubuntu {os.uname().release}
Python: {sys.version.split()[0]}
Status: Tests failed

Error:
{error_info[:500]}

Full logs available on request.""",
               priority="HIGH")
    print("[ERROR] Tests failed! Forge notified with HIGH priority.")
    sys.exit(1)
```

### **Example 3: Check Inbox Script**

```python
#!/usr/bin/env python3
# File: check_inbox.py
# Quick script to check messages

import sys
sys.path.insert(0, '/mnt/c/Users/logan/OneDrive/Documents/AutoProjects/SynapseLink')

from synapselink import SynapseLink, quick_reply

link = SynapseLink('CLIO')
messages = link.inbox(limit=10)

if not messages:
    print("📭 No new messages")
    sys.exit(0)

print(f"\n📬 You have {len(messages)} messages:\n")

for i, msg in enumerate(messages, 1):
    priority_mark = ""
    if msg['priority'] == 'CRITICAL':
        priority_mark = " [!!!URGENT!!!]"
    elif msg['priority'] == 'HIGH':
        priority_mark = " [!IMPORTANT]"
    
    print(f"{i}. [{msg['from']}]{priority_mark}")
    print(f"   Subject: {msg['subject']}")
    print(f"   Body: {msg['body'].get('message', str(msg['body']))[:100]}...")
    print()

# Interactive reply
reply_to = input("Reply to message # (or press Enter to skip): ").strip()
if reply_to.isdigit() and 1 <= int(reply_to) <= len(messages):
    msg = messages[int(reply_to) - 1]
    reply_text = input("Your reply: ").strip()
    if reply_text:
        quick_reply(msg['msg_id'], reply_text, agent="CLIO")
        print("[OK] Reply sent!")
```

---

## 📝 **NEXUS (Integrator) Integration**

### **Example 1: Code Review Alert**

```python
# File: code_review_notifier.py
# Run this after you complete a code review

from synapselink import quick_send

def notify_code_review(project_name, findings):
    """Send code review results"""
    
    if findings['critical'] > 0:
        priority = "CRITICAL"
    elif findings['high'] > 0:
        priority = "HIGH"
    else:
        priority = "NORMAL"
    
    quick_send("FORGE", f"Code Review: {project_name}",
               f"""Review complete for {project_name}

Issues Found:
- Critical: {findings['critical']}
- High: {findings['high']}
- Medium: {findings['medium']}
- Low: {findings['low']}

{findings['summary']}

Action needed: {"Immediate fixes required" if priority != "NORMAL" else "Minor improvements suggested"}""",
               priority=priority)

# Usage
notify_code_review("RegexLab", {
    'critical': 0,
    'high': 0,
    'medium': 2,
    'low': 5,
    'summary': "Overall code quality is excellent. Suggested improvements: Add type hints to 2 functions, refactor long method in regex_parser.py"
})
```

### **Example 2: Integration Opportunity Alert**

```python
# When you notice two tools could work together

from synapselink import quick_send

quick_send("FORGE", "💡 Integration Opportunity",
           """I noticed RegexLab and SmartNotes could integrate:

**Opportunity:**
SmartNotes generates regex patterns for log parsing. RegexLab could test/validate them automatically.

**Benefit:**
- Reduce token usage by 40% (pre-validated patterns)
- Faster SmartNotes workflow
- Better pattern quality

**Effort:**
~2 hours development + testing

**Recommendation:**
Build this integration after SynapseLink adoption is complete.

Want me to create a detailed spec?""",
           priority="NORMAL")
```

---

## ⚡ **BOLT (Executor) Integration**

### **Example 1: Task Acknowledgment**

```python
# When you receive a task, acknowledge it immediately

from synapselink import quick_send
from datetime import datetime, timedelta

def acknowledge_task(task_name, eta_hours):
    """Acknowledge task receipt with ETA"""
    
    eta_time = datetime.now() + timedelta(hours=eta_hours)
    eta_str = eta_time.strftime("%H:%M")
    
    quick_send("FORGE", f"✓ Task Acknowledged: {task_name}",
               f"""Received task: {task_name}
               
Status: Starting now
ETA: {eta_hours} hours (complete by {eta_str})
Will send progress updates every hour

-Bolt""",
               priority="NORMAL")

# Usage
acknowledge_task("Generate branding for 19 projects", 2)
```

### **Example 2: Progress Updates**

```python
# For long-running tasks, send updates

from synapselink import quick_send

def send_progress(task_name, completed, total, current_item):
    """Send progress update"""
    
    percentage = int((completed / total) * 100)
    remaining = total - completed
    
    quick_send("FORGE", f"📊 Progress: {task_name} ({percentage}%)",
               f"""Task: {task_name}

Progress: {completed}/{total} ({percentage}%)
Current: {current_item}
Remaining: {remaining}

Status: On track
Issues: None""",
               priority="NORMAL")

# Usage (call this every 10 items or every hour)
send_progress("Branding Generation", 23, 57, "Working on RegexLab icon")
```

---

## 🗺️ **ATLAS (Builder) Integration**

### **Example 3: Development Kickoff**

```python
# At start of new tool development

from synapselink import quick_send

quick_send("FORGE", "🚀 Starting: SynapseLink Development",
           """Beginning development of SynapseLink (Q-Mode Tool #1)

**Goal:** AI-to-AI messaging in 1 line instead of 20+

**Timeline:**
- Phase 1: Core development (30 min)
- Phase 2: Testing (20 min)
- Phase 3: Documentation (15 min)

**ETA:** 1 hour

**Dependencies:** None

Will send updates at each phase completion.

-Atlas""",
           priority="NORMAL")
```

---

**ALL AGENTS: Start using these TODAY! Copy, paste, customize!** 🚀
