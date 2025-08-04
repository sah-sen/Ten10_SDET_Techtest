from selenium import webdriver
import locators as loc 
import messagesAndValues as msg
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


driver = webdriver.Chrome()


def loginToSite():
    driver.get(msg.url)
    driver.maximize_window()
    waitUntilXpath(loc.login1_xpath)
    driver.find_element(By.XPATH,loc.login1_xpath).click()
    waitUntilXpath(loc.login2_xpath)
    emailElem = driver.find_element(By.XPATH, loc.email_xpath)
    emailElem.send_keys(msg.username)
    passwordElem = driver.find_element(By.XPATH, loc.password_xpath)
    passwordElem.send_keys(msg.password)
    driver.find_element(By.XPATH,loc.login2_xpath).click()
    waitUntilXpath(loc.appH1_xpath) 
    assert driver.title == msg.pageTitle, "Page title is not as expected"
 

def selectInterestRate(number):
    actions = ActionChains(driver)
    driver.find_element(By.XPATH, loc.dropdown_xpath).click()
    waitUntilXpath(loc.interestRateInput_xpath(number))
    choice = driver.find_element(By.XPATH,loc.interestRateInput_xpath(number))
    driver.execute_script('arguments[0].scrollIntoView({block: "center", inline: "center"})', choice)
    actions.move_to_element(choice).click().perform()
    assert choice.is_selected()
    driver.find_element(By.XPATH, loc.interestRateInputAncestor_xpath(number)).click()


def setPrincipalAmount(amount):
    offset = amount - 7500
    offset = offset/30
    offset = round(offset, 0)

    slider = driver.find_element(By.XPATH,loc.principalValueSlider_xpath)
    move = ActionChains(driver)
    move.click_and_hold(slider).move_by_offset(offset, 0).release().perform()
    selectedValue = driver.find_element(By.XPATH, loc.selectedPrincipal_xpath).text
    assert selectedValue == str(amount)


def selectDuration(duration: str):
    actions = ActionChains(driver)
    if (duration == "daily"):
        daily = driver.find_element(By.XPATH,loc.daily_xpath)
        actions.move_to_element(daily).click().perform()
        active = driver.find_element(By.XPATH,loc.dailyActive_xpath)
        assert active.is_displayed()

    elif (duration == "monthly"):
        monthly =  driver.find_element(By.XPATH,loc.monthly_xpath)
        actions.move_to_element(monthly).click().perform()
        active = driver.find_element(By.XPATH,loc.monthlyActive_xpath)
        assert active.is_displayed()

    else:
        yearly = driver.find_element(By.XPATH,loc.yearly_xpath)
        actions.move_to_element(yearly).click().perform()
        active = driver.find_element(By.XPATH,loc.yearlyActive_xpath)
        assert active.is_displayed()


def verifyErrorMessage():
    error = driver.switch_to.alert
    errortxt = error.text
    print("Alert text:", errortxt)
    assert errortxt == msg.errorPopup 
    error.dismiss()


def clickCalculate():

    actions = ActionChains(driver)
    calc = driver.find_element(By.XPATH,loc.calcInterest_xpath)
    actions.move_to_element(calc).click().perform()



def calculateSimpleInterest(principal, interestRate, duration, term_inYears) -> float:
    rawVal = 0.0
    if (duration == "daily"):
        rawVal= (principal*interestRate*term_inYears)/(365*100)

    elif (duration == "monthly"):
        rawVal= (principal*interestRate*term_inYears)/(100*12)
        
    else:
        rawVal= (principal*interestRate*term_inYears)/100

    return round(rawVal, 2)
           


def verifyInterestIsAsExpected(principal :int, interestRate, duration, term_inYears):
    interestAmount_raw = driver.find_element(By.XPATH,loc.interestAmount_xpath).text
    totalAmount_raw = driver.find_element(By.XPATH ,loc.totalAmount_xpath).text

    driver.execute_script('arguments[0].scrollIntoView({block: "center", inline: "center"})', totalAmount_raw)

    interstAmount = getFloat(interestAmount_raw)
    totalAmount = getFloat(totalAmount_raw)

    expectedInterest: float = calculateSimpleInterest(principal, interestRate, duration, term_inYears)
    expectedTotalAmount: float = expectedInterest + float(principal)

    assert interstAmount == expectedInterest, "actual interest displayed did not match the expected interest"
    assert totalAmount == expectedTotalAmount, "actual total amount displayed did not match the expected interest"
    splitInterest = str(interstAmount).split('.')
    splitTotal = str(totalAmount).split('.')
    assert len(splitInterest[1]) < 3, "Interest has not been rounded down"
    assert len(splitTotal[1]) < 3, "Total has not been rounded down"
    


def getFloat(stringVal) -> float:
    for i in stringVal.split():
        try:
            return float(i)
        except ValueError:
            continue


def clickConsent():
    actions = ActionChains(driver)
    consentBtn = driver.find_element(By.XPATH,loc.consent_xpath)
    actions.move_to_element(consentBtn).click().perform()
    assert consentBtn.is_selected()

def closeSite():
    driver.quit

def waitUntilXpath(elementStr: str):
    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located((By.XPATH, elementStr)))


def refreshBrowser():
    driver.refresh()


