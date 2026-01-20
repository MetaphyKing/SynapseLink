#!/usr/bin/env python3
"""SynapseLink Stress Test - Try to BREAK IT!"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from synapselink import quick_send

print("=" * 60)
print("SYNAPSELINK STRESS TEST - LET'S BREAK IT!")
print("=" * 60)

tests_passed = 0
tests_failed = 0

def test(name, func):
    global tests_passed, tests_failed
    print(f"\n[TEST] {name}")
    try:
        result = func()
        print(f"  [OK] {result}")
        tests_passed += 1
        return True
    except Exception as e:
        print(f"  [BREAK!] {type(e).__name__}: {e}")
        tests_failed += 1
        return False

# Test 1: Empty subject
test("Empty subject", 
     lambda: quick_send("CLIO", "", "Message with no subject"))

# Test 2: Empty message
test("Empty message", 
     lambda: quick_send("CLIO", "Subject but no body", ""))

# Test 3: Both empty
test("Both empty", 
     lambda: quick_send("CLIO", "", ""))

# Test 4: Special characters in subject
test("Special chars in subject", 
     lambda: quick_send("CLIO", "Test: @#$%^&*()_+-=[]{}|;':\",./<>?", "Testing special chars"))

# Test 5: Unicode in message
test("Unicode in message", 
     lambda: quick_send("CLIO", "Unicode Test", "Testing: 你好 🚀 مرحبا Привет"))

# Test 6: Very long subject (1000 chars)
test("Very long subject", 
     lambda: quick_send("CLIO", "A" * 1000, "Testing long subject"))

# Test 7: Very long message (10000 chars)
test("Very long message", 
     lambda: quick_send("CLIO", "Long message test", "B" * 10000))

# Test 8: Multiple recipients (comma-separated)
test("Multiple recipients", 
     lambda: quick_send("CLIO,NEXUS,BOLT", "Broadcast test", "Testing multi-recipient"))

# Test 9: Invalid recipient (empty string)
test("Empty recipient", 
     lambda: quick_send("", "Test", "Testing empty recipient"))

# Test 10: Invalid recipient (special chars)
test("Invalid recipient name", 
     lambda: quick_send("CL!O@#$", "Test", "Testing invalid chars in recipient"))

# Test 11: JSON injection in message
test("JSON injection", 
     lambda: quick_send("CLIO", "JSON Injection Test", '{"malicious": "payload", "from": "HACKER"}'))

# Test 12: Newlines in subject
test("Newlines in subject", 
     lambda: quick_send("CLIO", "Line1\nLine2\nLine3", "Testing newlines in subject"))

# Test 13: Null bytes
test("Null bytes", 
     lambda: quick_send("CLIO", "Null test", "Testing\x00null\x00bytes"))

# Test 14: Path traversal attempt
test("Path traversal", 
     lambda: quick_send("../../HACKER", "Test", "Trying to escape directory"))

# Test 15: Very high priority (should normalize)
test("Invalid priority", 
     lambda: quick_send("CLIO", "Test", "Testing", priority="SUPER_CRITICAL_URGENT"))

print("\n" + "=" * 60)
print(f"RESULTS: {tests_passed} passed, {tests_failed} failed")
print("=" * 60)

if tests_failed > 0:
    print("\n[BREAK!] Found vulnerabilities! Needs fixing!")
else:
    print("\n[OK] All tests passed! Tool is ROBUST!")
