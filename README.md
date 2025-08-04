<h3>Conclusions</h3>

- Some clarity is needed on the term of the interest - How many years is it? The user needs to assume it is only one.
- The user can have their interest calculated without clicking the mandatory consent button.
- Monthly calculations are incorrect
- Error messages are vague and don't guide the user to the missing fields, it only tells them that the form is not completed.

Addressing User-friendlines:
- Changing the interest rates using a checkbox inside the dropdown is confusing as it implies multiple choices can be chosen as well as taking up more space than is required, a simple dropdown would suffice for this.  
- it's not always clear when the calculation has been made, as this is displayed at the bottom of the screen where the user may not immediately realise it is loaded.
- Using a slider for the principal value limits the user's choices and doesn't allow them to include more specific numbers.




<h3>How to run with reporting</h3>


1. Open Terminal
2. Navigate to your folder containing the test files using cd
3. run the following command in the terminal


                pytest --html=report.html --self-contained-html   

This will look through files labelled test_ and run any functions with name begining with test_
To view detailed results open the file labelled "report.html" in any browser.
This file will be replaced whenever the command is run.

Happy testing!



<h3>Requirements</h3>


    The application should provide options to choose the duration for interest calculation: Daily, Monthly, and Yearly.
    
    Users should be able to input the principal amount.

    Users should be able to select the interest rate from a predefined list of rates up to 15%.

    The application should calculate the correct interest based on the selected duration, principal amount, and interest rate.

    The application should display the calculated interest and the total amount including interest.


    All input fields (principal amount, interest rate, duration and consent) are mandatory.

    The application should inform the user if any field is left empty or not selected.

    For simplicity, the calculated interest and total amount should be rounded to two decimal places.

    The application should be responsive and user-friendly.

    Clear error messages should be displayed to guide users in case of missing or incorrect inputs.


