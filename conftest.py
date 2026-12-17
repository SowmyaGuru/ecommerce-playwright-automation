import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from utils.json_reader import read_json

login_data = read_json("login_data.json")


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "args": ["--start-maximized"]
    }


@pytest.fixture
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "no_viewport": True
    }


@pytest.fixture
def logged_in_user(page: Page):

    login_page = LoginPage(page)
    valid_user = login_data["valid_login"]

    login_page.navigate()
    login_page.login(
        valid_user["username"],
        valid_user["password"]
    )

    return page