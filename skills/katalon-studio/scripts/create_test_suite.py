#!/usr/bin/env python3
"""
Create a new Katalon Studio test suite XML file.
"""

import os
import sys
import uuid
from pathlib import Path


def create_test_suite(suite_name, suite_path, test_cases=None, description=""):
    """
    Create a new test suite XML file.

    Args:
        suite_name: Name of the test suite
        suite_path: Path relative to "Test Suites" folder
        test_cases: List of test case paths to include
        description: Suite description
    """
    if test_cases is None:
        test_cases = []

    suite_guid = str(uuid.uuid4())

    # Build test case links
    test_case_links = ""
    for tc_path in test_cases:
        tc_guid = str(uuid.uuid4())
        test_case_links += f"""   <testCaseLink>
      <guid>{tc_guid}</guid>
      <isReuseDriver>false</isReuseDriver>
      <isRun>true</isRun>
      <testCaseId>{tc_path}</testCaseId>
   </testCaseLink>
"""

    suite_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<TestSuiteEntity>
   <description>{description}</description>
   <name>{suite_name}</name>
   <tag></tag>
   <isRerun>false</isRerun>
   <mailRecipient></mailRecipient>
   <numberOfRerun>0</numberOfRerun>
   <pageLoadTimeout>30</pageLoadTimeout>
   <pageLoadTimeoutDefault>true</pageLoadTimeoutDefault>
   <rerunFailedTestCasesOnly>false</rerunFailedTestCasesOnly>
   <testSuiteGuid>{suite_guid}</testSuiteGuid>
{test_case_links}</TestSuiteEntity>
"""

    # Create the path if it doesn't exist
    full_path = Path(suite_path)
    full_path.parent.mkdir(parents=True, exist_ok=True)

    with open(full_path, "w") as f:
        f.write(suite_content)

    print(f"✅ Created test suite: {suite_name}")
    print(f"   Location: {full_path}")

    return full_path


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python create_test_suite.py <suite-name> <suite-path> [test-case-1] [test-case-2] ...")
        print("Example: python create_test_suite.py 'Login Suite' 'Test Suites/Authentication/Login Suite.ts' 'Test Cases/Login Test'")
        sys.exit(1)

    suite_name = sys.argv[1]
    suite_path = sys.argv[2]
    test_cases = sys.argv[3:] if len(sys.argv) > 3 else []

    create_test_suite(suite_name, suite_path, test_cases)
