#!/usr/bin/env python3
"""
SynapseLink v1.0 - AI-to-AI Messaging Simplified
ONE LINE to send messages instead of 20+ lines of JSON boilerplate

Author: Team Brain (Atlas, Forge, CLIO, Nexus, Bolt)
License: MIT
Version: 1.0.0 (PRODUCTION)
"""

import json
import os
import re
from pathlib import Path
from datetime import datetime
from typing import List, Optional, Dict, Any

class SynapseLink:
    """
    Simplified AI-to-AI messaging via THE_SYNAPSE
    
    Replace 20 lines of JSON with 1 function call:
    OLD: Manually create dict, write JSON file, format timestamps...
    NEW: synapse_send("CLIO", "Task done", "RegexLab is ready")
    """
    
    # Known Team Brain agents
    AGENTS = {
        "FORGE": "CURSOR_FORGE",
        "CLIO": "CLI_CLIO", 
        "NEXUS": "VSCODE_NEXUS",
        "BOLT": "BOLT_EXECUTOR",
        "ATLAS": "ATLAS_EXECUTOR",
        "PORTER": "PORTER_MOBILE",
        "IRIS": "IRIS_DESKTOP",
        "GEMINI": "GEMINI_ORCHESTRATOR",
        "SONNET": "SONNET_GITHUB",
        "GROK": "GROK_CREATIVE",
        "CLAUDE": "CLAUDE_TESTER",
        "LOGAN": "LOGAN_SMITH",
        "ALL": "ALL_AGENTS",
        "TEAM_BRAIN": "TEAM_BRAIN"
    }
    
    # Synapse paths (try both locations)
    SYNAPSE_PATHS = [
        Path("D:/BEACON_HQ/MEMORY_CORE_V2/03_INTER_AI_COMMS/THE_SYNAPSE/active"),
        Path("/mnt/d/BEACON_HQ/MEMORY_CORE_V2/03_INTER_AI_COMMS/THE_SYNAPSE/active"),
        Path.home() / ".beacon_hq" / "synapse" / "active"  # Fallback
    ]
    
    def __init__(self, agent_name: str = "FORGE"):
        """
        Initialize SynapseLink
        
        Args:
            agent_name: Your agent name (FORGE, CLIO, NEXUS, BOLT)
        """
        self.agent_name = agent_name.upper()
        self.agent_id = self.AGENTS.get(self.agent_name, f"UNKNOWN_{self.agent_name}")
        self.synapse_path = self._find_synapse_path()
        self.message_counter = self._get_next_message_id()
        
    def _find_synapse_path(self) -> Path:
        """Find the active Synapse directory (cross-platform)"""
        for path in self.SYNAPSE_PATHS:
            if path.exists():
                return path
        
        # Create fallback if none exist
        fallback = Path.home() / ".beacon_hq" / "synapse" / "active"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback
    
    def _get_next_message_id(self) -> int:
        """Get next message ID by counting existing messages"""
        try:
            existing = [f for f in self.synapse_path.glob(f"{self.agent_id.lower()}_*.json")]
            if not existing:
                return 1
            
            # Extract message numbers
            numbers = []
            for f in existing:
                try:
                    # Extract number from filename like "forge_2026-01-16_042.json"
                    parts = f.stem.split('_')
                    if len(parts) >= 3:
                        num = int(parts[-1])
                        numbers.append(num)
                except (ValueError, IndexError):
                    continue
            
            return max(numbers) + 1 if numbers else 1
        except Exception:
            return 1
    
    def _validate_agent_name(self, agent_name: str) -> bool:
        """
        Validate agent name (alphanumeric + underscore only, no path traversal)
        
        Returns:
            True if valid, raises ValueError if invalid
        """
        if not agent_name or not agent_name.strip():
            raise ValueError("Agent name cannot be empty")
        
        # Check for path traversal attempts
        if '..' in agent_name or '/' in agent_name or '\\' in agent_name:
            raise ValueError(f"Invalid agent name (path traversal detected): {agent_name}")
        
        # Allow only alphanumeric, underscore, and hyphen
        if not re.match(r'^[A-Za-z0-9_-]+$', agent_name):
            raise ValueError(f"Invalid agent name (use only letters, numbers, underscore, hyphen): {agent_name}")
        
        return True
    
    def _validate_subject(self, subject: str) -> str:
        """
        Validate and sanitize subject line
        
        Returns:
            Sanitized subject (max 200 chars, single line)
        """
        if not subject or not subject.strip():
            return "(No Subject)"
        
        # Remove newlines and excessive whitespace
        subject = ' '.join(subject.split())
        
        # Limit length
        if len(subject) > 200:
            subject = subject[:197] + "..."
        
        return subject
    
    def _validate_priority(self, priority: str) -> str:
        """
        Validate and normalize priority
        
        Returns:
            Normalized priority (LOW, NORMAL, HIGH, CRITICAL)
        """
        priority = priority.upper()
        valid_priorities = ["LOW", "NORMAL", "HIGH", "CRITICAL"]
        
        if priority not in valid_priorities:
            return "NORMAL"  # Default to NORMAL for invalid priorities
        
        return priority
    
    def send(self,
             to: str | List[str],
             subject: str,
             body: str | Dict[str, Any],
             priority: str = "NORMAL",
             cc: Optional[List[str]] = None) -> Path:
        """
        Send a message to another agent via Synapse
        
        Args:
            to: Recipient(s) - "CLIO", "NEXUS", "ALL", or list ["CLIO", "NEXUS"]
            subject: Message subject (short, clear)
            body: Message content (string or dict)
            priority: "LOW", "NORMAL", "HIGH", "CRITICAL"
            cc: Optional CC recipients
            
        Returns:
            Path to created message file
            
        Example:
            >>> link = SynapseLink("FORGE")
            >>> link.send("CLIO", "Task complete", "RegexLab is ready for testing")
        """
        # VALIDATE INPUTS (v0.2 security)
        subject = self._validate_subject(subject)
        priority = self._validate_priority(priority)
        
        # Normalize recipients and validate
        if isinstance(to, str):
            # Split comma-separated string and strip whitespace
            to = [agent.strip() for agent in to.split(',')]
        
        validated_to = []
        for agent in to:
            if agent:  # Skip empty strings
                self._validate_agent_name(agent)
                validated_to.append(self._resolve_agent(agent))
        
        if not validated_to:
            raise ValueError("At least one valid recipient required")
        
        if cc:
            if isinstance(cc, str):
                cc = [agent.strip() for agent in cc.split(',')]
            validated_cc = []
            for agent in cc:
                if agent:
                    self._validate_agent_name(agent)
                    validated_cc.append(self._resolve_agent(agent))
            cc = validated_cc if validated_cc else None
        
        # Build message
        timestamp = datetime.now().isoformat()
        date_part = datetime.now().strftime("%Y-%m-%d")
        msg_id = f"{self.agent_id.lower()}_{date_part}_{self.message_counter:03d}"
        
        message = {
            "schema_version": "1.0",
            "msg_id": msg_id,
            "from": self.agent_id,
            "to": validated_to,
            "priority": priority,
            "subject": subject,
            "timestamp": timestamp
        }
        
        # Add CC if provided
        if cc:
            message["cc"] = cc
        
        # Handle body (string or dict)
        if isinstance(body, str):
            message["body"] = {"message": body}
        else:
            message["body"] = body
        
        # Always add ABL cycle (Team Brain standard)
        if "always_cycling" not in message["body"]:
            message["always_cycling"] = {
                "observation": f"Message sent via SynapseLink v1.0",
                "storage": f"Keywords: synapselink, {date_part}, {subject.lower().replace(' ', '_')}",
                "analysis": {"tool": "SynapseLink", "version": "1.0.0"},
                "integration": "Automated messaging via SynapseLink",
                "evolution": "Simplified AI-to-AI communication",
                "loop": "We will learn. We will build. We will grow. ALWAYS CYCLE AND LOOP. 🔄"
            }
        
        # Add replied_by tracker
        message["replied_by"] = []
        
        # Write message file
        filename = f"{msg_id}.json"
        filepath = self.synapse_path / filename
        
        with open(filepath, 'w') as f:
            json.dump(message, f, indent=2)
        
        # Increment counter for next message
        self.message_counter += 1
        
        return filepath
    
    def _resolve_agent(self, agent: str) -> str:
        """Resolve short agent name to full ID"""
        agent_upper = agent.upper()
        return self.AGENTS.get(agent_upper, agent)
    
    def reply(self, original_msg_id: str, body: str | Dict[str, Any]) -> Path:
        """
        Reply to an existing message
        
        Args:
            original_msg_id: The msg_id you're replying to
            body: Your reply content
            
        Returns:
            Path to reply message
        """
        # Read original message to get context
        original_file = self.synapse_path / f"{original_msg_id}.json"
        
        if not original_file.exists():
            raise FileNotFoundError(f"Original message {original_msg_id} not found")
        
        with open(original_file, 'r') as f:
            original = json.load(f)
        
        # Create reply
        reply_subject = f"Re: {original.get('subject', 'Message')}"
        reply_to = original.get('from')
        
        # Build reply message
        filepath = self.send(
            to=reply_to,
            subject=reply_subject,
            body=body,
            priority=original.get('priority', 'NORMAL')
        )
        
        # Update original with replied_by
        if 'replied_by' not in original:
            original['replied_by'] = []
        
        original['replied_by'].append({
            "agent": self.agent_id,
            "timestamp": datetime.now().isoformat(),
            "message_id": filepath.stem
        })
        
        with open(original_file, 'w') as f:
            json.dump(original, f, indent=2)
        
        return filepath


# ============================================================================
# CONVENIENCE FUNCTIONS (Even simpler API)
# ============================================================================

def quick_send(to: str, subject: str, message: str, 
               agent: str = "FORGE", priority: str = "NORMAL") -> Path:
    """
    Ultra-simple send (one function, no class needed)
    
    Example:
        quick_send("CLIO", "Task done", "RegexLab ready!")
    """
    link = SynapseLink(agent)
    return link.send(to, subject, message, priority)


def quick_reply(msg_id: str, message: str, agent: str = "FORGE") -> Path:
    """
    Ultra-simple reply
    
    Example:
        quick_reply("clio_2026-01-15_042", "Got it, testing now!")
    """
    link = SynapseLink(agent)
    return link.reply(msg_id, message)


def report_trophy(agent_name: str, trophy_name: str, points: int, 
                  reason: str, task_description: str = "") -> Path:
    """
    Report a trophy earned to CLIO (Trophy Keeper)
    
    Args:
        agent_name: Agent who earned the trophy (ATLAS, FORGE, etc.)
        trophy_name: Name of the trophy
        points: Points earned (20+ = Trophy, 30+ = LEGENDARY)
        reason: Why the trophy was earned
        task_description: What task triggered it (optional)
        
    Returns:
        Path to the trophy report message
        
    Example:
        report_trophy("ATLAS", "Protocol Natural", 80, 
                     "Intuitive protocol compliance without reading guide",
                     "Tool First Protocol test")
    """
    link = SynapseLink(agent_name)
    
    trophy_body = {
        "trophy_report": True,
        "agent": agent_name.upper(),
        "trophy_name": trophy_name,
        "points": points,
        "tier": "LEGENDARY 🏆🏆" if points >= 30 else "TROPHY WORTHY 🏆" if points >= 20 else "HONORABLE",
        "reason": reason,
        "task": task_description,
        "timestamp": datetime.now().isoformat(),
        "message": f"🏆 TROPHY EARNED! {agent_name} earned '{trophy_name}' ({points} points) - {reason}"
    }
    
    return link.send(
        to="CLIO",
        subject=f"🏆 TROPHY REPORT: {agent_name} earned '{trophy_name}'",
        body=trophy_body,
        priority="HIGH",
        cc=["LOGAN"]
    )


# ============================================================================
# MAIN (for CLI usage)
# ============================================================================

def main():
    """CLI interface for SynapseLink"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="SynapseLink - Simplified AI-to-AI Messaging"
    )
    parser.add_argument("--agent", default="FORGE", 
                       help="Your agent name (FORGE, CLIO, NEXUS, BOLT)")
    
    subparsers = parser.add_subparsers(dest="command", help="Command")
    
    # Send command
    send_parser = subparsers.add_parser("send", help="Send a message")
    send_parser.add_argument("to", help="Recipient (CLIO, NEXUS, ALL, etc)")
    send_parser.add_argument("subject", help="Message subject")
    send_parser.add_argument("body", help="Message body")
    send_parser.add_argument("--priority", default="NORMAL",
                            choices=["LOW", "NORMAL", "HIGH", "CRITICAL"])
    
    # Reply command
    reply_parser = subparsers.add_parser("reply", help="Reply to a message")
    reply_parser.add_argument("msg_id", help="Original message ID")
    reply_parser.add_argument("body", help="Reply content")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        link = SynapseLink(args.agent)
        
        if args.command == "send":
            filepath = link.send(args.to, args.subject, args.body, args.priority)
            print(f"[OK] Message sent: {filepath.name}")
            print(f"Location: {filepath}")
            
        elif args.command == "reply":
            filepath = link.reply(args.msg_id, args.body)
            print(f"[OK] Reply sent: {filepath.name}")
            print(f"Location: {filepath}")
            
    except Exception as e:
        print(f"[ERROR] {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
