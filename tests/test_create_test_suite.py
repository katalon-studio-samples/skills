"""Tests for create_test_suite.py"""

import pytest
from pathlib import Path
from xml.etree import ElementTree

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "katalon-studio" / "scripts"))

from create_test_suite import create_test_suite


def test_creates_basic_suite(tmp_path):
    suite_path = tmp_path / "Login Suite.ts"
    result = create_test_suite("Login Suite", str(suite_path))
    assert result == suite_path
    assert suite_path.exists()

    tree = ElementTree.parse(suite_path)
    root = tree.getroot()
    assert root.tag == "TestSuiteEntity"
    assert root.find("name").text == "Login Suite"
    assert root.find("testSuiteGuid").text is not None


def test_creates_suite_with_test_cases(tmp_path):
    suite_path = tmp_path / "suite.ts"
    test_cases = ["Test Cases/Login", "Test Cases/Logout"]
    create_test_suite("Suite", str(suite_path), test_cases=test_cases)

    tree = ElementTree.parse(suite_path)
    root = tree.getroot()
    links = root.findall("testCaseLink")
    assert len(links) == 2
    assert links[0].find("testCaseId").text == "Test Cases/Login"
    assert links[1].find("testCaseId").text == "Test Cases/Logout"


def test_creates_suite_with_description(tmp_path):
    suite_path = tmp_path / "suite.ts"
    create_test_suite("Suite", str(suite_path), description="Authentication tests")

    tree = ElementTree.parse(suite_path)
    root = tree.getroot()
    assert root.find("description").text == "Authentication tests"


def test_empty_name_raises(tmp_path):
    with pytest.raises(ValueError, match="suite_name"):
        create_test_suite("", str(tmp_path / "suite.ts"))


def test_empty_path_raises():
    with pytest.raises(ValueError, match="suite_path"):
        create_test_suite("Suite", "")


def test_xml_special_chars_escaped(tmp_path):
    suite_path = tmp_path / "suite.ts"
    create_test_suite("Suite <A&B>", str(suite_path), description="Desc with <&>")

    tree = ElementTree.parse(suite_path)
    root = tree.getroot()
    assert root.find("name").text == "Suite <A&B>"
    assert root.find("description").text == "Desc with <&>"
