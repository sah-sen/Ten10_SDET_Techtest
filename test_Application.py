import stepdefs as step


def test_startTests():
    step.loginToSite()


#    The application should provide options to choose the duration for interest calculation: Daily, Monthly, and Yearly.
def test_OptionsToChooseDuration():
    step.selectDuration("monthly")
    step.selectDuration("daily")
    step.selectDuration("yearly")
    step.refreshBrowser()


#    Users should be able to input the principal amount.
def test_userCanInputPrincipalAmount():
    principal: int = 6000
    step.setPrincipalAmount(principal)
    step.refreshBrowser()


# Users should be able to select the interest rate from a predefined list of rates up to 15%.
def test_userCanSelectInterestRate():
    for interestRate in range(1, 15):
        step.selectInterestRate(interestRate)
        step.refreshBrowser()


#   All input fields (principal amount, interest rate, duration and consent) are mandatory.
#    Clear error messages should be displayed to guide users in case of missing or incorrect inputs.
#    The application should inform the user if any field is left empty or not selected.

def test_errorMessageAppears():

    step.clickCalculate()
    step.verifyErrorMessage()
    step.refreshBrowser()

    step.setPrincipalAmount(0)
    step.clickCalculate()
    step.verifyErrorMessage()
    step.refreshBrowser()

    step.selectInterestRate()
    step.clickCalculate()
    step.verifyErrorMessage()
    step.refreshBrowser()

    step.clickConsent()
    step.verifyErrorMessage()
    step.refreshBrowser()


#   The application should calculate the correct interest based on the selected duration, principal amount, and interest rate.
 #  The application should display the calculated interest and the total amount including interest.
 #  For simplicity, the calculated interest and total amount should be rounded to two decimal places.
def test_correctInterestCalculated():

    principal: int = 6000
    interestRate: int = 8
    duration: str = "monthly"
    term_inYears = 1

    step.setPrincipalAmount(principal)
    step.selectInterestRate(interestRate)
    step.selectDuration(duration)
    step.clickConsent()
    step.clickCalculate()
    step.verifyInterestIsAsExpected(principal, interestRate, duration, term_inYears)
    step.refreshBrowser()


def test_endTests():
    step.closeSite()