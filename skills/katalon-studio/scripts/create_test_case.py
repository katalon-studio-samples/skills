#!/usr/bin/env python3
"""
Create a new Katalon Studio test case XML file.
"""

import sys
import uuid
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape


def create_test_case(
    test_case_name: str,
    test_case_path: str,
    variables: list[dict[str, Any]] | None = None,
    description: str = "",
) -> Path:
    """
    Create a new test case XML file.

    Args:
        test_case_name: Name of the test case
        test_case_path: Path relative to "Test Cases" folder (e.g., "Login Tests")
        variables: List of dicts with keys: name, defaultValue, description, masked
        description: Test case description

    Returns:
        Path to the created test case file.

    Raises:
        ValueError: If test_case_name or test_case_path is empty.
    """
    if not test_case_name or not test_case_name.strip():
        raise ValueError("test_case_name must not be empty")
    if not test_case_path or not test_case_path.strip():
        raise ValueError("test_case_path must not be empty")

    if variables is None:
        variables = []

    test_case_guid = str(uuid.uuid4())

    # Build variables XML
    variables_xml = ""
    for var in variables:
        var_id = str(uuid.uuid4())
        var_name = xml_escape(str(var.get("name", "")))
        var_default = xml_escape(str(var.get("defaultValue", "")))
        var_desc = xml_escape(str(var.get("description", "")))
        var_masked = str(var.get("masked", False)).lower()

        variables_xml += f"""   <variable>
      <defaultValue>{var_default}</defaultValue>
      <description>{var_desc}</description>
      <id>{var_id}</id>
      <masked>{var_masked}</masked>
      <name>{var_name}</name>
   </variable>
"""

    safe_name = xml_escape(test_case_name)
    safe_desc = xml_escape(description)
    tc_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<TestCaseEntity>
   <description>{safe_desc}</description>
   <name>{safe_name}</name>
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
