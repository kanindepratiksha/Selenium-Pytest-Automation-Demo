def test_open_google(driver):
    driver.get("https://www.google.com")
    title = driver.title
    assert "Google" in title, f"Expected 'Google' in title, got {title}"
