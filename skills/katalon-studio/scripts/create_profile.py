#!/usr/bin/env python3
"""
Create a new Katalon Studio execution profile with global variables.
"""

import sys
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape


def create_profile(
    profile_name: str,
    profile_path: str,
    variables: list[dict[str, Any]] | None = None,
    is_default: bool = False,
    description: str = "",
) -> Path:
    """
    Create a new profile XML file with global variables.

    Args:
        profile_name: Name of the profile
        profile_path: Path relative to "Profiles" folder
        variables: List of dicts with keys: name, initValue, description
        is_default: Whether this is the default profile
        description: Profile description

    Returns:
        Path to the created profile file.

    Raises:
        ValueError: If profile_name or profile_path is empty.
    """
    if not profile_name or not profile_name.strip():
        raise ValueError("profile_name must not be empty")
    if not profile_path or not profile_path.strip():
        raise ValueError("profile_path must not be empty")

    if variables is None:
        variables = []

    # Build variables XML
    variables_xml = ""
    for var in variables:
        var_name = xml_escape(str(var.get("name", "")))
        var_value = xml_escape(str(var.get("initValue", "")))
        var_desc = xml_escape(str(var.get("description", "")))

        variables_xml += f"""   <GlobalVariableEntity>
      <description>{var_desc}</description>
      <initValue>{var_value}</initValue>
      <name>{var_name}</name>
   </GlobalVariableEntity>
"""

    safe_name = xml_escape(profile_name)
    safe_desc = xml_escape(description)
    profile_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<GlobalVariableEntities>
   <description>{safe_desc}</description>
   <name>{safe_name}</name>
   <tag></tag>
   <defaultProfile>{str(is_default).lower()}</defaultProfile>
{variables_xml}</GlobalVariableEntities>
"""

    # Create the path if it doesn't exist
    full_path = Path(profile_path)
    full_path.parent.mkdir(parents=True, exist_ok=True)

    with open(full_path, "w") as f:
        f.write(profile_content)

    print(f"✅ Created profile: {profile_name}")
    print(f"   Location: {full_path}")

    return full_path


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python create_profile.py <profile-name> <profile-path>")
        print("Example: python create_profile.py 'staging' 'Profiles/staging.glbl'")
        sys.exit(1)

    profile_name = sys.argv[1]
    profile_path = sys.argv[2]

    create_profile(profile_name, profile_path)
