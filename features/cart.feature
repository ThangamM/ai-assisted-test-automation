Feature: Cart

  Scenario: Add a product to the cart
    When "standard_user" is entered in the "Username" field on the "Login" page
    And "secret_sauce" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    Then the "Add backpack" on the "Products" page contains "Add to cart"
    When the "Add backpack" button from the "Products" page is clicked 
    Then the "Remove backpack" on the "Products" page contains "Remove"
    And the "Cart number" on the "Products" page contains "1"

  Scenario:  Remove a product from the cart
     When "standard_user" is entered in the "Username" field on the "Login" page
     And "secret_sauce" is entered in the "Password" field on the "Login" page
     And the "Login" button from the "Login" page is clicked
     When the "Add backpack" button from the "Products" page is clicked 
     And the "Cart number" on the "Products" page contains "1"
     When the "Remove backpack" button from the "Products" page is clicked 
     Then the "Add backpack" on the "Products" page contains "Add to cart"
     And the "Cart number" on the "Products" page is not displayed

