Feature: Checkout

  Scenario Outline: Buy two products
    Given "standard_user" is entered in the "Username" field on the "Login" page
    And "secret_sauce" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    When the product "<product_1>" is added to the cart
    And the product "<product_2>" is added to the cart
    And the "Cart icon" button from the "Products" page is clicked
    And the "Checkout" button from the "Cart" page is clicked
    And "<first>" is entered in the "First name" field on the "Checkout" page
    And "<last>" is entered in the "Last name" field on the "Checkout" page
    And "<postal>" is entered in the "Postal code" field on the "Checkout" page
    And the "Continue" button from the "Checkout" page is clicked
    Then the "First product" on the "Checkout" page contains "<product_1>"
    And the "Second product" on the "Checkout" page contains "<product_2>"
    And the "Item total" on the "Checkout" page is the sum of the "Product prices"
    When the "Finish" button from the "Checkout" page is clicked
    Then the "Confirmation" on the "Checkout" page contains "Thank you for your order"
    And the "Generate PDF" button on the "Checkout" page downloads a PDF
    And the PDF contains "<first> <last>"
    And the PDF contains "<postal>"
    And the PDF contains "<product_1>"
    And the PDF contains "<product_2>"

    Examples:
      | first | last    | postal   | product_1               | product_2                |
      | Anna  | Muster  | 8001     | Sauce Labs Backpack     | Sauce Labs Bike Light    |
      | John  | O'Brien | SW1A 1AA | Sauce Labs Onesie       | Sauce Labs Bike Light    |
      | Eva   | Müller  | 90210    | Sauce Labs Bolt T-Shirt | Sauce Labs Backpack      |

  # The shop shows $57.980000000000004 instead of $57.98, see README
  @xfail
  Scenario: Item total is rounded (known bug)
    Given "standard_user" is entered in the "Username" field on the "Login" page
    And "secret_sauce" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    When the product "Sauce Labs Onesie" is added to the cart
    And the product "Sauce Labs Fleece Jacket" is added to the cart
    And the "Cart icon" button from the "Products" page is clicked
    And the "Checkout" button from the "Cart" page is clicked
    And "Anna" is entered in the "First name" field on the "Checkout" page
    And "Muster" is entered in the "Last name" field on the "Checkout" page
    And "8001" is entered in the "Postal code" field on the "Checkout" page
    And the "Continue" button from the "Checkout" page is clicked
    Then the "Item total" on the "Checkout" page is the sum of the "Product prices"

  Scenario Outline: Checkout with missing details
    # Preparation: go to the checkout form
    Given "standard_user" is entered in the "Username" field on the "Login" page
    And "secret_sauce" is entered in the "Password" field on the "Login" page
    And the "Login" button from the "Login" page is clicked
    And the "Add backpack" button from the "Products" page is clicked
    And the "Cart icon" button from the "Products" page is clicked
    And the "Checkout" button from the "Cart" page is clicked

    # The real test: one or more fields are empty
    When "<first>" is entered in the "First name" field on the "Checkout" page
    And "<last>" is entered in the "Last name" field on the "Checkout" page
    And "<postal>" is entered in the "Postal code" field on the "Checkout" page
    And the "Continue" button from the "Checkout" page is clicked
    Then the "Error message" on the "Checkout" page contains "<error>"

    Examples:
      | first | last   | postal | error                   |
      |       | Muster | 8001   | First Name is required  |
      | Anna  |        | 8001   | Last Name is required   |
      | Anna  | Muster |        | Postal Code is required |
      |       |        |        | First Name is required  |
