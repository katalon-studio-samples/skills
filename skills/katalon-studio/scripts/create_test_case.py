#!/usr/bin/env python3
"""
Create a new Katalon Studio test case XML file.
"""

import os
import sys
import uuid
from pathlib import Path


def create_test_case(test_case_name, test_case_path, variables=None, description=""):
    """
    Create a new test case XML file.

    Args:
        test_case_name: Name of the test case
        test_case_path: Path relative to "Test Cases" folder (e.g., "Login Tests")
        variables: List of dicts with keys: name, defaultValue, description, masked
        description: Test case description
    """
    if variables is None:
        variables = []

    test_case_guid = str(uuid.uuid4())

    # Build variables XML
    variables_xml = ""
    for var in variables:
        var_id = str(uuid.uuid4())
        var_name = var.get("name", "")
        var_default = var.get("defaultValue", "")
        var_desc = var.get("description", "")
        var_masked = str(var.get("masked", False)).lower()

        variables_xml += f"""   <variable>
      <defaultValue>{var_default}</defaultValue>
      <description>{var_desc}</description>
      <id>{var_id}</id>
      <masked>{var_masked}</masked>
      <name>{var_name}</name>
   </variable>
"""

    tc_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<TestCaseEntity>
   <description>{description}</description>
   <name>{test_case_name}</name>
   <tag></tag>
   <comment></comment>
   <testCaseGuid>{test_case_guid}</testCaseGuid>
{variables_xml}</TestCaseEntity>
"""

    # Create the path if it doesn't exist
    full_path = Path(test_case_path)
    full_path.parent.mkdir(parents=True, exist_ok=True)

    with open(full_path, "w") as f:
        f.write(tc_content)

    print(f"✅ Created test case: {test_case_name}")
    print(f"   Location: {full_path}")

    return full_path


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python create_test_case.py <test-case-name> <test-case-path>")
        print("Example: python create_test_case.py 'Login Test' 'Test Cases/Authentication/Login Test.tc'")
        sys.exit(1)

    test_case_name = sys.argv[1]
    test_case_path = sys.argv[2]

    create_test_case(test_case_name, test_case_path)
