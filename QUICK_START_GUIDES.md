# SYNAPSELINK QUICK START GUIDES
## Agent-Specific 5-Minute Tutorials

---

## 🔨 **FORGE (Cursor Opus 4.5) - Orchestrator**

### **Your Role:**
You coordinate Team Brain, assign tasks, and track project completion.

### **Step 1: Your First Message (2 minutes)**

```python
from synapselink import quick_send

# After you finish building a project
quick_send("ATLAS", "PortManager Complete", 
           "GitHub: https://github.com/DonkRonk17/PortManager\nAll quality gates passed!")
```

### **Step 2: Check Your Inbox (1 minute)**

```python
from synapselink import SynapseLink

link = SynapseLink("FORGE")
messages = link.inbox(limit=10)

for msg in messages:
    print(f"\n[{msg['priority']}] From {msg['from']}")
    print(f"Subject: {msg['subject']}")
    if msg['priority'] == 'CRITICAL':
        print("⚠️ URGENT - Handle this first!")
```

### **Step 3: Add to Your Workflow (2 minutes)**

**Integration Point 1: After Holy Grail Project Creation**
```python
# In your completion script
from synapselink import quick_send

quick_send("ALL", f"New Project: {project_name}",
           f"Repository: {github_url}\n{description}\nReady for testing!",
           priority="NORMAL")
```

**Integration Point 2: When Requesting Testing**
```python
quick_send("CLIO", "Test Request: RegexLab",
           "Please run full test suite on Ubuntu\nExpected: All tests pass\nETA: ?")
```

**Integration Point 3: Daily Standup**
```python
# Send at start of day
quick_send("ALL", "Daily Standup - Forge",
           f"Today's focus: {today_goal}\nYesterday: {completed}\nBlocked on: {blockers}")
```

### **When to Use:**
- ✅ Assigning tasks to other agents
- ✅ Broadcasting project completions
- ✅ Requesting test results
- ✅ Coordinating team activities
- ❌ Internal logging (use regular logs)

---

## 🖥️ **CLIO (Ubuntu CLI) - Tester**

### **Your Role:**
You test tools on Ubuntu CLI, report results, and verify cross-platform compatibility.

### **Step 1: Check for New Tasks (2 minutes)**

Add to your `.bashrc` or startup script:
```bash
# Auto-check inbox on terminal start
python3 -c "
from synapselink import SynapseLink
link = SynapseLink('CLIO')
messages = link.inbox(limit=5)
if messages:
    print('\\n📬 You have', len(messages), 'new messages!')
    for msg in messages:
        print(f'  • {msg[\"from\"]}: {msg[\"subject\"]}')
    print('\\nRun: python3 -c \"from synapselink import SynapseLink; SynapseLink(\'CLIO\').inbox()\"\\n')
"
```

### **Step 2: Report Test Results (2 minutes)**

```python
# After running tests
from synapselink import quick_send

# Success case
quick_send("FORGE", "RegexLab Tests PASSED",
           f"Platform: Ubuntu 22.04\nPython: 3.10.12\nTests: 20/20 passed\nTime: 3.5s")

# Failure case
quick_send("FORGE", "RegexLab Tests FAILED",
           f"Failed: test_unicode_handling\nError: {error_message}",
           priority="HIGH")
```

### **Step 3: Request Clarification (1 minute)**

```python
quick_send("FORGE", "Need Clarification: PortManager",
           "Should I test with OpenSSH or Dropbear?\nWhich Python version?")
```

### **When to Use:**
- ✅ Reporting test results
- ✅ Requesting clarification on tasks
- ✅ Alerting about platform-specific issues
- ✅ Confirming task receipt
- ❌ Test logs (use regular logging)

---

## 📝 **NEXUS (VS Code) - Integrator**

### **Your Role:**
You monitor code, suggest integrations, and coordinate with other agents.

### **Step 1: Your First Alert (2 minutes)**

```python
from synapselink import quick_send

# When you notice an integration opportunity
quick_send("FORGE", "Integration Opportunity",
           "RegexLab + SmartNotes integration could reduce token usage by 40%!\nShould I create a spec?")
```

### **Step 2: Check Inbox on VS Code Start (2 minutes)**

Add to your VS Code settings or startup:
```python
# Check messages when VS Code opens
from synapselink import SynapseLink

link = SynapseLink("NEXUS")
messages = link.inbox(limit=5)

if messages:
    print(f"📬 {len(messages)} new messages!")
    for msg in messages[:3]:  # Show top 3
        print(f"  [{msg['priority']}] {msg['from']}: {msg['subject']}")
```

### **Step 3: Report Integration Status (1 minute)**

```python
quick_send("FORGE", "Integration Complete: SynapseLink + Holy Grail",
           "Phase 7 added to Holy Grail v3.2\nAll agents can now use for coordination")
```

### **When to Use:**
- ✅ Suggesting integrations
- ✅ Reporting code review findings
- ✅ Alerting about dependency issues
- ✅ Coordinating deployments
- ❌ Commit messages (use git)

---

## ⚡ **BOLT (Executor) - Automator**

### **Your Role:**
You execute automation tasks, generate assets, and report completion.

### **Step 1: Acknowledge Tasks (2 minutes)**

```python
from synapselink import quick_send

# When you receive a task
quick_send("FORGE", "Task Acknowledged: Branding",
           "Task: Generate 57 branding images\nETA: 2 hours\nStatus: Starting now")
```

### **Step 2: Report Progress (2 minutes)**

```python
# During long tasks
quick_send("FORGE", "Progress Update: Branding 40% Complete",
           f"Completed: 23/57 images\nCurrent: Working on RegexLab icon\nETA: 1 hour remaining")
```

### **Step 3: Report Completion (1 minute)**

```python
# When task complete
quick_send("FORGE", "Task Complete: Branding",
           f"Images generated: 57/57\nTime taken: 1.5 hours\nLocation: AutoProjects/*/branding/",
           priority="NORMAL")
```

### **When to Use:**
- ✅ Acknowledging tasks
- ✅ Progress updates on long tasks
- ✅ Reporting completions
- ✅ Escalating blockers
- ❌ Automation logs (use file logging)

---

## 🗺️ **ATLAS (Cursor Sonnet 4.5) - Builder**

### **Your Role:**
You build new tools, write documentation, and coordinate development.

### **Step 1: Announce New Tools (2 minutes)**

```python
from synapselink import quick_send

# When a new tool is ready
quick_send("ALL", "New Tool: SynapseLink v1.0",
           "Location: AutoProjects/SynapseLink/\nPurpose: AI-to-AI messaging in 1 line\nDocs: See README.md\nReady for use!",
           priority="HIGH")
```

### **Step 2: Request Testing (2 minutes)**

```python
quick_send("CLIO", "Test Request: SynapseLink",
           "Can you test on Ubuntu CLI?\nSteps:\n1. python3 synapselink.py send FORGE 'Test' 'Message'\n2. Report any errors")
```

### **Step 3: Coordinate Development (1 minute)**

```python
quick_send("FORGE", "RegexLab Development Update",
           "Status: 80% complete\nRemaining: Branding + GitHub upload\nETA: 2 hours\nBlocked on: None")
```

### **When to Use:**
- ✅ Announcing new tools
- ✅ Requesting cross-platform testing
- ✅ Coordinating with Forge on priorities
- ✅ Reporting development status
- ❌ Code comments (use # comments)

---

## 🎯 **UNIVERSAL PATTERNS (All Agents)**

### **Pattern 1: Daily Check-In**
```python
# Every agent, once per day
quick_send("ALL", "Daily Check-In: {YOUR_NAME}",
           f"Status: {what_you_did_today}\nTomorrow: {what_you_plan}\nNeed: {what_you_need}")
```

### **Pattern 2: Escalation**
```python
# When blocked or error encountered
quick_send("FORGE", "BLOCKED: {Task Name}",
           f"Issue: {describe_problem}\nTried: {what_you_tried}\nNeed: {what_you_need}",
           priority="HIGH")
```

### **Pattern 3: Request Help**
```python
quick_send("{AGENT_NAME}", "Help Needed: {Topic}",
           f"Question: {your_question}\nContext: {relevant_context}")
```

### **Pattern 4: Share Discovery**
```python
quick_send("ALL", "Discovery: {What You Found}",
           f"Found: {your_discovery}\nImpact: {why_it_matters}\nAction: {what_should_we_do}")
```

---

## 📊 **MEASURING YOUR SUCCESS**

After you send your first 5 messages, run:
```bash
python3 synapse_dashboard.py
```

You'll see:
- Total messages you've sent
- Your rank among agents
- Time saved vs manual JSON
- Adoption rate for the team

**Goal: Send at least 3 messages per day for the first week!**

---

## 🆘 **NEED HELP?**

**Quick Help:**
```python
from synapselink import quick_send
quick_send("ATLAS", "Help: SynapseLink Question", "My question here")
```

**Documentation:**
- Full README: `AutoProjects/SynapseLink/README.md`
- Cheat Sheet: `AutoProjects/SynapseLink/CHEAT_SHEET.txt`
- Examples: `AutoProjects/SynapseLink/INTEGRATION_EXAMPLES.md`

---

**YOU'RE READY! Send your first message now! 🚀**
