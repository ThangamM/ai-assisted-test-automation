Feature: Login

  Scenario: Login with a correct password
  Given the "Login" page is open
  When "standard_user" is entered in the "Username" field on the "Login" page
  And "secret_sauce" is entered in the "Password" field on the "Login" page
  And the "Login" button from the "Login" page is clicked
  Then the "Title" on the "Products" page contains "Products"

  Scenario: Login with a wrong password
    Given the "Login" page is open
    When "standard_user" is entered in the "Username" field on the "Login" page
    And "wrong_password" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    Then the "Error message" on the "Login" page contains "do not match"

