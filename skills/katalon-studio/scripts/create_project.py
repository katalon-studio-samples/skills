#!/usr/bin/env python3
"""
Create a new Katalon Studio project with complete directory structure and configuration files.
"""

import sys
import uuid
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape


def create_project(project_name: str, project_path: str = ".") -> Path:
    """
    Create a new Katalon Studio project structure.

    Args:
        project_name: Name of the project
        project_path: Base path where project will be created

    Returns:
        Path to the created project directory.

    Raises:
        ValueError: If project_name is empty.
    """
    if not project_name or not project_name.strip():
        raise ValueError("project_name must not be empty")

    base_path = Path(project_path) / project_name

    # Create directory structure
    directories = [
        "Checkpoints",
        "Data Files",
        "Drivers",
        "Include/config",
        "Include/scripts/groovy",
        "Include/features",
        "Keywords",
        "Libs",
        "Object Repository",
        "Plugins",
        "Profiles",
        "Reports",
        "Scripts",
        "settings/internal",
        "settings/external",
        "Test Cases",
        "Test Listeners",
        "Test Suites",
        ".cache",
        "bin"
    ]

    for dir_path in directories:
        (base_path / dir_path).mkdir(parents=True, exist_ok=True)

    # Create .prj file
    project_uuid = str(uuid.uuid4())
    safe_name = xml_escape(project_name)
    prj_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<Project>
   <description></description>
   <name>{safe_name}</name>
   <tag></tag>
   <UUID>{project_uuid}</UUID>
   <freeLicense>false</freeLicense>
   <migratedVersion>5.9.0</migratedVersion>
   <pageLoadTimeout>0</pageLoadTimeout>
   <projectFileLocation>{xml_escape(str(base_path.absolute()))}/{safe_name}.prj</projectFileLocation>
   <sourceContent>
      <sourceFolderList>
         <sourceFolderConfiguration>
            <url>Include/scripts/groovy</url>
         </sourceFolderConfiguration>
      </sourceFolderList>
      <systemFolderList>
         <systemFolderConfiguration>
            <url>Include/scripts/groovy</url>
         </systemFolderConfiguration>
         <systemFolderConfiguration>
            <url>Include/features</url>
         </systemFolderConfiguration>
         <systemFolderConfiguration>
            <url>Include/config</url>
         </systemFolderConfiguration>
      </systemFolderList>
   </sourceContent>
   <timeStampInProperties>true</timeStampInProperties>
   <type>WEBUI</type>
</Project>
"""

    with open(base_path / f"{project_name}.prj", "w") as f:
        f.write(prj_content)

    # Create .gitignore
    gitignore_content = """# Katalon Studio
bin/
Libs/
.cache/
.classpath
.project
*.log
Reports/
"""

    with open(base_path / ".gitignore", "w") as f:
        f.write(gitignore_content)

    # Create console.properties
    console_props = """# Katalon Studio console properties
katalon.execute.console=true
"""

    with open(base_path / "console.properties", "w") as f:
        f.write(console_props)

    # Create default profile
    default_profile = """<?xml version="1.0" encoding="UTF-8"?>
<GlobalVariableEntities>
   <description></description>
   <name>default</name>
   <tag></tag>
   <defaultProfile>true</defaultProfile>
</GlobalVariableEntities>
"""

    with open(base_path / "Profiles/default.glbl", "w") as f:
        f.write(default_profile)

    # Create log.properties
    log_props = """# Katalon Studio logging configuration
log4j.rootLogger=INFO, console, file

log4j.appender.console=org.apache.log4j.ConsoleAppender
log4j.appender.console.layout=org.apache.log4j.PatternLayout
log4j.appender.console.layout.ConversionPattern=%d{yyyy-MM-dd HH:mm:ss} %-5p %c{1}:%L - %m%n

log4j.appender.file=org.apache.log4j.RollingFileAppender
log4j.appender.file.File=katalon.log
log4j.appender.file.MaxFileSize=10MB
log4j.appender.file.MaxBackupIndex=5
log4j.appender.file.layout=org.apache.log4j.PatternLayout
log4j.appender.file.layout.ConversionPattern=%d{yyyy-MM-dd HH:mm:ss} %-5p %c{1}:%L - %m%n
"""

    with open(base_path / "Include/config/log.properties", "w") as f:
        f.write(log_props)

    print(f"✅ Created Katalon Studio project: {project_name}")
    print(f"   Location: {base_path.absolute()}")
    print(f"   Project file: {project_name}.prj")

    return base_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python create_project.py <project-name> [project-path]")
        sys.exit(1)

    project_name = sys.argv[1]
    project_path = sys.argv[2] if len(sys.argv) > 2 else "."

    create_project(project_name, project_path)
