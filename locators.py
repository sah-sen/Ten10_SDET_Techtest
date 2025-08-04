login1_xpath : str = "//button[@class = 'btn btn-secondary btn-lg px-4 gap-3 bg-purple']"


email_xpath :str = "//input[@name='UserName']"
password_xpath :str = "//input[@name='Password']"
login2_xpath : str = "//button[@id='login-submit']"

appH1_xpath : str = "//h1[contains(text(),'Interest Calculator')]"
dropdown_xpath : str = "//button[@id='dropdownMenuButton']"
calcInterest_xpath : str = "//button[@onclick='calculateInterest()']"
consent_xpath :str = "//label[contains(text(),'mandatory consent')]//ancestor::div[1]//input"

daily_xpath :str = "//a[@data-value='Daily']"
dailyActive_xpath :str = "//a[@data-value='Daily' and contains(@class,'active')]"


monthly_xpath :str = "//a[@data-value='Monthly']"
monthlyActive_xpath : str = "//a[@data-value='Monthly' and contains(@class,'active')]"
yearly_xpath :str = "//a[@data-value='Yearly']"
yearlyActive_xpath : str = "//a[@data-value='Yearly' and contains(@class,'active')]"


def interestRateInput_xpath(num) -> str:
    return "//input[@value='"+str(num)+"%']"

def interestRateInputAncestor_xpath(num) -> str:
    return "//input[@value='"+str(num)+"%']//ancestor::div[1]"


principalValueSlider_xpath = "//input[@id='customRange1']"

selectedPrincipal_xpath = "//span[@id ='selectedValue']"

interestAmount_xpath = "//h3[@id='interestAmount']"

totalAmount_xpath  = "//h2[@id='totalAmount']"
