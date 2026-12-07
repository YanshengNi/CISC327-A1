import re
import uuid

from playwright.sync_api import Page, expect

BASE_URL = "http://localhost:5000"


def submit_book(page: Page, title: str, isbn: str):
    page.goto(f"{BASE_URL}/add_book")
    page.locator('[name="title"]').fill(title)
    page.locator('[name="author"]').fill("Test Author")
    page.locator('[name="isbn"]').fill(isbn)
    page.locator('[name="total_copies"]').fill("2")
    page.locator('button[type="submit"]').click()


def test_add_book_success(page: Page):
    title = f"E2E Book {uuid.uuid4().hex[:8]}"
    isbn = f"{uuid.uuid4().int % 10**13:013d}"

    submit_book(page, title, isbn)

    expect(page.get_by_text(re.compile("successfully added", re.I))).to_be_visible()
    page.goto(f"{BASE_URL}/catalog")
    row = page.get_by_role("row").filter(has_text=title)
    expect(row).to_be_visible()
    expect(row).to_contain_text(isbn)


def test_add_book_short_isbn(page: Page):
    title = f"E2E Invalid {uuid.uuid4().hex[:8]}"
    isbn = f"{uuid.uuid4().int % 10**12:012d}"

    submit_book(page, title, isbn)

    expect(page.get_by_text(re.compile("13 digits", re.I)).first).to_be_visible()
    page.goto(f"{BASE_URL}/catalog")
    expect(page.get_by_role("table")).to_be_visible()
    expect(page.get_by_text(title)).to_have_count(0)