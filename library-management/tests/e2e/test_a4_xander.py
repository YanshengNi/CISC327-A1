import uuid

from playwright.sync_api import Page, expect

BOOKS_URL = "http://localhost:5000/ui/books"


def book_form(page: Page):
    return page.locator("form").filter(has=page.locator('[name="isbn"]'))


def fill_book(page: Page, title: str, author: str):
    page.goto(BOOKS_URL)
    form = book_form(page)
    form.locator('[name="title"]').fill(title)
    form.locator('[name="author"]').fill(author)
    form.locator('[name="isbn"]').fill("9780441013593")
    form.locator('[name="total_copies"]').fill("2")
    form.locator('button, input[type="submit"]').click()


def test_add_book_success(page: Page):
    title = f"E2E Book {uuid.uuid4().hex[:8]}"

    fill_book(page, title, "Test Author")

    expect(page).to_have_url(BOOKS_URL)
    expect(page.get_by_text(title)).to_be_visible()


def test_add_book_missing_title(page: Page):
    author = f"E2E Author {uuid.uuid4().hex[:8]}"

    fill_book(page, "", author)

    title_input = book_form(page).locator('[name="title"]')
    assert title_input.evaluate("el => el.validity.valueMissing")
    page.goto(BOOKS_URL)
    expect(page.get_by_text(author)).to_have_count(0)