
from playwright.sync_api import sync_playwright


# TEST 1: Successful Login
def test_successful_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.wait_for_url("**/inventory.html")

        assert page.url.endswith("/inventory.html")

        print("Login successful!")

        browser.close()


# TEST 2: Products Are Displayed

def test_products_are_displayed():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.wait_for_url("**/inventory.html")

        # Wait until the first product becomes visible
        products = page.locator(".inventory_item")

        products.first.wait_for(
            state="visible",
            timeout=10000
        )

        # Check all six products
        assert products.count() == 6

        product_names = page.locator(".inventory_item_name")

        assert product_names.count() == 6

        print("All 6 products are displayed successfully!")

        browser.close()





def test_add_to_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        # Login
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.wait_for_url("**/inventory.html")

        # Add product to cart
        page.locator(
            "#add-to-cart-sauce-labs-backpack"
        ).click()

        # Verify cart badge
        cart_badge = page.locator(".shopping_cart_badge")
        assert cart_badge.inner_text() == "1"

        # Open cart
        page.locator(".shopping_cart_link").click()

        # Wait for cart page
        page.wait_for_url("**/cart.html")

        # Wait for cart item
        page.locator(".cart_item").wait_for(
            state="visible",
            timeout=10000
        )

        assert page.locator(".cart_item").count() == 1

        print("Add to Cart test passed!")

        browser.close()




def test_remove_from_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Login
        page.goto("https://www.saucedemo.com/")
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.wait_for_url("**/inventory.html")

        # Add product to cart
        page.locator("#add-to-cart-sauce-labs-backpack").click()

        page.locator(".shopping_cart_badge").wait_for(
            state="visible"
        )

        # Open cart
        page.locator(".shopping_cart_link").click()
        page.wait_for_url("**/cart.html")

        # Wait for product to appear
        page.locator(".cart_item").wait_for(
            state="visible",
            timeout=10000
        )

        assert page.locator(".cart_item").count() == 1

        # Remove product
        page.locator("#remove-sauce-labs-backpack").click()

        # Wait until product is removed
        page.locator(".cart_item").wait_for(
            state="detached",
            timeout=10000
        )

        assert page.locator(".cart_item").count() == 0
        assert page.locator(".shopping_cart_badge").count() == 0

        print("Remove from Cart test passed!")

        browser.close()


def test_checkout():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Login
        page.goto("https://www.saucedemo.com/")
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.wait_for_url("**/inventory.html")

        # Add product to cart
        page.locator("#add-to-cart-sauce-labs-backpack").click()

        # Open cart
        page.locator(".shopping_cart_link").click()
        page.wait_for_url("**/cart.html")

        # Start checkout
        page.locator("#checkout").click()
        page.wait_for_url("**/checkout-step-one.html")

        # Enter customer information
        page.locator("#first-name").fill("Test")
        page.locator("#last-name").fill("User")
        page.locator("#postal-code").fill("400001")

        page.locator("#continue").click()
        page.wait_for_url("**/checkout-step-two.html")
        page.wait_for_timeout(1000)

        print("CHECKOUT URL:", page.url)
        print("CHECKOUT HEADING:", page.locator("h2").all_text_contents())
        print("VALIDATION ERROR:", page.locator("[data-test='error']").all_text_contents())

        # Verify order overview
        print("CURRENT URL:", page.url)
        print("PAGE TITLE:", page.title())
        print("PAGE CONTENT:", page.locator("body").inner_text())
        print("CART ITEMS:", page.locator(".cart_item").count())

        assert page.locator(".summary_total_label").is_visible()

        # Finish checkout
        page.locator("#finish").click()
        page.wait_for_url("**/checkout-complete.html")

        # Verify confirmation
        assert page.locator(".complete-header").inner_text() == "Thank you for your order!"

        print("Checkout test passed!")

        browser.close()

