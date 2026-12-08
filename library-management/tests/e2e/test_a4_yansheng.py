
import os
from uuid import uuid4
from playwright.sync_api import Page, expect

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000")


def test_add_member_invalid_email(page: Page):
    name = f"Invalid Member {uuid4().hex[:8]}"

    page.goto(f"{BASE_URL}/ui/members")

    page.get_by_label("Name", exact=True).fill(name)

    email = page.get_by_label("Email", exact=True)
    email.fill("invalid-email")

    page.get_by_role("button", name="Add Member").click()

    assert email.evaluate("(el) => el.validity.typeMismatch")
    assert email.evaluate("(el) => el.validationMessage")

    expect(
        page.get_by_role("cell", name=name, exact=True)
    ).to_have_count(0)

    page.reload()

    expect(
        page.get_by_role("cell", name=name, exact=True)
    ).to_have_count(0)

def test_add_member_success(page: Page):
    name = f"Valid Member {uuid4().hex[:8]}"
    email = f"member_{uuid4().hex[:8]}@example.com"

    page.goto(f"{BASE_URL}/ui/members")

    page.get_by_label("Name", exact=True).fill(name)
    page.get_by_label("Email", exact=True).fill(email)

    page.get_by_role("button", name="Add Member").click()

    expect(
        page.get_by_role("cell", name=name, exact=True)
    ).to_be_visible()

    expect(
        page.get_by_role("cell", name=email, exact=True)
    ).to_be_visible()

    page.reload()

    expect(
        page.get_by_role("cell", name=name, exact=True)
    ).to_be_visible()