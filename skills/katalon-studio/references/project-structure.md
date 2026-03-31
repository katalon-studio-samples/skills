# Katalon Studio Project Structure

This document explains the complete directory structure of a Katalon Studio project.

## Project Root

The project root contains the `.prj` file and several configuration files:

- `<project-name>.prj` - Main project file (XML) containing project metadata, UUID, and configuration
- `.project` - Eclipse project file (auto-generated)
- `.classpath` - Java classpath configuration (auto-generated)
- `console.properties` - Console execution properties
- `.gitignore` - Git ignore patterns for Katalon projects

## Directory Structure

### Test Cases (`Test Cases/`)

Contains test case definitions as `.tc` XML files. Test cases can be organized into folders.

**File format**: `.tc` (XML)
**Purpose**: Define test scenarios with test steps, variables, and metadata
**Structure**:
- Each test case has a unique GUID
- Can define variables with default values
- Variables can be bound to test data or global variables
- Can be executed standalone or as part of test suites

**Organization**: Group related test cases into subdirectories (e.g., `Test Cases/Login/`, `Test Cases/Checkout/`)

### Object Repository (`Object Repository/`)

Contains web element definitions as `.rs` XML files. Elements represent UI components for testing.

**File format**: `.rs` (XML)
**Purpose**: Store locator strategies and element properties
**Structure**:
- Each element has a unique GUID
- Supports multiple selector methods: XPATH, CSS, ID, NAME, TAG_NAME, CLASS_NAME
- Can define element properties (id, name, tag, css, xpath, etc.)
- Uses `selectorMethod` to specify which locator to use

**Organization**: Organize by page or component (e.g., `Object Repository/Pages/Login/`, `Object Repository/Components/`)

### Keywords (`Keywords/`)

Contains custom keyword classes written in Groovy.

**File format**: `.groovy`
**Purpose**: Create reusable test functions and business logic
**Structure**:
- Groovy classes with `@Keyword` annotated methods
- Package structure mirrors directory structure
- Can import Katalon built-in keywords and other libraries
- Methods can have parameters and return values

**Organization**: Group keywords by functionality (e.g., `Keywords/authentication/`, `Keywords/utils/`)

### Test Suites (`Test Suites/`)

Contains test suite definitions and test suite collection definitions as `.ts` XML files, plus `.groovy` scripts.

**File formats**: `.ts` (XML), `.groovy` (script)

#### Test Suites

**Root element**: `<TestSuiteEntity>`
**Purpose**: Group and execute multiple test cases together
**Structure**:
- Links to multiple test cases
- Can bind test data to test case variables
- Supports data-driven testing with iteration
- Configures execution settings (rerun, timeout, etc.)

#### Test Suite Collections

**Root element**: `<TestSuiteCollectionEntity>`
**File extension**: `.ts` (same as regular test suites — NOT `.tsc`)
**Purpose**: Execute multiple test suites together with configurable browsers, profiles, and parallelism
**Structure**:
- Links to multiple test suites via `<testSuiteRunConfiguration>` entries
- Each entry specifies a `runConfigurationId` (browser/environment), `profileName` (execution profile), and `groupName` (for parallel grouping)
- Controls parallel execution via `<maxConcurrentInstances>`
- Supports cross-browser and cross-environment execution

**Organization**: Group suites by feature or test type (e.g., `Test Suites/Regression/`, `Test Suites/Smoke/`)

### Profiles (`Profiles/`)

Contains execution profiles as `.glbl` XML files with global variables.

**File format**: `.glbl` (XML)
**Purpose**: Define environment-specific variables (dev, staging, prod)
**Structure**:
- Each profile contains GlobalVariableEntity elements
- Variables have name, initValue, and description
- One profile marked as `defaultProfile`
- Accessed via `GlobalVariable.<variableName>`

**Common profiles**: `default.glbl`, `dev.glbl`, `staging.glbl`, `prod.glbl`

### Data Files (`Data Files/`)

Contains test data files in various formats.

**File formats**: `.dat` (internal), `.xlsx`, `.csv`, `.json`, `.xml`
**Purpose**: Store test data for data-driven testing
**Usage**: Referenced in test suites to bind data to test case variables

### Test Listeners (`Test Listeners/`)

Contains test listener classes written in Groovy.

**File format**: `.groovy`
**Purpose**: Implement hooks for test execution lifecycle events
**Events**:
- `@BeforeTestCase` - Before each test case
- `@AfterTestCase` - After each test case
- `@BeforeTestSuite` - Before each test suite
- `@AfterTestSuite` - After each test suite

### Checkpoints (`Checkpoints/`)

Contains checkpoint files for data verification.

**Purpose**: Store expected data for comparison during test execution

### Include (`Include/`)

Contains project scripts, libraries, and configuration files.

**Subdirectories**:
- `Include/scripts/groovy/` - Additional Groovy scripts
- `Include/features/` - Cucumber feature files (BDD)
- `Include/config/` - Configuration files (e.g., `log.properties`)

### Reports (`Reports/`)

Contains test execution reports and logs.

**Generated during**: Test execution
**Formats**: HTML reports, JUnit XML, execution logs

### Libs (`Libs/`)

Contains external JAR libraries and dependencies.

**Purpose**: Store third-party libraries used in custom keywords

### Drivers (`Drivers/`)

Contains custom browser drivers if needed.

**Purpose**: Store specific versions of WebDriver executables (chromedriver, geckodriver, etc.)

### Plugins (`Plugins/`)

Contains Katalon Studio plugins.

**Purpose**: Store plugin files for extended functionality

### Scripts (`Scripts/`)

Contains helper scripts for the project.

**Purpose**: Store utility scripts, setup scripts, or automation helpers

### settings (`settings/`)

Contains Katalon Studio settings and configurations.

**Subdirectories**:
- `settings/internal/` - Internal Katalon settings (execution, browser configs)
- `settings/external/` - External integration settings (TestOps, plugins)

**Common settings files**:
- `com.kms.katalon.execution.properties` - Execution settings
- `com.kms.katalon.core.webui.chrome.properties` - Chrome browser settings
- `com.kms.katalon.integration.analytics.properties` - TestOps integration

### Build Artifacts (`.cache/`, `bin/`)

Auto-generated directories for build artifacts and cached files.

- `.cache/` - Katalon Studio cache files
- `bin/` - Compiled Groovy classes

**Note**: These should be added to `.gitignore`

## File Naming Conventions

### Test Cases
- Use descriptive names: `Login with valid credentials.tc`
- Use Title Case for readability
- Keep names concise but clear

### Object Repository
- Use camelCase prefixes: `btnSubmit.rs`, `txtUsername.rs`, `lnkForgotPassword.rs`
- Common prefixes:
  - `btn` - Button
  - `txt` / `input` - Input field
  - `lnk` - Link
  - `lbl` - Label
  - `chk` - Checkbox
  - `rdo` - Radio button
  - `drp` / `select` - Dropdown

### Keywords
- Use PascalCase for class names: `LoginHelpers.groovy`
- Use camelCase for method names: `loginWithCredentials()`

### Profiles
- Use lowercase with hyphens: `dev.glbl`, `staging.glbl`, `prod.glbl`

## Project Configuration File (.prj)

The `.prj` file is the main project descriptor:

```xml
<Project>
   <description>Project description</description>
   <name>project-name</name>
   <UUID>unique-project-id</UUID>
   <type>WEBUI</type>  <!-- WEBUI, API, MOBILE, or GENERIC -->
   <sourceContent>
      <!-- Source folder configuration -->
   </sourceContent>
</Project>
```

**Project types**:
- `WEBUI` - Web application testing
- `WEBSERVICE` - API/Web service testing
- `MOBILE` - Mobile application testing
- `GENERIC` - Generic testing project supporting all types
