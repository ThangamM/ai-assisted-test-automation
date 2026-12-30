Feature: Login

  Scenario Outline: Successful login
    When "<username>" is entered in the "Username" field on the "Login" page
    And "secret_sauce" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    Then the "Title" on the "Products" page contains "Products"

    Examples:
      | username                |
      | standard_user           |
      | problem_user            |
      | performance_glitch_user |
      | error_user              |
      | visual_user             |

  Scenario Outline: Failed login
    When "<username>" is entered in the "Username" field on the "Login" page
    And "<password>" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    Then the "Error message" on the "Login" page contains "<error>"

    Examples:
      | username        | password       | error                    |
      | standard_user   | wrong_password | do not match             |
      | locked_out_user | secret_sauce   | user has been locked out |
      |                 | secret_sauce   | Username is required     |
      | standard_user   |                | Password is required     |
