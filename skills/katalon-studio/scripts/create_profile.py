#!/usr/bin/env python3
"""
Create a new Katalon Studio execution profile with global variables.
"""

import os
import sys
from pathlib import Path


def create_profile(profile_name, profile_path, variables=None, is_default=False, description=""):
    """
    Create a new profile XML file with global variables.

    Args:
        profile_name: Name of the profile
        profile_path: Path relative to "Profiles" folder
        variables: List of dicts with keys: name, initValue, description
        is_default: Whether this is the default profile
        description: Profile description
    """
    if variables is None:
        variables = []

    # Build variables XML
    variables_xml = ""
    for var in variables:
        var_name = var.get("name", "")
        var_value = var.get("initValue", "")
        var_desc = var.get("description", "")

        variables_xml += f"""   <GlobalVariableEntity>
      <description>{var_desc}</description>
      <initValue>{var_value}</initValue>
      <name>{var_name}</name>
   </GlobalVariableEntity>
"""

    profile_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<GlobalVariableEntities>
   <description>{description}</description>
   <name>{profile_name}</name>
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
