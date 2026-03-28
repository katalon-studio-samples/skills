# Groovy Patterns for Katalon Studio

This document provides common Groovy patterns and best practices for Katalon Studio custom keywords and test scripts.

## Custom Keyword Structure

### Basic Custom Keyword Class

```groovy
package com.example.keywords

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
    def loginWithGlobalVariables() {
        login(GlobalVariable.username, GlobalVariable.password)
    }

    @Keyword
    def verifyLoginSuccess() {
        WebUI.verifyElementPresent(findTestObject('Page_Dashboard/header_Welcome'),
            GlobalVariable.timeout)
    }
}
```

### Static Keywords

When keywords don't need instance state, make them static:

```groovy
package utils

import com.kms.katalon.core.annotation.Keyword
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI

class NavigationUtils {

    @Keyword
    static def navigateToPage(String pageName) {
        String url = "${GlobalVariable.baseUrl}/${pageName}"
        WebUI.navigateToUrl(url)
    }

    @Keyword
    static def refreshUntilElementVisible(TestObject element, int maxAttempts = 5) {
        int attempts = 0
        while (attempts < maxAttempts) {
            if (WebUI.verifyElementVisible(element, FailureHandling.OPTIONAL)) {
                return true
            }
            WebUI.refresh()
            attempts++
        }
        return false
    }
}
```

## Common Patterns

### Wait and Retry Pattern

```groovy
@Keyword
def waitAndRetry(TestObject element, int maxAttempts = 3, int delaySeconds = 2) {
    for (int i = 0; i < maxAttempts; i++) {
        try {
            WebUI.waitForElementPresent(element, delaySeconds)
            return true
        } catch (Exception e) {
            if (i == maxAttempts - 1) {
                throw e
            }
            WebUI.delay(delaySeconds)
        }
    }
    return false
}
```

### Conditional Element Interaction

```groovy
@Keyword
def clickIfPresent(TestObject element, int timeout = 5) {
    if (WebUI.verifyElementPresent(element, timeout, FailureHandling.OPTIONAL)) {
        WebUI.click(element)
        return true
    }
    return false
}

@Keyword
def closePopupIfExists(TestObject closeButton) {
    if (WebUI.verifyElementVisible(closeButton, FailureHandling.OPTIONAL)) {
        WebUI.click(closeButton)
        WebUI.delay(1)
    }
}
```

### Dynamic Object Creation

```groovy
@Keyword
def clickDynamicElement(String xpath) {
    TestObject dynamicObject = new TestObject()
    dynamicObject.addProperty('xpath', ConditionType.EQUALS, xpath)
    WebUI.click(dynamicObject)
}

@Keyword
def findElementByText(String tagName, String text) {
    String xpath = "//${tagName}[contains(text(), '${text}')]"
    TestObject element = new TestObject()
    element.addProperty('xpath', ConditionType.EQUALS, xpath)
    return element
}
```

### Data-Driven Helpers

```groovy
@Keyword
def executeWithTestData(String testDataName, Closure action) {
    TestData data = findTestData(testDataName)
    int rowCount = data.getRowNumbers()

    for (int i = 1; i <= rowCount; i++) {
        def row = [:]
        data.getColumnNames().each { col ->
            row[col] = data.getValue(col, i)
        }
        action(row)
    }
}

// Usage:
// executeWithTestData('UserData') { row ->
//     login(row.username, row.password)
//     verifyDashboard()
//     logout()
// }
```

### Page Object Pattern

```groovy
package pages

import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI

class LoginPage {

    private static final String INPUT_USERNAME = 'Page_Login/input_Username'
    private static final String INPUT_PASSWORD = 'Page_Login/input_Password'
    private static final String BTN_LOGIN = 'Page_Login/btn_Login'
    private static final String LNK_FORGOT_PASSWORD = 'Page_Login/lnk_ForgotPassword'

    def open() {
        WebUI.navigateToUrl(GlobalVariable.loginUrl)
        return this
    }

    def enterUsername(String username) {
        WebUI.setText(findTestObject(INPUT_USERNAME), username)
        return this
    }

    def enterPassword(String password) {
        WebUI.setEncryptedText(findTestObject(INPUT_PASSWORD), password)
        return this
    }

    def clickLogin() {
        WebUI.click(findTestObject(BTN_LOGIN))
    }

    def login(String username, String password) {
        enterUsername(username)
        enterPassword(password)
        clickLogin()
    }
}
```

### Fluent Interface Pattern

```groovy
class FormBuilder {

    @Keyword
    def fillField(String fieldName, String value) {
        TestObject field = findTestObject("Form/input_${fieldName}")
        WebUI.setText(field, value)
        return this  // Return this for chaining
    }

    @Keyword
    def selectOption(String fieldName, String optionValue) {
        TestObject dropdown = findTestObject("Form/select_${fieldName}")
        WebUI.selectOptionByValue(dropdown, optionValue, false)
        return this
    }

    @Keyword
    def submit() {
        WebUI.click(findTestObject('Form/btn_Submit'))
    }
}

// Usage:
// new FormBuilder()
//     .fillField('firstName', 'John')
//     .fillField('lastName', 'Doe')
//     .selectOption('country', 'USA')
//     .submit()
```

### Error Handling and Logging

```groovy
import com.kms.katalon.core.util.KeywordUtil

@Keyword
def performActionWithErrorHandling(Closure action) {
    try {
        action()
        KeywordUtil.markPassed("Action completed successfully")
    } catch (Exception e) {
        KeywordUtil.logInfo("Error occurred: ${e.message}")
        WebUI.takeScreenshot()
        KeywordUtil.markFailed("Action failed: ${e.message}")
        throw e
    }
}

@Keyword
def safeClick(TestObject element, String elementName = "Element") {
    try {
        WebUI.waitForElementClickable(element, 10)
        WebUI.click(element)
        KeywordUtil.logInfo("Clicked on ${elementName}")
    } catch (Exception e) {
        KeywordUtil.markWarning("Could not click ${elementName}: ${e.message}")
        WebUI.takeScreenshot()
    }
}
```

### Configuration and Setup Patterns

```groovy
@Keyword
def setupBrowser() {
    System.setProperty('webdriver.chrome.driver', GlobalVariable.chromeDriverPath)
    DesiredCapabilities capabilities = new DesiredCapabilities()
    capabilities.setCapability('chromeOptions', [
        'args': ['--disable-notifications', '--start-maximized']
    ])
    return capabilities
}

@Keyword
def clearBrowserData() {
    WebUI.deleteAllCookies()
    WebUI.clearBrowserCache()
}
```

### Assertion Helpers

```groovy
@Keyword
def assertElementText(TestObject element, String expectedText) {
    String actualText = WebUI.getText(element)
    if (actualText != expectedText) {
        KeywordUtil.markFailed("Expected: '${expectedText}', but got: '${actualText}'")
    }
    KeywordUtil.markPassed("Element text verified: ${actualText}")
}

@Keyword
def assertPageTitle(String expectedTitle) {
    String actualTitle = WebUI.getWindowTitle()
    assert actualTitle.contains(expectedTitle),
        "Expected title to contain '${expectedTitle}', but was '${actualTitle}'"
}
```

### Database Operations

```groovy
import java.sql.*

@Keyword
def executeQuery(String query) {
    Connection conn = null
    Statement stmt = null
    ResultSet rs = null
    def results = []

    try {
        conn = DriverManager.getConnection(
            GlobalVariable.dbUrl,
            GlobalVariable.dbUsername,
            GlobalVariable.dbPassword
        )
        stmt = conn.createStatement()
        rs = stmt.executeQuery(query)

        ResultSetMetaData metaData = rs.getMetaData()
        int columnCount = metaData.getColumnCount()

        while (rs.next()) {
            def row = [:]
            for (int i = 1; i <= columnCount; i++) {
                row[metaData.getColumnName(i)] = rs.getObject(i)
            }
            results.add(row)
        }
    } finally {
        rs?.close()
        stmt?.close()
        conn?.close()
    }

    return results
}
```

## Best Practices

### 1. Use Descriptive Names
```groovy
// Good
@Keyword
def loginWithCredentials(String username, String password) { }

// Avoid
@Keyword
def doLogin(String u, String p) { }
```

### 2. Handle Timeouts Gracefully
```groovy
@Keyword
def waitForElement(TestObject element, int timeout = GlobalVariable.defaultTimeout) {
    WebUI.waitForElementPresent(element, timeout)
}
```

### 3. Parameterize Magic Numbers
```groovy
// Good
private static final int MAX_RETRY_ATTEMPTS = 3
private static final int RETRY_DELAY_SECONDS = 2

// Avoid
WebUI.delay(5)  // What does 5 mean?
```

### 4. Use Optional Parameters
```groovy
@Keyword
def searchProduct(String productName, boolean exactMatch = false) {
    if (exactMatch) {
        // Exact search logic
    } else {
        // Partial search logic
    }
}
```

### 5. Return Useful Values
```groovy
@Keyword
def login(String username, String password) {
    // ... login logic ...
    return WebUI.verifyElementPresent(
        findTestObject('Dashboard/header_Welcome'),
        5,
        FailureHandling.OPTIONAL
    )
}
```
