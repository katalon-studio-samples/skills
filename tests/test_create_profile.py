"""Tests for create_profile.py"""

import pytest
from pathlib import Path
from xml.etree import ElementTree

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "katalon-studio" / "scripts"))

from create_profile import create_profile


def test_creates_basic_profile(tmp_path):
    profile_path = tmp_path / "staging.glbl"
    result = create_profile("staging", str(profile_path))
    assert result == profile_path
    assert profile_path.exists()

    tree = ElementTree.parse(profile_path)
    root = tree.getroot()
    assert root.tag == "GlobalVariableEntities"
    assert root.find("name").text == "staging"
    assert root.find("defaultProfile").text == "false"


def test_creates_default_profile(tmp_path):
    profile_path = tmp_path / "default.glbl"
    create_profile("default", str(profile_path), is_default=True)

    tree = ElementTree.parse(profile_path)
    root = tree.getroot()
    assert root.find("defaultProfile").text == "true"


def test_creates_profile_with_variables(tmp_path):
    profile_path = tmp_path / "env.glbl"
    variables = [
        {"name": "baseUrl", "initValue": "'https://example.com'", "description": "Base URL"},
        {"name": "timeout", "initValue": "30", "description": "Wait timeout"},
    ]
    create_profile("env", str(profile_path), variables=variables)

    tree = ElementTree.parse(profile_path)
    root = tree.getroot()
    gv_entities = root.findall("GlobalVariableEntity")
    assert len(gv_entities) == 2
    assert gv_entities[0].find("name").text == "baseUrl"
    assert gv_entities[0].find("initValue").text == "'https://example.com'"
    assert gv_entities[1].find("name").text == "timeout"


def test_creates_profile_with_description(tmp_path):
    profile_path = tmp_path / "p.glbl"
    create_profile("p", str(profile_path), description="Profile desc")

    tree = ElementTree.parse(profile_path)
    root = tree.getroot()
    assert root.find("description").text == "Profile desc"


def test_empty_name_raises(tmp_path):
    with pytest.raises(ValueError, match="profile_name"):
        create_profile("", str(tmp_path / "p.glbl"))


def test_empty_path_raises():
    with pytest.raises(ValueError, match="profile_path"):
        create_profile("profile", "")


def test_xml_special_chars_escaped(tmp_path):
    profile_path = tmp_path / "p.glbl"
    create_profile("env<&>", str(profile_path), description="Desc with <&>")

    tree = ElementTree.parse(profile_path)
    root = tree.getroot()
    assert root.find("name").text == "env<&>"
    assert root.find("description").text == "Desc with <&>"
