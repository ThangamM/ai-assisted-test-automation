Feature: Products

  Scenario: Sort products by lowest price
    When "standard_user" is entered in the "Username" field on the "Login" page
    And "secret_sauce" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    And "Price (low to high)" is selected in the "Sort menu" on the "Products" page
    Then the "Prices" on the "Products" page are sorted from low to high

  Scenario: Sort products by highest price
    When "standard_user" is entered in the "Username" field on the "Login" page
    And "secret_sauce" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    And "Price (high to low)" is selected in the "Sort menu" on the "Products" page
    Then the "Prices" on the "Products" page are sorted from high to low
