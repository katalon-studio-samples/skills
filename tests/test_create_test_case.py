"""Tests for create_test_case.py"""

import pytest
from pathlib import Path
from xml.etree import ElementTree

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "katalon-studio" / "scripts"))

from create_test_case import create_test_case


def test_creates_basic_test_case(tmp_path):
    tc_path = tmp_path / "Test Cases" / "Login Test.tc"
    result = create_test_case("Login Test", str(tc_path))
    assert result == tc_path
    assert tc_path.exists()

    tree = ElementTree.parse(tc_path)
    root = tree.getroot()
    assert root.tag == "TestCaseEntity"
    assert root.find("name").text == "Login Test"
    assert root.find("testCaseGuid").text is not None


def test_creates_test_case_with_description(tmp_path):
    tc_path = tmp_path / "tc.tc"
    create_test_case("TC", str(tc_path), description="A test case")

    tree = ElementTree.parse(tc_path)
    root = tree.getroot()
    assert root.find("description").text == "A test case"


def test_creates_test_case_with_variables(tmp_path):
    tc_path = tmp_path / "tc.tc"
    variables = [
        {"name": "username", "defaultValue": "admin", "description": "User", "masked": False},
        {"name": "password", "defaultValue": "secret", "description": "Pass", "masked": True},
    ]
    create_test_case("TC", str(tc_path), variables=variables)

    tree = ElementTree.parse(tc_path)
    root = tree.getroot()
    vars_found = root.findall("variable")
    assert len(vars_found) == 2
    assert vars_found[0].find("name").text == "username"
    assert vars_found[1].find("masked").text == "true"


def test_creates_parent_directories(tmp_path):
    tc_path = tmp_path / "deep" / "nested" / "path" / "tc.tc"
    create_test_case("TC", str(tc_path))
    assert tc_path.exists()


def test_empty_name_raises(tmp_path):
    with pytest.raises(ValueError, match="test_case_name"):
        create_test_case("", str(tmp_path / "tc.tc"))


def test_empty_path_raises():
    with pytest.raises(ValueError, match="test_case_path"):
        create_test_case("TC", "")


def test_xml_special_chars_escaped(tmp_path):
    tc_path = tmp_path / "tc.tc"
    create_test_case("Test <&> Case", str(tc_path), description="Desc with <tags>")

    tree = ElementTree.parse(tc_path)
    root = tree.getroot()
    assert root.find("name").text == "Test <&> Case"
    assert root.find("description").text == "Desc with <tags>"
