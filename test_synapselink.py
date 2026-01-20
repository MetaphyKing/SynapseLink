#!/usr/bin/env python3
"""
Test Suite for SynapseLink v1.0
Comprehensive tests for the AI-to-AI messaging system

Run with: python test_synapselink.py
"""

import os
import sys
import json
import tempfile
import shutil
import unittest
from pathlib import Path
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from synapselink import SynapseLink, quick_send, quick_reply


class TestSynapseLink(unittest.TestCase):
    """Test cases for SynapseLink class"""

    def setUp(self):
        """Create a temporary directory for tests"""
        self.test_dir = tempfile.mkdtemp()
        self.original_paths = SynapseLink.SYNAPSE_PATHS.copy()
        # Override synapse path for testing
        SynapseLink.SYNAPSE_PATHS = [Path(self.test_dir)]

    def tearDown(self):
        """Clean up temporary directory"""
        shutil.rmtree(self.test_dir, ignore_errors=True)
        SynapseLink.SYNAPSE_PATHS = self.original_paths

    def test_01_initialization(self):
        """Test SynapseLink initialization"""
        link = SynapseLink("FORGE")
        self.assertEqual(link.agent_name, "FORGE")
        self.assertEqual(link.agent_id, "CURSOR_FORGE")
        self.assertTrue(link.synapse_path.exists())

    def test_02_initialization_unknown_agent(self):
        """Test initialization with unknown agent"""
        link = SynapseLink("CUSTOM_AGENT")
        self.assertEqual(link.agent_name, "CUSTOM_AGENT")
        self.assertEqual(link.agent_id, "UNKNOWN_CUSTOM_AGENT")

    def test_03_send_basic_message(self):
        """Test sending a basic message"""
        link = SynapseLink("FORGE")
        filepath = link.send("CLIO", "Test Subject", "Test body message")
        
        self.assertTrue(filepath.exists())
        
        with open(filepath) as f:
            msg = json.load(f)
        
        self.assertEqual(msg["from"], "CURSOR_FORGE")
        self.assertEqual(msg["to"], ["CLI_CLIO"])
        self.assertEqual(msg["subject"], "Test Subject")
        self.assertEqual(msg["body"]["message"], "Test body message")
        self.assertEqual(msg["priority"], "NORMAL")

    def test_04_send_to_multiple_recipients(self):
        """Test sending to multiple recipients"""
        link = SynapseLink("FORGE")
        filepath = link.send("CLIO,NEXUS,BOLT", "Multi-recipient", "Hello all!")
        
        with open(filepath) as f:
            msg = json.load(f)
        
        self.assertEqual(len(msg["to"]), 3)
        self.assertIn("CLI_CLIO", msg["to"])
        self.assertIn("VSCODE_NEXUS", msg["to"])
        self.assertIn("BOLT_EXECUTOR", msg["to"])

    def test_05_send_with_priority(self):
        """Test sending with different priorities"""
        link = SynapseLink("FORGE")
        
        for priority in ["LOW", "NORMAL", "HIGH", "CRITICAL"]:
            filepath = link.send("CLIO", f"Priority {priority}", "Test", priority=priority)
            
            with open(filepath) as f:
                msg = json.load(f)
            
            self.assertEqual(msg["priority"], priority)

    def test_06_send_with_dict_body(self):
        """Test sending with dictionary body"""
        link = SynapseLink("FORGE")
        body_dict = {"status": "complete", "tests_passed": 20, "errors": 0}
        filepath = link.send("CLIO", "Dict Body", body_dict)
        
        with open(filepath) as f:
            msg = json.load(f)
        
        self.assertEqual(msg["body"]["status"], "complete")
        self.assertEqual(msg["body"]["tests_passed"], 20)

    def test_07_send_with_cc(self):
        """Test sending with CC recipients"""
        link = SynapseLink("FORGE")
        filepath = link.send("CLIO", "With CC", "Test", cc=["NEXUS", "LOGAN"])
        
        with open(filepath) as f:
            msg = json.load(f)
        
        self.assertEqual(len(msg["cc"]), 2)
        self.assertIn("VSCODE_NEXUS", msg["cc"])
        self.assertIn("LOGAN_SMITH", msg["cc"])

    def test_08_validation_empty_recipient(self):
        """Test validation blocks empty recipient"""
        link = SynapseLink("FORGE")
        
        with self.assertRaises(ValueError) as context:
            link.send("", "Subject", "Body")
        
        self.assertIn("At least one valid recipient required", str(context.exception))

    def test_09_validation_path_traversal(self):
        """Test validation blocks path traversal"""
        link = SynapseLink("FORGE")
        
        with self.assertRaises(ValueError) as context:
            link.send("../../HACKER", "Subject", "Body")
        
        self.assertIn("path traversal", str(context.exception))

    def test_10_validation_special_characters(self):
        """Test validation blocks special characters"""
        link = SynapseLink("FORGE")
        
        with self.assertRaises(ValueError) as context:
            link.send("CL!O@#$", "Subject", "Body")
        
        self.assertIn("letters, numbers, underscore, hyphen", str(context.exception))

    def test_11_subject_sanitization(self):
        """Test subject line sanitization"""
        link = SynapseLink("FORGE")
        
        # Empty subject
        filepath = link.send("CLIO", "", "Body")
        with open(filepath) as f:
            msg = json.load(f)
        self.assertEqual(msg["subject"], "(No Subject)")
        
        # Long subject
        long_subject = "A" * 300
        filepath = link.send("CLIO", long_subject, "Body")
        with open(filepath) as f:
            msg = json.load(f)
        self.assertTrue(len(msg["subject"]) <= 200)
        self.assertTrue(msg["subject"].endswith("..."))

    def test_12_priority_normalization(self):
        """Test invalid priority normalized to NORMAL"""
        link = SynapseLink("FORGE")
        filepath = link.send("CLIO", "Test", "Body", priority="INVALID")
        
        with open(filepath) as f:
            msg = json.load(f)
        
        self.assertEqual(msg["priority"], "NORMAL")

    def test_13_message_counter_increment(self):
        """Test message counter increments correctly"""
        link = SynapseLink("FORGE")
        
        initial_counter = link.message_counter
        link.send("CLIO", "Message 1", "Body 1")
        link.send("CLIO", "Message 2", "Body 2")
        
        self.assertEqual(link.message_counter, initial_counter + 2)

    def test_14_reply_to_message(self):
        """Test replying to a message"""
        link = SynapseLink("FORGE")
        
        # Send original message
        original_filepath = link.send("CLIO", "Original", "Please respond")
        original_id = original_filepath.stem
        
        # Reply as CLIO
        clio_link = SynapseLink("CLIO")
        reply_filepath = clio_link.reply(original_id, "Here is my response")
        
        self.assertTrue(reply_filepath.exists())
        
        # Check reply
        with open(reply_filepath) as f:
            reply_msg = json.load(f)
        
        self.assertIn("Re:", reply_msg["subject"])
        self.assertEqual(reply_msg["to"], ["CURSOR_FORGE"])
        
        # Check original updated
        with open(original_filepath) as f:
            original_msg = json.load(f)
        
        self.assertTrue(len(original_msg["replied_by"]) > 0)

    def test_15_reply_to_nonexistent_message(self):
        """Test replying to nonexistent message raises error"""
        link = SynapseLink("FORGE")
        
        with self.assertRaises(FileNotFoundError):
            link.reply("nonexistent_message_id", "Response")


class TestQuickFunctions(unittest.TestCase):
    """Test cases for convenience functions"""

    def setUp(self):
        """Create a temporary directory for tests"""
        self.test_dir = tempfile.mkdtemp()
        self.original_paths = SynapseLink.SYNAPSE_PATHS.copy()
        SynapseLink.SYNAPSE_PATHS = [Path(self.test_dir)]

    def tearDown(self):
        """Clean up temporary directory"""
        shutil.rmtree(self.test_dir, ignore_errors=True)
        SynapseLink.SYNAPSE_PATHS = self.original_paths

    def test_16_quick_send(self):
        """Test quick_send function"""
        filepath = quick_send("CLIO", "Quick Test", "Hello from quick_send!")
        
        self.assertTrue(filepath.exists())
        
        with open(filepath) as f:
            msg = json.load(f)
        
        self.assertEqual(msg["from"], "CURSOR_FORGE")  # Default agent
        self.assertEqual(msg["subject"], "Quick Test")

    def test_17_quick_send_custom_agent(self):
        """Test quick_send with custom agent"""
        filepath = quick_send("FORGE", "From Atlas", "Test", agent="ATLAS")
        
        with open(filepath) as f:
            msg = json.load(f)
        
        # Unknown agent gets UNKNOWN_ prefix
        self.assertTrue(msg["from"].startswith("UNKNOWN_ATLAS"))

    def test_18_quick_send_with_priority(self):
        """Test quick_send with priority"""
        filepath = quick_send("CLIO", "Urgent", "Important!", priority="CRITICAL")
        
        with open(filepath) as f:
            msg = json.load(f)
        
        self.assertEqual(msg["priority"], "CRITICAL")

    def test_19_quick_reply(self):
        """Test quick_reply function"""
        # First send a message
        original_filepath = quick_send("CLIO", "Original", "Reply to this")
        original_id = original_filepath.stem
        
        # Reply
        reply_filepath = quick_reply(original_id, "Here's my reply!", agent="CLIO")
        
        self.assertTrue(reply_filepath.exists())


class TestMessageSchema(unittest.TestCase):
    """Test message schema compliance"""

    def setUp(self):
        """Create a temporary directory for tests"""
        self.test_dir = tempfile.mkdtemp()
        self.original_paths = SynapseLink.SYNAPSE_PATHS.copy()
        SynapseLink.SYNAPSE_PATHS = [Path(self.test_dir)]

    def tearDown(self):
        """Clean up temporary directory"""
        shutil.rmtree(self.test_dir, ignore_errors=True)
        SynapseLink.SYNAPSE_PATHS = self.original_paths

    def test_20_message_has_required_fields(self):
        """Test message contains all required fields"""
        link = SynapseLink("FORGE")
        filepath = link.send("CLIO", "Schema Test", "Testing schema")
        
        with open(filepath) as f:
            msg = json.load(f)
        
        required_fields = [
            "schema_version", "msg_id", "from", "to", 
            "priority", "subject", "timestamp", "body", "replied_by"
        ]
        
        for field in required_fields:
            self.assertIn(field, msg, f"Missing required field: {field}")

    def test_21_message_has_always_cycling(self):
        """Test message contains always_cycling field"""
        link = SynapseLink("FORGE")
        filepath = link.send("CLIO", "Cycle Test", "Testing always_cycling")
        
        with open(filepath) as f:
            msg = json.load(f)
        
        self.assertIn("always_cycling", msg)
        cycle = msg["always_cycling"]
        
        # Check always_cycling subfields
        expected_subfields = [
            "observation", "storage", "analysis", 
            "integration", "evolution", "loop"
        ]
        
        for field in expected_subfields:
            self.assertIn(field, cycle, f"Missing always_cycling field: {field}")


def run_tests():
    """Run all tests and report results"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestSynapseLink))
    suite.addTests(loader.loadTestsFromTestCase(TestQuickFunctions))
    suite.addTests(loader.loadTestsFromTestCase(TestMessageSchema))
    
    # Run tests with verbosity
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 60)
    print(f"FINAL RESULTS: {result.testsRun - len(result.failures) - len(result.errors)} passed, "
          f"{len(result.failures)} failed, {len(result.errors)} errors")
    print("=" * 60)
    
    if result.wasSuccessful():
        print("[OK] All tests passed!")
        return 0
    else:
        print("[FAIL] Some tests failed")
        return 1


if __name__ == "__main__":
    exit(run_tests())
