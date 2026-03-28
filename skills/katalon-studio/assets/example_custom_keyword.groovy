package example

import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.annotation.Keyword
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable

/**
 * Example custom keyword class for Katalon Studio.
 * This demonstrates common patterns for creating reusable test keywords.
 */
class ExampleKeywords {

    /**
     * Navigate to a page using base URL and relative path
     * @param relativePath - Path relative to base URL
     */
    @Keyword
    def navigateToPage(String relativePath) {
        String fullUrl = GlobalVariable.baseUrl + relativePath
        WebUI.navigateToUrl(fullUrl)
        WebUI.waitForPageLoad(GlobalVariable.timeout)
    }

    /**
     * Fill a form field by test object
     * @param fieldObject - Test object for the field
     * @param value - Value to enter
     */
    @Keyword
    def fillField(TestObject fieldObject, String value) {
        WebUI.waitForElementPresent(fieldObject, GlobalVariable.timeout)
        WebUI.setText(fieldObject, value)
    }

    /**
     * Click an element with wait
     * @param element - Test object to click
     */
    @Keyword
    def clickElement(TestObject element) {
        WebUI.waitForElementClickable(element, GlobalVariable.timeout)
        WebUI.click(element)
    }

    /**
     * Verify text is present on page
     * @param expectedText - Text to verify
     * @return true if text is present, false otherwise
     */
    @Keyword
    def verifyTextPresent(String expectedText) {
        return WebUI.verifyTextPresent(expectedText, false, FailureHandling.OPTIONAL)
    }
}
