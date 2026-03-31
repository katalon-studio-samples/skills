---
name: katalon-studio
description: Use this skill when working with Katalon Studio projects, including test automation development, framework configuration, plugin integration, or troubleshooting. Examples (1) User is developing automated tests in Katalon Studio and needs help with test script optimization. user 'I'm having trouble with my Katalon test script - it's running slowly and sometimes fails to find elements' assistant 'Let me use the katalon-studio skill to help optimize your test script and improve element detection reliability' (2) User wants to integrate a custom Groovy library into their Katalon project. user 'How can I add external JAR dependencies to my Katalon Studio project using Gradle?' assistant 'I'll use the katalon-studio skill to guide you through the process of adding external dependencies to your Katalon project'
---

# Katalon Studio

## Overview

Katalon Studio is an automation testing platform for web, API, mobile, and desktop applications. This skill provides comprehensive support for creating, maintaining, and troubleshooting Katalon Studio test projects with focus on web UI testing.

## When to Use This Skill

Use this skill when the user requests:

- Creating a new Katalon Studio project from scratch
- Adding test cases, test suites, or object repository items
- Writing or refactoring custom keywords in Groovy
- Setting up execution profiles with global variables
- Configuring test data for data-driven testing
- Troubleshooting test failures or element locator issues
- Integrating with Katalon TestOps, CI/CD pipelines, or plugins
- Understanding Katalon project structure or best practices
- Converting manual test cases to automated Katalon tests
- Optimizing test execution or improving test reliability

## MCP Tools vs. Direct File Editing

When the Katalon Studio MCP server is connected, prefer its tools for creating and updating project components (`createTestCase`, `updateTestCase`, `createWebTestObject`, `updateWebTestObject`, `createTestSuite`, `updateTestSuite`, etc.). MCP tools handle XML structure, GUIDs, and validation automatically.

When the MCP server is unavailable (e.g., Katalon Studio not running, or using a CLI-only workflow), create and edit the XML files directly using the templates in this document. Generate a UUID v4 for any GUID fields (`testCaseGuid`, `elementGuidId`, `testSuiteGuid`, variable `id`).

## File Extension Rule

**Only use file extensions documented in this skill.** Do not infer extensions from naming patterns or general knowledge. When in doubt, check an existing project file before creating a new one. The complete list of Katalon file extensions:

| Extension | Used by |
|-----------|---------|
| `.tc` | Test cases |
| `.rs` | Test objects (Object Repository) |
| `.ts` | Test suites AND test suite collections |
| `.glbl` | Execution profiles |
| `.groovy` | Scripts, keywords, test listeners |
| `.prj` | Project file |
| `.dat` | Internal test data |

Note that test suites and test suite collections share the `.ts` extension — they are distinguished by their root XML element (`<TestSuiteEntity>` vs `<TestSuiteCollectionEntity>`).

## Core Capabilities

### 1. Project Creation and Setup

To create a new Katalon Studio project, set up the directory structure, project file, and default profile.

**Directory structure** — create all required directories:

```bash
mkdir -p <project-name>/{Checkpoints,"Data Files",Drivers,Include/{config,scripts/groovy,features},Keywords,Libs,"Object Repository",Plugins,Profiles,Reports,Scripts,settings/{internal,external},"Test Cases","Test Listeners","Test Suites",.cache,bin}
```

**Project file** (`<project-name>.prj`) — XML with a unique UUID:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Project>
   <description></description>
   <name>MyProject</name>
   <tag></tag>
   <UUID><!-- generate UUID v4 --></UUID>
   <freeLicense>false</freeLicense>
   <migratedVersion>5.9.0</migratedVersion>
   <pageLoadTimeout>0</pageLoadTimeout>
   <projectFileLocation>/path/to/MyProject/MyProject.prj</projectFileLocation>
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
```

**Default profile** (`Profiles/default.glbl`):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<GlobalVariableEntities>
   <description></description>
   <name>default</name>
   <tag></tag>
   <defaultProfile>true</defaultProfile>
</GlobalVariableEntities>
```

**Additional files to create**:
- Copy `assets/.gitignore` to the project root
- Copy `assets/settings/internal/com.kms.katalon.execution.properties` to `settings/internal/`
- Create `console.properties` with `katalon.execute.console=true`
- Create `Include/config/log.properties` with log4j configuration

**When to use**: User requests "create a new Katalon project" or "set up Katalon Studio project"

**After creation**: Guide the user to open the project in Katalon Studio, or continue adding test cases and objects.

### 2. Test Case Development

#### Creating Test Cases

Each test case is a `.tc` XML file with a unique GUID. Create the file directly in the `Test Cases/` directory.

**Basic test case** (no variables):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<TestCaseEntity>
   <description>Test user login functionality</description>
   <name>Login Test</name>
   <tag></tag>
   <comment></comment>
   <testCaseGuid><!-- generate UUID v4 --></testCaseGuid>
</TestCaseEntity>
```

**Test case with variables** (for data-driven testing or global variable binding):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<TestCaseEntity>
   <description>Test user login functionality</description>
   <name>Login Test</name>
   <tag></tag>
   <comment></comment>
   <testCaseGuid><!-- generate UUID v4 --></testCaseGuid>
   <variable>
      <defaultValue>GlobalVariable.username</defaultValue>
      <description>User login name</description>
      <id><!-- generate UUID v4 --></id>
      <masked>false</masked>
      <name>username</name>
   </variable>
   <variable>
      <defaultValue>GlobalVariable.password</defaultValue>
      <description>User password</description>
      <id><!-- generate UUID v4 --></id>
      <masked>true</masked>
      <name>password</name>
   </variable>
</TestCaseEntity>
```

**Test Case Structure**:
- Each test case is an XML file with `.tc` extension
- Contains test case metadata (name, description, GUID)
- Can define variables that accept data from test suites or global variables
- Variables can be masked for sensitive data (passwords, API keys)

**Manual vs Script Mode**:
- **Manual mode**: Test case contains only XML structure; test steps are added via Katalon Studio GUI
- **Script mode**: Test case includes a corresponding `.groovy` file with programmatic test logic

When creating test cases, generate the XML structure first. Users can then either:
1. Add test steps in Katalon Studio's Manual view (record and playback)
2. Switch to Script view and write Groovy code using Katalon's built-in keywords

#### Writing Test Scripts

For scripted test cases, write Groovy code using Katalon's built-in keywords. Reference `references/katalon-api.md` for the complete API.

**Common test script pattern**:

```groovy
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable

// Open browser and navigate
WebUI.openBrowser(GlobalVariable.baseUrl)

// Interact with elements
WebUI.setText(findTestObject('Page_Login/input_Username'), username)
WebUI.setText(findTestObject('Page_Login/input_Password'), password)
WebUI.click(findTestObject('Page_Login/btn_Login'))

// Verify results
WebUI.waitForElementPresent(findTestObject('Page_Dashboard/header_Welcome'), 10)
WebUI.verifyElementText(findTestObject('Page_Dashboard/header_Welcome'), 'Welcome')

// Cleanup
WebUI.closeBrowser()
```

Load `references/katalon-api.md` when writing test scripts to access the complete keyword reference.

### 3. Object Repository Management

#### Creating Web Elements

Web elements are `.rs` XML files in the `Object Repository/` directory. Each element stores locator strategies for finding UI components during test execution.

**Basic web element** (single selector):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<WebElementEntity>
   <description>Login button</description>
   <name>btnLogin</name>
   <tag></tag>
   <elementGuidId><!-- generate UUID v4 --></elementGuidId>
   <selectorCollection>
      <entry>
         <key>XPATH</key>
         <value>//button[@id='login']</value>
      </entry>
   </selectorCollection>
   <selectorMethod>XPATH</selectorMethod>
   <smartLocatorEnabled>false</smartLocatorEnabled>
   <useRalativeImagePath>false</useRalativeImagePath>
</WebElementEntity>
```

**Web element with properties** (id, css, name, tag attributes):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<WebElementEntity>
   <description>Username input field</description>
   <name>inputUsername</name>
   <tag></tag>
   <elementGuidId><!-- generate UUID v4 --></elementGuidId>
   <selectorCollection>
      <entry>
         <key>XPATH</key>
         <value>//input[@name='username']</value>
      </entry>
      <entry>
         <key>CSS</key>
         <value>input[name='username']</value>
      </entry>
   </selectorCollection>
   <selectorMethod>XPATH</selectorMethod>
   <smartLocatorEnabled>false</smartLocatorEnabled>
   <useRalativeImagePath>false</useRalativeImagePath>
   <webElementProperties>
      <isSelected>true</isSelected>
      <matchCondition>equals</matchCondition>
      <name>name</name>
      <type>Main</type>
      <value>username</value>
   </webElementProperties>
   <webElementProperties>
      <isSelected>true</isSelected>
      <matchCondition>equals</matchCondition>
      <name>tag</name>
      <type>Main</type>
      <value>input</value>
   </webElementProperties>
</WebElementEntity>
```

**Naming Conventions**:
- `btn` - Buttons (btnSubmit, btnLogin)
- `txt` or `input` - Input fields (txtUsername, inputEmail)
- `lnk` - Links (lnkForgotPassword)
- `lbl` - Labels (lblError)
- `chk` - Checkboxes (chkRememberMe)
- `drp` or `select` - Dropdowns (drpCountry)

**Selector Methods**:
  - BASIC - Attributes (combines active webElementProperties)
  - XPATH - XPath expression
  - CSS - CSS selector
  - IMAGE - Image-based recognition
  
**Organization**: Group objects by page or component:
- `Object Repository/Pages/Login/` - All Login page elements
- `Object Repository/Pages/Checkout/` - All Checkout page elements
- `Object Repository/Components/Header/` - Reusable header components

#### Selector Best Practices

When helping users create or fix selectors:

1. **Prefer ID selectors** when elements have stable IDs:
   ```xml
   <selectorMethod>ID</selectorMethod>
   <value>submit-button</value>
   ```

2. **Use XPath for complex conditions**:
   ```xpath
   //button[contains(@class, 'submit') and contains(text(), 'Login')]
   ```

3. **Use CSS for simple hierarchies**:
   ```css
   div.login-form > input[name='username']
   ```

4. **Avoid brittle selectors**:
   - Don't rely on auto-generated IDs with numbers: `element_1234`
   - Don't use absolute paths: `/html/body/div[1]/div[2]/button`
   - Prefer attributes over position when possible

5. **Use smart locators** for semantic, resilient element identification (see Smart Locators section below)

#### Smart Locators

Smart locators are a Katalon selector strategy built on **Playwright's InjectedScript engine**. Instead of matching elements by static DOM attributes (XPath, CSS, ID), they find elements by **semantic properties**: accessibility roles, ARIA attributes, visible text, and structural context.

**Smart locators are NOT self-healing.** They are distinct features:

| | Smart Locators | Self-Healing |
|---|---|---|
| **Purpose** | Alternative locating *strategy* based on semantic matching | Recovery *mechanism* when a primary locator fails at runtime |
| **When active** | Selected as the primary selector method on a test object | Triggers only after the primary locator fails to find an element |
| **How it works** | Playwright-based JS algorithm analyzes accessibility tree, roles, text | Tries alternative XPaths/CSS ranked by stability; stores healing history |
| **Data storage** | `smartLocatorCollection` in the `.rs` file | `broken-test-objects-v2.json` in Reports/Self-healing/ |

Smart locators *can* be used as one fallback strategy within self-healing, but they serve fundamentally different purposes.

##### How Smart Locators Work

1. **BiDi injection**: Two JavaScript bundles (`smart-locator-bundle.js` and `smart-locator.js`) are injected into the page via the WebDriver BiDi protocol
2. **Element finding**: The injected `window.katalonSmartLocator.find_element_by_smart_locator(locatorString)` function executes Playwright's `InjectedScript.querySelector()` against the DOM
3. **Semantic matching**: The algorithm evaluates elements by:
   - **ARIA roles**: button, link, heading, checkbox, combobox, etc.
   - **Accessible names**: `aria-label`, `aria-labelledby`, associated `<label>` elements
   - **ARIA states**: `aria-checked`, `aria-pressed`, `aria-selected`, `aria-expanded`, `aria-disabled`, `aria-level`
   - **Visible text**: `textContent` with normalized whitespace
   - **Semantic HTML**: `<button>` → button role, `<a href>` → link role, `<h1>`-`<h6>` → heading role, `<input type=checkbox>` → checkbox role, etc.
   - **HTML attributes**: name, id, placeholder, alt, title

##### Smart Locator Selector Syntax

Smart locator strings follow Playwright's selector format:

```
# Role-based (most common)
internal:role(button, name="Login"i)
internal:role(link, name="Sign Up")
internal:role(heading, name="Welcome", level=1)
internal:role(checkbox, name="Remember me", checked=true)

# Text-based
internal:text("Submit Order"i)
text="exact match"
text=/regex pattern/i

# Attribute-based
internal:attr([data-testid="login-btn"])
internal:testid(login-btn)

# CSS/XPath fallback within smart locator
css=div.login-form > button
xpath=//button[@type='submit']

# Chained selectors (parent >> child)
internal:role(dialog) >> internal:role(button, name="Confirm")
```

The `i` suffix indicates case-insensitive matching.

##### How Smart Locators Are Stored in .rs Files

Test objects with smart locators include two additional XML elements beyond the standard format:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<WebElementEntity>
   <description></description>
   <name>btnLogin</name>
   <tag></tag>
   <elementGuidId>76a8617c-2ee9-48e8-bb93-caf3c2884548</elementGuidId>
   <selectorCollection>
      <entry>
         <key>XPATH</key>
         <value>//button[@id='login']</value>
      </entry>
      <entry>
         <key>CSS</key>
         <value>button#login</value>
      </entry>
   </selectorCollection>
   <selectorMethod>XPATH</selectorMethod>
   <smartLocatorEnabled>true</smartLocatorEnabled>
   <smartLocatorCollection>
      <entry>
         <key>SMART_LOCATOR</key>
         <value>internal:role(button, name="Login"i)</value>
      </entry>
   </smartLocatorCollection>
   <useRalativeImagePath>false</useRalativeImagePath>
</WebElementEntity>
```

Key storage details:
- **`<smartLocatorEnabled>`**: Boolean flag. When `true`, Katalon overrides the `selectorMethod` to `SMART_LOCATOR` at runtime regardless of what `<selectorMethod>` says in the XML
- **`<smartLocatorCollection>`**: Map of `<entry>` elements with `<key>` and `<value>`, parallel to `selectorCollection`. Key is `SMART_LOCATOR`, value is the Playwright-format selector string
- **`selectorCollection` is preserved**: Traditional selectors remain in the file as fallbacks. The smart locator is an additional layer, not a replacement
- The runtime `TestObject` maintains these as two separate maps: `selectorCollection` (for XPATH/CSS/BASIC/IMAGE) and `smartSelectorCollection` (for SMART_LOCATOR)

##### Requirements for Smart Locators

Smart locators require all three conditions:
1. **Setting enabled**: `RunConfiguration.SMART_LOCATOR_SETTING_ENABLE = true`
2. **License allows it**: `RunConfiguration.SMART_LOCATOR_MODE = true`
3. **Browser supports BiDi**: Driver must implement `HasBiDi` (Chrome, Edge, Firefox with BiDi support)

If any condition is not met, Katalon falls back to the traditional `selectorMethod`.

##### Smart Wait (Companion Feature)

Smart locators are complemented by a **smart wait** system (`smart-wait.js`, coordinated by `KatalonSmartEventListener`):
- Monitors DOM changes via `MutationObserver` — waits 400ms after mutations stop
- Tracks AJAX/Fetch requests — waits for all `XMLHttpRequest` to reach `readyState === 4`
- 30-second default timeout
- Automatically triggers before element-finding operations when enabled

##### Creating Test Objects with Smart Locators

To add a smart locator to a web element, create or edit the `.rs` file to include `<smartLocatorEnabled>true</smartLocatorEnabled>` and a `<smartLocatorCollection>` block alongside the traditional `selectorCollection`. See the XML example above for the complete format.

The traditional selectors (`selectorCollection`) are preserved as fallbacks — the smart locator is an additional layer, not a replacement.

### 4. Custom Keywords Development

Custom keywords are reusable Groovy functions that encapsulate common test logic. Reference `references/groovy-patterns.md` for comprehensive patterns and examples.

**Creating Custom Keywords**:

1. Create a Groovy class file in the `Keywords/` directory
2. Use package names that mirror directory structure
3. Annotate methods with `@Keyword`
4. Import required Katalon classes

**Example structure**:

```groovy
package authentication

import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.annotation.Keyword
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable

class LoginKeywords {

    @Keyword
    def login(String username, String password) {
        WebUI.setText(findTestObject('Page_Login/input_Username'), username)
        WebUI.setEncryptedText(findTestObject('Page_Login/input_Password'), password)
        WebUI.click(findTestObject('Page_Login/btn_Login'))
        WebUI.waitForPageLoad(GlobalVariable.timeout)
    }

    @Keyword
    def logout() {
        WebUI.click(findTestObject('Header/btn_Logout'))
        WebUI.waitForPageLoad(GlobalVariable.timeout)
    }
}
```

**Calling Custom Keywords in Test Cases**:

Custom keywords can be called in test cases using two methods:

1. **Using CustomKeywords class (Recommended for Manual Mode)**:
   ```groovy
   // Methods do NOT need to be static for this syntax
   CustomKeywords.'authentication.LoginKeywords.login'('testuser', 'password123')
   CustomKeywords.'authentication.LoginKeywords.logout'()
   ```
   - Katalon automatically instantiates the class
   - Steps appear cleanly in Manual mode view
   - Best for maintainability through the GUI
   - Works with both static and instance methods

2. **Using explicit instantiation**:
   ```groovy
   import authentication.LoginKeywords

   LoginKeywords loginKeywords = new LoginKeywords()
   loginKeywords.login('testuser', 'password123')
   loginKeywords.logout()
   ```
   - More traditional OOP approach
   - Useful when you need to maintain state between calls
   - Cleaner syntax in complex scripts

**When to use static methods**:

Static is NOT required for the CustomKeywords syntax. However, use static when:
- Calling custom keywords from within other custom keywords
- Calling from BDD step definitions
- Methods are purely utility functions with no state

```groovy
// In another custom keyword class
@Keyword
def complexWorkflow() {
    // If login() is static, call directly:
    LoginKeywords.login('user', 'pass')

    // If login() is instance method, need to instantiate:
    def loginKeywords = new LoginKeywords()
    loginKeywords.login('user', 'pass')
}
```

**Best Practice**: Keep custom keyword methods as instance methods (non-static) unless there's a specific reason for static. Use the `CustomKeywords.'package.Class.method'()` syntax in test cases for best GUI integration.

**When to create custom keywords**:
- Logic is repeated across multiple test cases
- Complex workflows need to be abstracted (multi-step checkout, complex form filling)
- Test maintenance would benefit from centralized logic
- Business-level actions need readable names (placeOrder, addToCart, vs low-level clicks)

**Keyword organization patterns**:
- `Keywords/pages/` - Page-specific keywords (LoginPage.groovy, CheckoutPage.groovy)
- `Keywords/utils/` - Utility keywords (DateUtils.groovy, StringUtils.groovy)
- `Keywords/business/` - Business logic keywords (OrderProcessing.groovy, UserManagement.groovy)

Load `references/groovy-patterns.md` when writing custom keywords to access comprehensive patterns including:
- Page Object Model pattern
- Fluent interface pattern
- Wait and retry patterns
- Error handling patterns
- Data-driven test helpers

See `assets/example_custom_keyword.groovy` for a template.

### 5. Test Suite Configuration

Test suites are `.ts` XML files in the `Test Suites/` directory that group and execute multiple test cases.

**Basic test suite**:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<TestSuiteEntity>
   <description>Authentication test suite</description>
   <name>Login Suite</name>
   <tag></tag>
   <isRerun>false</isRerun>
   <mailRecipient></mailRecipient>
   <numberOfRerun>0</numberOfRerun>
   <pageLoadTimeout>30</pageLoadTimeout>
   <pageLoadTimeoutDefault>true</pageLoadTimeoutDefault>
   <rerunFailedTestCasesOnly>false</rerunFailedTestCasesOnly>
   <testSuiteGuid><!-- generate UUID v4 --></testSuiteGuid>
   <testCaseLink>
      <guid><!-- generate UUID v4 --></guid>
      <isReuseDriver>false</isReuseDriver>
      <isRun>true</isRun>
      <testCaseId>Test Cases/Authentication/Login Test</testCaseId>
   </testCaseLink>
   <testCaseLink>
      <guid><!-- generate UUID v4 --></guid>
      <isReuseDriver>false</isReuseDriver>
      <isRun>true</isRun>
      <testCaseId>Test Cases/Authentication/Logout Test</testCaseId>
   </testCaseLink>
</TestSuiteEntity>
```

**Test Suite Features**:
- **Execution order**: Test cases run in the order they're linked
- **Data binding**: Can bind test data files to test case variables for data-driven testing
- **Rerun configuration**: Can configure automatic rerun on failure
- **Execution profiles**: Can specify which profile (dev, staging, prod) to use

**Data-Driven Test Suites**:

To create a data-driven test suite that runs test cases with different data sets, add `testDataLink` and `variableLink` sections inside `testCaseLink`:

```xml
<testCaseLink>
   <testCaseId>Test Cases/Login Test</testCaseId>
   <testDataLink>
      <combinationType>MANY</combinationType>
      <id>data-id</id>
      <iterationEntity>
         <iterationType>ALL</iterationType>
      </iterationEntity>
      <testDataId>Data Files/Login Data</testDataId>
   </testDataLink>
   <variableLink>
      <testDataLinkId>data-id</testDataLinkId>
      <type>DATA_COLUMN</type>
      <value>username</value>
      <variableId>variable-guid</variableId>
   </variableLink>
</testCaseLink>
```

### 6. Test Suite Collection Configuration

Test suite collections also use `.ts` XML files (same extension as regular test suites) in the `Test Suites/` directory. They execute multiple test suites together with configurable browsers, profiles, and parallelism. Their root element is `<TestSuiteCollectionEntity>` (not `<TestSuiteEntity>`).

**Basic test suite collection**:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<TestSuiteCollectionEntity>
   <description>Cross-browser regression suite</description>
   <name>Regression Collection</name>
   <tag></tag>
   <executionMode>SEQUENTIAL</executionMode>
   <maxConcurrentInstances>2</maxConcurrentInstances>
   <testSuiteRunConfiguration>
      <configuration>
         <groupName>Web Desktop</groupName>
         <profileName>default</profileName>
         <runConfigurationId>Chrome</runConfigurationId>
      </configuration>
      <runEnabled>true</runEnabled>
      <testSuiteEntity>Test Suites/Login Suite</testSuiteEntity>
   </testSuiteRunConfiguration>
   <testSuiteRunConfiguration>
      <configuration>
         <groupName>Web Desktop</groupName>
         <profileName>default</profileName>
         <runConfigurationId>Firefox</runConfigurationId>
      </configuration>
      <runEnabled>true</runEnabled>
      <testSuiteEntity>Test Suites/Login Suite</testSuiteEntity>
   </testSuiteRunConfiguration>
</TestSuiteCollectionEntity>
```

**Key fields**:
- **`executionMode`**: `SEQUENTIAL` (one at a time) or `PARALLEL` (concurrent execution)
- **`maxConcurrentInstances`**: Maximum parallel threads when using `PARALLEL` mode
- **`runConfigurationId`**: Browser or environment identifier — `Chrome`, `Firefox`, `Chrome (headless)`, `Edge Chromium`, `Safari`, etc.
- **`profileName`**: Execution profile to use (e.g., `default`, `staging`, `prod`)
- **`groupName`**: Logical grouping for organizing runs (e.g., `Web Desktop`, `Mobile`)
- **`runEnabled`**: Whether this particular suite-browser combination should run
- **`testSuiteEntity`**: Path to the test suite (without file extension)

**Common use cases**:
- Cross-browser testing: Run the same suite in Chrome, Firefox, and Edge
- Cross-environment testing: Run suites against dev, staging, and prod using different profiles
- Parallel execution: Speed up regression by running suites concurrently

### 7. Execution Profiles and Global Variables

Execution profiles are `.glbl` XML files in the `Profiles/` directory that define environment-specific global variables.

**Profile with global variables**:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<GlobalVariableEntities>
   <description>Staging environment configuration</description>
   <name>staging</name>
   <tag></tag>
   <defaultProfile>false</defaultProfile>
   <GlobalVariableEntity>
      <description>Application base URL</description>
      <initValue>'https://staging.example.com'</initValue>
      <name>baseUrl</name>
   </GlobalVariableEntity>
   <GlobalVariableEntity>
      <description>Test username</description>
      <initValue>'testuser'</initValue>
      <name>username</name>
   </GlobalVariableEntity>
   <GlobalVariableEntity>
      <description>Test password</description>
      <initValue>'testpass123'</initValue>
      <name>password</name>
   </GlobalVariableEntity>
   <GlobalVariableEntity>
      <description>Default timeout in seconds</description>
      <initValue>10</initValue>
      <name>timeout</name>
   </GlobalVariableEntity>
</GlobalVariableEntities>
```

**Profile Strategy**:
- `default.glbl` - Default values, often development environment
- `dev.glbl` - Development environment
- `staging.glbl` - Staging/QA environment
- `prod.glbl` - Production environment (use with caution)

**Accessing Global Variables**:

```groovy
import internal.GlobalVariable

String url = GlobalVariable.baseUrl
int timeout = GlobalVariable.timeout
```

**Variable Types**:
- Strings: Wrap in single quotes `'value'`
- Numbers: No quotes `10`
- Booleans: `true` or `false`
- Global Variable references: `GlobalVariable.otherVariable`

### 8. Test Data Management

Katalon supports multiple data file formats:
- **Internal (.dat)**: Katalon's native binary format, created in GUI
- **Excel (.xlsx)**: Spreadsheet data, supports multiple sheets
- **CSV (.csv)**: Comma-separated values
- **JSON (.json)**: Structured JSON data
- **Database**: Direct SQL query results

**Creating Test Data Files**:

While `.dat` files are created in Katalon Studio GUI, Excel and CSV files can be created programmatically and placed in the `Data Files/` directory. Katalon will auto-detect them.

**Example CSV structure** (`Data Files/users.csv`):
```csv
username,password,expectedResult
validuser,validpass,success
invaliduser,wrongpass,failure
emptyuser,,error
```

Reference the data file in test suites to enable data-driven testing.

### 9. Project Structure and Organization

Reference `references/project-structure.md` for comprehensive documentation on:
- Complete directory structure and purpose of each folder
- File naming conventions for test cases, objects, and keywords
- Project configuration file (`.prj`) format
- Settings files organization (`settings/internal/` vs `settings/external/`)
- Build artifacts and files to gitignore

**Key Structure Points**:
- **Test Cases/**: Test case definitions (`.tc` XML files)
- **Object Repository/**: Web element definitions (`.rs` XML files)
- **Keywords/**: Custom keyword classes (`.groovy` files)
- **Test Suites/**: Test suites and test suite collections (`.ts` XML, `.groovy` scripts)
- **Profiles/**: Execution profiles (`.glbl` XML files)
- **Data Files/**: Test data files (`.dat`, `.xlsx`, `.csv`, `.json`)
- **Test Listeners/**: Test execution hooks (`.groovy` files)
- **Include/scripts/groovy/**: Additional Groovy scripts
- **Reports/**: Test execution reports (auto-generated)

Load `references/project-structure.md` when users ask about project organization or when troubleshooting file placement issues.

### 10. Troubleshooting and Optimization

#### Common Issues and Solutions

**Element Not Found Errors**:
1. Check if element exists on page using browser dev tools
2. Verify the selector strategy (XPATH, CSS, ID) is correct
3. Add explicit waits: `WebUI.waitForElementPresent(element, timeout)`
4. Try alternative selectors or use Smart XPath plugin
5. Check for dynamic IDs or classes that change on page load

**Slow Test Execution**:
1. Reduce unnecessary `WebUI.delay()` calls
2. Use explicit waits instead of fixed delays
3. Implement custom keywords for repeated actions
4. Use `WebUI.waitForElementClickable()` before clicking
5. Close browser between test suites: `quitDriversAfterTestSuiteTerminated=true`

**Flaky Tests**:
1. Add retry logic for unreliable elements (see `references/groovy-patterns.md`)
2. Handle dynamic content with proper waits
3. Close popup windows or notifications that may interfere
4. Use `FailureHandling.OPTIONAL` for non-critical verifications
5. Implement custom wait conditions for complex scenarios

**Test Data Issues**:
1. Verify data file path matches exactly (case-sensitive)
2. Check variable bindings in test suite match test case variable names
3. Ensure data file format is compatible (CSV headers, Excel sheet names)
4. Verify global variables are defined in the selected profile

#### Performance Optimization

Reference `references/groovy-patterns.md` for patterns including:
- **Wait and retry pattern**: Reliably handle slow-loading elements
- **Conditional interaction pattern**: Handle optional popups or notifications
- **Page Object Model**: Organize code for maintainability
- **Fluent interface pattern**: Chain actions for readable tests

### 11. Integration and CI/CD

#### Katalon TestOps Integration

Configure TestOps in `settings/internal/com.kms.katalon.integration.analytics.properties`:

```properties
analytics.integration.enable=true
analytics.team="{team-id}"
analytics.project="{project-id}"
analytics.authentication.token="{api-token}"
```

#### Command-Line Execution

Katalon tests can be executed via command line for CI/CD:

```bash
katalon -noSplash -runMode=console \
  -projectPath="/path/to/project.prj" \
  -retry=0 \
  -testSuitePath="Test Suites/Regression Suite" \
  -executionProfile="staging" \
  -browserType="Chrome (headless)" \
  --config \
  -webui.autoUpdateDrivers=true
```

**Key parameters**:
- `-projectPath`: Path to `.prj` file
- `-testSuitePath`: Test suite to execute
- `-executionProfile`: Profile to use (dev, staging, prod)
- `-browserType`: Browser to use (Chrome, Firefox, Chrome (headless))
- `-retry`: Number of retries on failure

#### CI/CD Pipeline Integration

**Jenkins example** (Jenkinsfile):
```groovy
stage('Run Katalon Tests') {
    steps {
        sh '''
            katalon -noSplash -runMode=console \
              -projectPath="${WORKSPACE}/project.prj" \
              -testSuitePath="Test Suites/Smoke Tests" \
              -executionProfile="staging" \
              -browserType="Chrome (headless)" \
              -reportFolder="Reports"
        '''
    }
}
```

**GitHub Actions example**:
```yaml
- name: Run Katalon Tests
  run: |
    katalon -noSplash -runMode=console \
      -projectPath="${GITHUB_WORKSPACE}/project.prj" \
      -testSuitePath="Test Suites/CI Suite" \
      -executionProfile="ci" \
      -browserType="Chrome (headless)"
```

## Workflow Examples

### Example 1: Creating a Complete Login Test

User request: "Create a login test for my web application"

**Steps**:
1. Create project if needed (see Section 1 for directory structure and `.prj` template)
2. Create web element `.rs` files in `Object Repository/Pages/Login/` for each element (inputUsername, inputPassword, btnLogin) using the XML template from Section 3
3. Create a test case `.tc` file in `Test Cases/Authentication/` with `username` and `password` variables using the XML template from Section 2
4. Create a custom keyword class in `Keywords/authentication/LoginKeywords.groovy` with login/logout methods
5. Write test script using CustomKeywords syntax:
   ```groovy
   import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
   import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
   import internal.GlobalVariable

   // Call custom keyword using CustomKeywords syntax
   CustomKeywords.'authentication.LoginKeywords.login'(
       GlobalVariable.username,
       GlobalVariable.password
   )

   // Verify login success
   WebUI.verifyElementPresent(findTestObject('Page_Dashboard/header_Welcome'), 10)

   // Cleanup
   CustomKeywords.'authentication.LoginKeywords.logout'()
   WebUI.closeBrowser()
   ```
6. Set up global variables in default profile for test credentials

### Example 2: Refactoring Repetitive Test Code

User request: "My tests have a lot of duplicate login code, how can I refactor this?"

**Steps**:
1. Create a custom keyword class in `Keywords/authentication/LoginKeywords.groovy`
2. Implement reusable methods with `@Keyword` annotation (reference `references/groovy-patterns.md`)
3. Update test cases to call custom keyword using CustomKeywords syntax:
   ```groovy
   // Before: Repetitive code in each test
   WebUI.setText(findTestObject('Page_Login/input_Username'), 'user')
   WebUI.setText(findTestObject('Page_Login/input_Password'), 'pass')
   WebUI.click(findTestObject('Page_Login/btn_Login'))
   WebUI.waitForPageLoad(10)

   // After: Clean reusable keyword
   CustomKeywords.'authentication.LoginKeywords.login'('user', 'pass')
   ```
4. Consider creating a Page Object Model for the login page to further encapsulate element locators

### Example 3: Setting Up Data-Driven Tests

User request: "I need to test login with multiple users"

**Steps**:
1. Create a CSV or Excel file in `Data Files/` with columns: username, password, expectedResult
2. Create test case with variables matching data column names
3. Create test suite and link test case with data file
4. Configure variable bindings in test suite to map data columns to test case variables
5. Set iteration type to ALL to run test with all data rows

## Resources

This skill includes:

### references/
- `katalon-api.md` - Complete reference for Katalon's built-in keywords (WebUI, Mobile, API)
- `project-structure.md` - Detailed explanation of Katalon project directory structure
- `groovy-patterns.md` - Common Groovy patterns and best practices for custom keywords

### assets/
- `.gitignore` - Standard gitignore for Katalon projects
- `settings/internal/` - Sample internal settings files
- `example_custom_keyword.groovy` - Template for custom keyword classes

## Best Practices

1. **Organize by functionality**: Group test cases, objects, and keywords by feature or page
2. **Use meaningful names**: Follow naming conventions for objects (btnSubmit, txtUsername)
3. **Centralize test data**: Use profiles and data files instead of hardcoding values
4. **Create reusable keywords**: Abstract common workflows into custom keywords using `@Keyword` annotation
5. **Use CustomKeywords syntax**: Call custom keywords with `CustomKeywords.'package.Class.method'()` syntax for better Manual mode visibility
6. **Keep keywords as instance methods**: Only use static when calling from other custom keywords or when state is not needed
7. **Use explicit waits**: Prefer `waitForElement*` over fixed delays
8. **Handle failures gracefully**: Use `FailureHandling.OPTIONAL` for non-critical steps
9. **Version control**: Commit `.prj`, test cases, objects, keywords; ignore `bin/`, `Libs/`, `.cache/`
10. **Environment separation**: Use profiles for different environments (dev, staging, prod)
11. **Page Object Model**: Organize element locators and page actions into classes
12. **CI/CD integration**: Set up command-line execution for automated test runs
