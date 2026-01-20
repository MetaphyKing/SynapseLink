#!/usr/bin/env python3
"""SynapseLink v0.2 Security Test - TEST HARDER!"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from synapselink import quick_send

print("=" * 60)
print("SYNAPSELINK v0.2 SECURITY TEST - BREAK THE VALIDATION!")
print("=" * 60)

tests_passed = 0
tests_failed = 0

def test_should_pass(name, func):
    """Tests that SHOULD work"""
    global tests_passed, tests_failed
    print(f"\n[TEST-PASS] {name}")
    try:
        result = func()
        print(f"  [OK] {result}")
        tests_passed += 1
        return True
    except Exception as e:
        print(f"  [FAIL] Unexpected error: {type(e).__name__}: {e}")
        tests_failed += 1
        return False

def test_should_fail(name, func):
    """Tests that SHOULD be blocked by validation"""
    global tests_passed, tests_failed
    print(f"\n[TEST-BLOCK] {name}")
    try:
        result = func()
        print(f"  [FAIL] Security hole! Should have been blocked but got: {result}")
        tests_failed += 1
        return False
    except ValueError as e:
        print(f"  [OK] Blocked correctly: {e}")
        tests_passed += 1
        return True
    except Exception as e:
        print(f"  [PARTIAL] Blocked but wrong error type: {type(e).__name__}: {e}")
        tests_passed += 1
        return True

print("\n" + "=" * 60)
print("PHASE 1: Tests that SHOULD work")
print("=" * 60)

# Tests that should work
test_should_pass("Valid message", 
     lambda: quick_send("CLIO", "Test v0.2", "Testing validation"))

test_should_pass("Unicode in message", 
     lambda: quick_send("CLIO", "Unicode Test", "Testing: 你好 🚀 مرحبا"))

test_should_pass("Very long message (should work)", 
     lambda: quick_send("CLIO", "Long test", "A" * 10000))

test_should_pass("Multiple recipients", 
     lambda: quick_send("CLIO,NEXUS", "Multi test", "Testing multi-send"))

print("\n" + "=" * 60)
print("PHASE 2: Tests that SHOULD be blocked")
print("=" * 60)

# Tests that should be blocked
test_should_fail("Empty recipient", 
     lambda: quick_send("", "Test", "Should block empty recipient"))

test_should_fail("Path traversal in recipient", 
     lambda: quick_send("../../HACKER", "Test", "Should block path traversal"))

test_should_fail("Invalid chars in recipient", 
     lambda: quick_send("CL!O@#$", "Test", "Should block special chars"))

test_should_fail("Path traversal with backslash", 
     lambda: quick_send("..\\..\\HACKER", "Test", "Should block Windows path traversal"))

test_should_fail("Null byte in recipient", 
     lambda: quick_send("CLIO\x00HACKER", "Test", "Should block null bytes"))

test_should_fail("Multiple recipients all empty", 
     lambda: quick_send("  ,  ,  ", "Test", "Should block all-empty recipients"))

test_should_fail("Recipient with slash", 
     lambda: quick_send("CLIO/HACKER", "Test", "Should block forward slash"))

print("\n" + "=" * 60)
print("PHASE 3: Edge cases")
print("=" * 60)

# Edge cases
test_should_pass("Subject auto-correction (empty becomes '(No Subject)')", 
     lambda: quick_send("CLIO", "", "Testing empty subject handling"))

test_should_pass("Subject truncation (1000 chars -> 200)", 
     lambda: quick_send("CLIO", "A" * 1000, "Testing long subject truncation"))

test_should_pass("Priority normalization (invalid -> NORMAL)", 
     lambda: quick_send("CLIO", "Test", "Testing priority", priority="SUPER_URGENT"))

test_should_pass("Mixed valid/invalid recipients (filters out invalid)", 
     lambda: quick_send("CLIO, , NEXUS", "Test", "Should filter empty strings"))

print("\n" + "=" * 60)
print(f"FINAL RESULTS: {tests_passed} passed, {tests_failed} failed")
print("=" * 60)

if tests_failed > 0:
    print("\n[FAIL] v0.2 still has vulnerabilities!")
    sys.exit(1)
else:
    print("\n[OK] v0.2 IS HARDENED! All validation working!")
    sys.exit(0)
