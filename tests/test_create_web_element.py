"""Tests for create_web_element.py"""

import pytest
from pathlib import Path
from xml.etree import ElementTree

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "katalon-studio" / "scripts"))

from create_web_element import create_web_element


def test_creates_basic_element(tmp_path):
    el_path = tmp_path / "btnLogin.rs"
    result = create_web_element("btnLogin", str(el_path), "XPATH", "//button[@id='login']")
    assert result == el_path
    assert el_path.exists()

    tree = ElementTree.parse(el_path)
    root = tree.getroot()
    assert root.tag == "WebElementEntity"
    assert root.find("name").text == "btnLogin"
    assert root.find("selectorMethod").text == "XPATH"


def test_creates_element_with_properties(tmp_path):
    el_path = tmp_path / "el.rs"
    create_web_element(
        "el", str(el_path),
        element_id="login-btn",
        element_css=".btn-login",
        element_name_attr="login",
        element_tag="button",
    )

    tree = ElementTree.parse(el_path)
    root = tree.getroot()
    props = root.findall("webElementProperties")
    assert len(props) == 4
    prop_names = [p.find("name").text for p in props]
    assert "id" in prop_names
    assert "css" in prop_names
    assert "name" in prop_names
    assert "tag" in prop_names


def test_creates_element_with_smart_locator(tmp_path):
    el_path = tmp_path / "el.rs"
    create_web_element(
        "el", str(el_path),
        smart_locator='internal:role(button, name="Login"i)',
    )

    tree = ElementTree.parse(el_path)
    root = tree.getroot()
    assert root.find("smartLocatorEnabled").text == "true"
    assert root.find(".//smartLocatorCollection/entry/value").text == 'internal:role(button, name="Login"i)'


def test_smart_locator_disabled_by_default(tmp_path):
    el_path = tmp_path / "el.rs"
    create_web_element("el", str(el_path))

    tree = ElementTree.parse(el_path)
    root = tree.getroot()
    assert root.find("smartLocatorEnabled").text == "false"


def test_invalid_selector_method_raises(tmp_path):
    with pytest.raises(ValueError, match="Invalid selector_method"):
        create_web_element("el", str(tmp_path / "el.rs"), selector_method="INVALID")


def test_empty_name_raises(tmp_path):
    with pytest.raises(ValueError, match="element_name"):
        create_web_element("", str(tmp_path / "el.rs"))


def test_empty_path_raises():
    with pytest.raises(ValueError, match="element_path"):
        create_web_element("el", "")


def test_xml_special_chars_escaped(tmp_path):
    el_path = tmp_path / "el.rs"
    create_web_element(
        "btn<Login>", str(el_path),
        selector_method="XPATH",
        selector_value="//div[@class='a&b']",
        description="Element with <special> & chars",
    )

    tree = ElementTree.parse(el_path)
    root = tree.getroot()
    assert root.find("name").text == "btn<Login>"
    assert root.find("description").text == "Element with <special> & chars"
