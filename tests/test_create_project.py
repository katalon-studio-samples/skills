"""Tests for create_project.py"""

import pytest
from pathlib import Path
from xml.etree import ElementTree

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "katalon-studio" / "scripts"))

from create_project import create_project


def test_creates_directory_structure(tmp_path):
    result = create_project("MyProject", str(tmp_path))
    assert result == tmp_path / "MyProject"
    assert result.is_dir()

    expected_dirs = [
        "Checkpoints", "Data Files", "Drivers", "Include/config",
        "Include/scripts/groovy", "Include/features", "Keywords", "Libs",
        "Object Repository", "Plugins", "Profiles", "Reports", "Scripts",
        "settings/internal", "settings/external", "Test Cases",
        "Test Listeners", "Test Suites", ".cache", "bin",
    ]
    for d in expected_dirs:
        assert (result / d).is_dir(), f"Missing directory: {d}"


def test_creates_prj_file(tmp_path):
    result = create_project("MyProject", str(tmp_path))
    prj_file = result / "MyProject.prj"
    assert prj_file.exists()

    tree = ElementTree.parse(prj_file)
    root = tree.getroot()
    assert root.tag == "Project"
    assert root.find("name").text == "MyProject"
    assert root.find("UUID").text is not None
    assert root.find("type").text == "WEBUI"


def test_creates_gitignore(tmp_path):
    result = create_project("MyProject", str(tmp_path))
    gitignore = result / ".gitignore"
    assert gitignore.exists()
    content = gitignore.read_text()
    assert "bin/" in content
    assert "Reports/" in content


def test_creates_default_profile(tmp_path):
    result = create_project("MyProject", str(tmp_path))
    profile = result / "Profiles" / "default.glbl"
    assert profile.exists()

    tree = ElementTree.parse(profile)
    root = tree.getroot()
    assert root.find("defaultProfile").text == "true"


def test_creates_log_properties(tmp_path):
    result = create_project("MyProject", str(tmp_path))
    log_props = result / "Include" / "config" / "log.properties"
    assert log_props.exists()


def test_empty_name_raises():
    with pytest.raises(ValueError, match="must not be empty"):
        create_project("")


def test_whitespace_name_raises():
    with pytest.raises(ValueError, match="must not be empty"):
        create_project("   ")


def test_xml_special_chars_escaped(tmp_path):
    result = create_project("Test <&> Project", str(tmp_path))
    prj_file = result / "Test <&> Project.prj"
    assert prj_file.exists()

    tree = ElementTree.parse(prj_file)
    root = tree.getroot()
    assert root.find("name").text == "Test <&> Project"
