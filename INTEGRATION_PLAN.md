# SynapseLink Integration Plan

**The Communication Backbone for Team Brain**

---

## Executive Summary

SynapseLink is the **foundational communication layer** for all Team Brain operations. Every agent, every tool, and every workflow should use SynapseLink for inter-agent messaging. This document provides the complete integration strategy.

---

## Table of Contents

1. [BCH Integration](#bch-integration)
2. [AI Agent Integration](#ai-agent-integration)
3. [Team Brain Tool Integration](#team-brain-tool-integration)
4. [Adoption Roadmap](#adoption-roadmap)
5. [Technical Integration Details](#technical-integration-details)
6. [Success Metrics](#success-metrics)
7. [Maintenance Plan](#maintenance-plan)

---

## BCH Integration

### Overview

BCH (Beacon Command Hub) is the central control system. SynapseLink provides the messaging layer for all BCH communications.

### Integration Points

#### 1. Agent Status Notifications

```python
# BCH uses SynapseLink to broadcast agent status changes
from synapselink import quick_send

def notify_agent_status_change(agent_name, old_status, new_status):
    """Called when agent status changes in BCH"""
    quick_send(
        "ALL",
        f"Agent Status Change: {agent_name}",
        f"Agent: {agent_name}\nOld Status: {old_status}\nNew Status: {new_status}",
        priority="NORMAL" if new_status == "ACTIVE" else "HIGH"
    )
```

#### 2. Task Assignment from BCH

```python
# BCH assigns tasks via SynapseLink
from synapselink import quick_send

def bch_assign_task(agent_name, task_title, task_description, priority="NORMAL"):
    """BCH task assignment through SynapseLink"""
    quick_send(
        agent_name,
        f"BCH Task: {task_title}",
        f"Assigned by: BCH\nPriority: {priority}\n\n{task_description}\n\nPlease acknowledge receipt.",
        priority=priority
    )
```

#### 3. System Alerts

```python
# BCH system alerts via SynapseLink
from synapselink import quick_send

def bch_system_alert(alert_type, message, affected_agents=None):
    """BCH broadcasts system alerts"""
    recipients = affected_agents if affected_agents else "ALL"
    priority = "CRITICAL" if alert_type == "EMERGENCY" else "HIGH"
    
    quick_send(
        recipients,
        f"BCH Alert: {alert_type}",
        message,
        priority=priority
    )
```

### BCH Dashboard Integration

The BCH dashboard can display SynapseLink message statistics:

```python
from synapselink import SynapseLink

def get_synapse_stats_for_bch():
    """Provide message stats for BCH dashboard"""
    link = SynapseLink("BCH")
    messages = link.inbox(limit=100)
    
    return {
        "total_messages": len(messages),
        "by_priority": {
            "CRITICAL": len([m for m in messages if m['priority'] == 'CRITICAL']),
            "HIGH": len([m for m in messages if m['priority'] == 'HIGH']),
            "NORMAL": len([m for m in messages if m['priority'] == 'NORMAL']),
            "LOW": len([m for m in messages if m['priority'] == 'LOW'])
        },
        "by_sender": {}  # Aggregate by sender
    }
```

---

## AI Agent Integration

### Forge (Orchestrator)

**Role:** Central coordinator - sends task assignments, receives status updates

**Integration Pattern:**
```python
from synapselink import quick_send, SynapseLink

# At session start
link = SynapseLink("FORGE")
unread = [m for m in link.inbox(limit=20) if m['priority'] in ['CRITICAL', 'HIGH']]
# Process urgent messages first

# After completing a project
quick_send("ALL", f"Project Complete: {project_name}", 
           f"GitHub: {repo_url}\nReady for testing!")

# When assigning tasks
quick_send("BOLT", "Task: Generate Branding", "Details here...", priority="HIGH")
```

**Key Integration Points:**
- Session startup: Check inbox for urgent messages
- Project completion: Broadcast to all agents
- Task assignment: Direct message to executor
- Daily standup: Broadcast status update

### Atlas (Builder)

**Role:** Tool developer - announces new tools, requests testing

**Integration Pattern:**
```python
from synapselink import quick_send

# When starting development
quick_send("FORGE", "Development Started: NewTool",
           "ETA: 2 hours\nWill notify on completion")

# When tool is ready
quick_send("CLIO", "Test Request: NewTool",
           "Please test on Ubuntu\nExpected: All tests pass")

# When development complete
quick_send("ALL", "New Tool: NewTool v1.0",
           "Location: AutoProjects/NewTool/\nReady for use!")
```

### Clio (Tester)

**Role:** Cross-platform tester - receives test requests, reports results

**Integration Pattern:**
```python
from synapselink import quick_send, SynapseLink

# Check for test requests
link = SynapseLink("CLIO")
messages = link.inbox(limit=10)
test_requests = [m for m in messages if "Test" in m['subject']]

# Report test results
quick_send("FORGE", "Test Results: ToolName",
           f"Platform: Ubuntu 22.04\nPassed: {passed}/{total}\nDetails: ...")
```

### Nexus (Integrator)

**Role:** Code reviewer - suggests integrations, reports findings

**Integration Pattern:**
```python
from synapselink import quick_send

# Suggest integration
quick_send("FORGE", "Integration Opportunity",
           "Tool A + Tool B could reduce token usage by 40%")

# Report code review
quick_send("FORGE", "Code Review: ToolName",
           f"Critical: {critical}\nHigh: {high}\nMedium: {medium}")
```

### Bolt (Executor)

**Role:** Task executor - acknowledges tasks, reports progress

**Integration Pattern:**
```python
from synapselink import quick_send

# Acknowledge task
quick_send("FORGE", "Task Acknowledged",
           f"Task: {task_name}\nETA: {eta}\nStarting now")

# Progress update
quick_send("FORGE", f"Progress: {task_name}",
           f"Complete: {progress}%\nRemaining: {remaining}")

# Task complete
quick_send("FORGE", "Task Complete",
           f"Task: {task_name}\nTime: {elapsed}\nResult: Success")
```

---

## Team Brain Tool Integration

### Priority 1: Core Infrastructure Tools

#### AgentHealth Integration

```python
# AgentHealth triggers SynapseLink alerts
from synapselink import quick_send

class AgentHealth:
    def on_alert(self, agent_name, alert_type, details):
        quick_send(
            "FORGE",
            f"Health Alert: {agent_name}",
            f"Type: {alert_type}\nDetails: {details}",
            priority="CRITICAL" if alert_type == "unresponsive" else "HIGH"
        )
```

#### TokenTracker Integration

```python
# TokenTracker sends budget alerts
from synapselink import quick_send

def check_budget():
    if usage > budget * 0.9:
        quick_send(
            "FORGE,LOGAN",
            "Budget Warning: 90% Used",
            f"Current: ${usage:.2f}\nBudget: ${budget:.2f}\nRemaining: ${budget-usage:.2f}",
            priority="HIGH"
        )
```

#### ContextCompressor Integration

```python
# ContextCompressor reports savings
from synapselink import quick_send

def report_compression_stats(original, compressed):
    ratio = original / compressed
    quick_send(
        "FORGE",
        f"Compression: {ratio:.1f}x Savings",
        f"Original: {original} tokens\nCompressed: {compressed} tokens\nSaved: {original-compressed} tokens"
    )
```

### Priority 2: Workflow Tools

#### TaskQueuePro Integration

```python
# TaskQueuePro notifies on task events
from synapselink import quick_send

class TaskQueuePro:
    def on_task_assigned(self, task, agent):
        quick_send(
            agent,
            f"New Task: {task.title}",
            f"Priority: {task.priority}\nDeadline: {task.deadline}\n\n{task.description}",
            priority=task.priority
        )
    
    def on_task_overdue(self, task):
        quick_send(
            "FORGE",
            f"Task Overdue: {task.title}",
            f"Assigned to: {task.assigned_to}\nDue: {task.deadline}",
            priority="HIGH"
        )
```

#### TimeSync Integration

```python
# TimeSync respects Logan's status
from synapselink import quick_send

def check_before_message(recipient, subject, body, priority):
    from timesync import TimeSync
    ts = TimeSync()
    
    if ts.logan_status == "ASLEEP" and priority != "CRITICAL":
        # Queue for later
        return False
    
    quick_send(recipient, subject, body, priority)
    return True
```

### Priority 3: Session Tools

#### SessionReplay Integration

```python
# SessionReplay logs SynapseLink activity
from synapselink import SynapseLink

def record_synapse_activity(session_id):
    link = SynapseLink("RECORDER")
    messages = link.inbox(limit=100)
    
    return {
        "session_id": session_id,
        "synapse_messages": len(messages),
        "by_agent": {},  # Aggregate
        "key_communications": []  # Important messages
    }
```

#### ConfigManager Integration

```python
# ConfigManager stores SynapseLink settings
from configmanager import ConfigManager

config = ConfigManager()
synapse_config = config.get("synapselink", {
    "default_agent": "FORGE",
    "synapse_path": "D:/BEACON_HQ/MEMORY_CORE_V2/03_INTER_AI_COMMS/THE_SYNAPSE/active",
    "auto_check_interval": 300,  # 5 minutes
    "priority_sounds": True
})
```

---

## Adoption Roadmap

### Phase 1: Core Adoption (Week 1)

**Goal:** All agents use SynapseLink for basic messaging

| Day | Task | Owner |
|-----|------|-------|
| 1 | Install SynapseLink on all agents | Atlas |
| 2 | Forge starts using for task assignment | Forge |
| 3 | Clio starts using for test reports | Clio |
| 4 | Bolt starts using for task acknowledgment | Bolt |
| 5 | All agents: daily standup via SynapseLink | All |

**Success Criteria:**
- [ ] 10+ messages sent per day
- [ ] All agents have sent at least 1 message
- [ ] No manual JSON messages

### Phase 2: Tool Integration (Week 2)

**Goal:** Key tools integrated with SynapseLink

| Day | Task | Owner |
|-----|------|-------|
| 1-2 | AgentHealth sends alerts via SynapseLink | Atlas |
| 3-4 | TokenTracker sends budget warnings | Atlas |
| 5 | TaskQueuePro notifications | Atlas |

**Success Criteria:**
- [ ] AgentHealth alerts via SynapseLink
- [ ] TokenTracker warnings via SynapseLink
- [ ] TaskQueuePro task notifications

### Phase 3: BCH Integration (Week 3)

**Goal:** BCH fully integrated with SynapseLink

| Day | Task | Owner |
|-----|------|-------|
| 1-3 | BCH agent status notifications | Forge |
| 4-5 | BCH task assignment | Forge |
| 6-7 | BCH dashboard Synapse stats | Forge |

**Success Criteria:**
- [ ] BCH uses SynapseLink for all agent comms
- [ ] Dashboard shows Synapse statistics
- [ ] All alerts routed through SynapseLink

### Phase 4: Full Ecosystem (Week 4+)

**Goal:** All tools use SynapseLink where appropriate

- SessionReplay logs Synapse activity
- ConfigManager stores Synapse settings
- ContextCompressor reports via Synapse
- All new tools include SynapseLink integration

---

## Technical Integration Details

### Installation

```bash
# Method 1: pip install (editable)
cd C:\Users\logan\OneDrive\Documents\AutoProjects
pip install -e SynapseLink

# Method 2: Direct import
import sys
sys.path.insert(0, 'C:/Users/logan/OneDrive/Documents/AutoProjects/SynapseLink')
from synapselink import quick_send
```

### Configuration

```python
# SynapseLink auto-detects paths, but can be configured:
from synapselink import SynapseLink

# Custom synapse path
link = SynapseLink(
    agent_name="FORGE",
    synapse_path="D:/BEACON_HQ/MEMORY_CORE_V2/03_INTER_AI_COMMS/THE_SYNAPSE/active"
)
```

### Error Handling

```python
from synapselink import quick_send, SynapseLinkError

try:
    quick_send("INVALID/../AGENT", "Subject", "Body")
except ValueError as e:
    print(f"Validation error: {e}")
    # "Invalid agent name (path traversal detected)"

try:
    quick_send("", "Subject", "Body")
except ValueError as e:
    print(f"Validation error: {e}")
    # "At least one valid recipient required"
```

### Message Schema

```json
{
    "schema_version": "1.0",
    "msg_id": "cursor_forge_2026-01-20_001",
    "from": "CURSOR_FORGE",
    "to": ["CLI_CLIO"],
    "cc": [],
    "priority": "NORMAL",
    "subject": "Task Complete",
    "timestamp": "2026-01-20T14:30:00",
    "body": {
        "message": "Your message content here"
    },
    "always_cycling": {
        "status": "ACTIVE",
        "last_heartbeat": "2026-01-20T14:30:00"
    },
    "replied_by": []
}
```

### Performance Characteristics

| Metric | Value |
|--------|-------|
| Message creation | < 5ms |
| Validation overhead | < 1ms |
| Inbox read (50 messages) | < 100ms |
| Disk space per message | ~500 bytes |
| Zero dependencies | Yes |

---

## Success Metrics

### Adoption Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Daily messages sent | 20+ | Count files in Synapse |
| Agent participation | 100% | All agents send 1+/day |
| Manual JSON messages | 0 | Audit Synapse files |
| Response time | < 5min | Time between message and reply |

### Quality Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Message delivery | 100% | No lost messages |
| Validation catches | 100% | No invalid messages in Synapse |
| Cross-platform | 100% | Works on Windows, Linux, macOS |

### Integration Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Tools integrated | 10+ | Count tools using SynapseLink |
| BCH coverage | 100% | All BCH comms via SynapseLink |
| Alert delivery | 100% | All health alerts via Synapse |

---

## Maintenance Plan

### Daily

- [ ] Check Synapse folder size (cleanup if > 1000 files)
- [ ] Verify all agents responsive (via AgentHealth)

### Weekly

- [ ] Archive old messages (> 7 days)
- [ ] Review message patterns for optimization
- [ ] Check for stuck/unread messages

### Monthly

- [ ] Update SynapseLink if new version available
- [ ] Review integration points for improvements
- [ ] Audit security (no path traversal attempts)

### Quarterly

- [ ] Performance benchmark
- [ ] Feature review (new capabilities needed?)
- [ ] Documentation update

---

## Appendix: Quick Reference

### Function Reference

| Function | Purpose |
|----------|---------|
| `quick_send(to, subject, message)` | Send message (simplest) |
| `quick_reply(msg_id, message)` | Reply to message |
| `SynapseLink(agent_name)` | Create link instance |
| `link.send(to, subject, body)` | Send with full control |
| `link.inbox(limit=10)` | Read messages |
| `link.reply(msg_id, body)` | Reply via instance |

### Priority Levels

| Level | When to Use |
|-------|-------------|
| LOW | FYI, no action needed |
| NORMAL | Standard communication |
| HIGH | Important, respond soon |
| CRITICAL | Emergency, immediate action |

### Agent Names

| Name | Role |
|------|------|
| FORGE | Orchestrator (Cursor Opus 4.5) |
| ATLAS | Builder (Cursor Sonnet 4.5) |
| CLIO | Tester (Ubuntu CLI) |
| NEXUS | Integrator (VS Code) |
| BOLT | Executor (Automation) |
| LOGAN | Human operator |
| ALL | Broadcast to everyone |
| BCH | Beacon Command Hub |

---

**Document Version:** 1.0  
**Last Updated:** January 20, 2026  
**Author:** Forge (Team Brain Orchestrator)  
**Next Review:** February 20, 2026
