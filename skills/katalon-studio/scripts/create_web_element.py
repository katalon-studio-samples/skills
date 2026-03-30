#!/usr/bin/env python3
"""
Create a new Katalon Studio web element (Object Repository) file.
"""

import uuid
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

VALID_SELECTOR_METHODS = {"XPATH", "CSS", "ID", "NAME", "TAG_NAME", "CLASS_NAME", "LINK_TEXT", "PARTIAL_LINK_TEXT"}


def create_web_element(
    element_name: str,
    element_path: str,
    selector_method: str = "XPATH",
    selector_value: str = "",
    element_id: str = "",
    element_css: str = "",
    element_name_attr: str = "",
    element_tag: str = "",
    description: str = "",
    smart_locator: str = "",
) -> Path:
    """
    Create a new web element XML file for the Object Repository.

    Args:
        element_name: Name of the element
        element_path: Path relative to "Object Repository" folder
        selector_method: XPATH, CSS, ID, NAME, TAG_NAME, CLASS_NAME, etc.
        selector_value: The selector value for the chosen method
        element_id: HTML id attribute (optional)
        element_css: CSS selector (optional)
        element_name_attr: HTML name attribute (optional)
        element_tag: HTML tag name (optional)
        description: Element description
        smart_locator: Playwright-format smart locator string (optional).
            When provided, smartLocatorEnabled is set to true and the value
            is stored in smartLocatorCollection. The traditional selector
            is preserved as a fallback. Examples:
            - 'internal:role(button, name="Login"i)'
            - 'internal:text("Submit"i)'
            - 'internal:attr([data-testid="login-btn"])'

    Returns:
        Path to the created web element file.

    Raises:
        ValueError: If element_name or element_path is empty, or selector_method is invalid.
    """
    if not element_name or not element_name.strip():
        raise ValueError("element_name must not be empty")
    if not element_path or not element_path.strip():
        raise ValueError("element_path must not be empty")
    if selector_method and selector_method not in VALID_SELECTOR_METHODS:
        raise ValueError(
            f"Invalid selector_method '{selector_method}'. "
            f"Must be one of: {', '.join(sorted(VALID_SELECTOR_METHODS))}"
        )

    element_guid = str(uuid.uuid4())

    # Build selector collection
    selector_entries = []

    if selector_method and selector_value:
        selector_entries.append(f"""      <entry>
         <key>{xml_escape(selector_method)}</key>
         <value>{xml_escape(selector_value)}</value>
      </entry>""")

    selector_collection = "\n".join(selector_entries)

    # Build web element properties
    properties = []

    if element_id:
        properties.append(f"""   <webElementProperties>
      <isSelected>true</isSelected>
      <matchCondition>equals</matchCondition>
      <name>id</name>
      <type>Main</type>
      <value>{xml_escape(element_id)}</value>
   </webElementProperties>""")

    if element_css:
        properties.append(f"""   <webElementProperties>
      <isSelected>true</isSelected>
      <matchCondition>equals</matchCondition>
      <name>css</name>
      <type>Main</type>
      <value>{xml_escape(element_css)}</value>
   </webElementProperties>""")

    if element_name_attr:
        properties.append(f"""   <webElementProperties>
      <isSelected>true</isSelected>
      <matchCondition>equals</matchCondition>
      <name>name</name>
      <type>Main</type>
      <value>{xml_escape(element_name_attr)}</value>
   </webElementProperties>""")

    if element_tag:
        properties.append(f"""   <webElementProperties>
      <isSelected>true</isSelected>
      <matchCondition>equals</matchCondition>
      <name>tag</name>
      <type>Main</type>
      <value>{xml_escape(element_tag)}</value>
   </webElementProperties>""")

    properties_xml = "\n".join(properties)

    # Build smart locator XML if provided
    smart_locator_xml = ""
    if smart_locator:
        smart_locator_xml = f"""   <smartLocatorEnabled>true</smartLocatorEnabled>
   <smartLocatorCollection>
      <entry>
         <key>SMART_LOCATOR</key>
         <value>{xml_escape(smart_locator)}</value>
      </entry>
   </smartLocatorCollection>"""
    else:
        smart_locator_xml = "   <smartLocatorEnabled>false</smartLocatorEnabled>"

    safe_name = xml_escape(element_name)
    safe_desc = xml_escape(description)
    element_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<WebElementEntity>
   <description>{safe_desc}</description>
   <name>{safe_name}</name>
   <tag></tag>
   <elementGuidId>{element_guid}</elementGuidId>
   <selectorCollection>
{selector_collection}
   </selectorCollection>
   <selectorMethod>{selector_method}</selectorMethod>
{smart_locator_xml}
   <useRalativeImagePath>false</useRalativeImagePath>
{properties_xml}
</WebElementEntity>
"""

    # Create the path if it doesn't exist
    full_path = Path(element_path)
    full_path.parent.mkdir(parents=True, exist_ok=True)

    with open(full_path, "w") as f:
        f.write(element_content)

    print(f"✅ Created web element: {element_name}")
    print(f"   Location: {full_path}")

    return full_path


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Create a Katalon Studio web element (.rs) file")
    parser.add_argument("element_name", help="Name of the element (e.g. 'btnLogin')")
    parser.add_argument("element_path", help="Path for the .rs file (e.g. 'Object Repository/Pages/Login/btnLogin.rs')")
    parser.add_argument("selector_method", help="Selector method: XPATH, CSS, ID, NAME, TAG_NAME, CLASS_NAME")
    parser.add_argument("selector_value", help="Selector value for the chosen method")
    parser.add_argument("--smart-locator", dest="smart_locator", default="",
                        help="Playwright-format smart locator string (e.g. 'internal:role(button, name=\"Login\"i)')")

    args = parser.parse_args()

    create_web_element(args.element_name, args.element_path, args.selector_method,
                       args.selector_value, smart_locator=args.smart_locator)
