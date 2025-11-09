from pages.login_page import LoginPage

VALID_USER = "student"
VALID_PASS = "Password123"

def test_successful_login(driver):
    page = LoginPage(driver)
    page.load()
    page.login(VALID_USER, VALID_PASS)
    welcome = page.get_welcome_text()
    assert "Logged In Successfully" in welcome or "Logged In" in welcome, f"Expected success message, got {welcome}"
