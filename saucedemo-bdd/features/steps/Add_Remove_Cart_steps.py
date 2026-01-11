import re
from behave import given, when, then
from playwright.sync_api import expect

PRODUCT_IDS = {
    "Sauce Labs Backpack": "sauce-labs-backpack",
    "Sauce Labs Bike Light": "sauce-labs-bike-light",
    "Sauce Labs Bolt T-Shirt": "sauce-labs-bolt-t-shirt",
    "Sauce Labs Fleece Jacket": "sauce-labs-fleece-jacket",
    "Sauce Labs Onesie": "sauce-labs-onesie",
    "Test.allTheThings() T-Shirt (Red)": "test.allthethings-t-shirt-red",
}

def _product_id(name: str) -> str:
    if name in PRODUCT_IDS:
        return PRODUCT_IDS[name]
    s = name.lower()
    s = re.sub(r"[()\.]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s

def _product_card(page, product_name: str):
    return page.locator(".inventory_item").filter(
        has=page.locator(".inventory_item_name", has_text=product_name)
    )

@given("I am logged in to Swag Labs")
def step_login(context):
    page = context.page
    page.goto(context.base_url)

    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()

    expect(page).to_have_url(re.compile(r".*/inventory\.html$"))

@given("I am on the Products page")
@then("I should be on the Products page")
def step_on_products_page(context):
    page = context.page
    expect(page).to_have_url(re.compile(r".*/inventory\.html$"))
    expect(page.locator(".title")).to_have_text("Products")

@given('I add "{product_name}" to the cart')
@when('I add "{product_name}" to the cart')
def step_add_to_cart(context, product_name):
    pid = _product_id(product_name)
    context.page.locator(f'[data-test="add-to-cart-{pid}"]').click()

@when('I remove "{product_name}" from the cart')
def step_remove_from_products(context, product_name):
    pid = _product_id(product_name)
    context.page.locator(f'[data-test="remove-{pid}"]').click()

@when("I open the cart")
def step_open_cart(context):
    context.page.locator(".shopping_cart_link").click()
    expect(context.page).to_have_url(re.compile(r".*/cart\.html$"))

@given('the cart badge should be "{count}"')
@then('the cart badge should be "{count}"')
def step_cart_badge_should_be(context, count):
    badge = context.page.locator("span.shopping_cart_badge")
    expect(badge).to_have_text(count)

@then("the cart badge should not be visible")
def step_cart_badge_not_visible(context):
    badge = context.page.locator("span.shopping_cart_badge")
    expect(badge).to_have_count(0)

@then('the "{product_name}" button should change to "{expected_text}"')
@then('the "{product_name}" button should be "{expected_text}"')
def step_button_text(context, product_name, expected_text):
    card = _product_card(context.page, product_name)
    btn = card.locator("button")
    expect(btn).to_have_text(expected_text)

@then('I should see "{product_name}" in the cart')
def step_see_item_in_cart(context, product_name):
    page = context.page
    item = page.locator(".cart_item .inventory_item_name", has_text=product_name)
    expect(item).to_have_count(1)

@then('I should not see "{product_name}" in the cart')
def step_not_see_item_in_cart(context, product_name):
    page = context.page
    item = page.locator(".cart_item .inventory_item_name", has_text=product_name)
    expect(item).to_have_count(0)

@then("I should see exactly 1 item in the cart")
def step_exactly_one_item(context):
    items = context.page.locator(".cart_item")
    expect(items).to_have_count(1)

@when('I remove "{product_name}" from the cart on the cart page')
def step_remove_on_cart_page(context, product_name):
    pid = _product_id(product_name)
    context.page.locator(f'[data-test="remove-{pid}"]').click()

@when("I continue shopping")
def step_continue_shopping(context):
    context.page.locator('[data-test="continue-shopping"]').click()
    expect(context.page).to_have_url(re.compile(r".*/inventory\.html$"))
