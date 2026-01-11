Feature: Add and Remove items from cart
  As a customer
  I want to add and remove products in the cart
  So that I can manage what I will purchase

  Background:
    Given I am logged in to Swag Labs
    And I am on the Products page

  # Happy path 1: 
  Scenario: Add one item to cart from Products page
    When I add "Sauce Labs Backpack" to the cart
    Then the cart badge should be "1"
    And the "Sauce Labs Backpack" button should change to "Remove"
    When I open the cart
    Then I should see "Sauce Labs Backpack" in the cart

  # Happy path 2: 
  Scenario: Add two items then remove one from Products page
    When I add "Sauce Labs Backpack" to the cart
    And I add "Sauce Labs Bike Light" to the cart
    Then the cart badge should be "2"
    When I remove "Sauce Labs Bike Light" from the cart
    Then the cart badge should be "1"
    When I open the cart
    Then I should see "Sauce Labs Backpack" in the cart
    And I should not see "Sauce Labs Bike Light" in the cart

  # Negative path: 
  Scenario: Prevent adding the same item twice
    When I add "Sauce Labs Backpack" to the cart
    Then the cart badge should be "1"
    And the "Sauce Labs Backpack" button should be "Remove"
    When I open the cart
    Then I should see exactly 1 item in the cart
    And I should see "Sauce Labs Backpack" in the cart

  # Edge/Alternative flow:
  Scenario: Remove item from Cart page and continue shopping
    Given I add "Sauce Labs Backpack" to the cart
    And the cart badge should be "1"
    When I open the cart
    And I remove "Sauce Labs Backpack" from the cart on the cart page
    Then the cart badge should not be visible
    When I continue shopping
    Then I should be on the Products page
    And the "Sauce Labs Backpack" button should be "Add to cart"
