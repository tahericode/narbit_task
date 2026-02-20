"""Common step definitions for BDD tests."""
import os
from typing import Optional

import httpx
from behave import given, when, then

# Base URL for API
BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")


class TestContext:
    """Test context to store state between steps."""

    def __init__(self):
        self.client = httpx.Client(base_url=BASE_URL, timeout=30.0)
        self.response: Optional[httpx.Response] = None
        self.access_token: Optional[str] = None
        self.refresh_token: Optional[str] = None
        self.user_id: Optional[str] = None
        self.movie_id: Optional[str] = None
        self.movies: list = []


@given("the API is running")
def step_api_running(context):
    """Verify API is running."""
    # This is a placeholder - in real tests, you'd ping the health endpoint
    pass


@given('I am registered with email "{email}" and password "{password}"')
def step_registered_user(context, email: str, password: str):
    """Register a user."""
    username = email.split("@")[0]
    response = context.client.post(
        "/api/v1/auth/register",
        json={"email": email, "username": username, "password": password},
    )
    assert response.status_code == 201, f"Registration failed: {response.text}"


@given('I am registered with email "{email}"')
def step_registered_user_email(context, email: str):
    """Register a user with default password."""
    step_registered_user(context, email, "defaultpass123")


@given('I am logged in as "{email}"')
def step_logged_in(context, email: str):
    """Login and store tokens."""
    password = "defaultpass123"
    # Try to register first if not exists
    username = email.split("@")[0]
    try:
        context.client.post(
            "/api/v1/auth/register",
            json={"email": email, "username": username, "password": password},
        )
    except Exception:
        pass  # User might already exist

    # Login
    response = context.client.post(
        "/api/v1/auth/login", json={"email": email, "password": password}
    )
    assert response.status_code == 200, f"Login failed: {response.text}"
    data = response.json()
    context.access_token = data["access_token"]
    context.refresh_token = data["refresh_token"]


@given('I have created a movie "{title}" with id stored')
def step_create_movie_stored(context, title: str):
    """Create a movie and store its ID."""
    if not context.access_token:
        step_logged_in(context, "temp@example.com")

    response = context.client.post(
        "/api/v1/movies",
        json={"title": title, "status": "want_to_watch"},
        headers={"Authorization": f"Bearer {context.access_token}"},
    )
    assert response.status_code == 201, f"Movie creation failed: {response.text}"
    context.movie_id = response.json()["id"]


@given('I have created movies "{title1}", "{title2}", and "{title3}"')
def step_create_multiple_movies(context, title1: str, title2: str, title3: str):
    """Create multiple movies."""
    for title in [title1, title2, title3]:
        step_create_movie_stored(context, title)


@given('I have a movie "{title}" with status "{status}"')
def step_create_movie_with_status(context, title: str, status: str):
    """Create a movie with specific status."""
    if not context.access_token:
        step_logged_in(context, "temp@example.com")

    response = context.client.post(
        "/api/v1/movies",
        json={"title": title, "status": status},
        headers={"Authorization": f"Bearer {context.access_token}"},
    )
    assert response.status_code == 201, f"Movie creation failed: {response.text}"
    context.movie_id = response.json()["id"]


@given('I have a movie "{title}" with status "{status}" and rating {rating:d}')
def step_create_movie_with_rating(context, title: str, status: str, rating: int):
    """Create a movie with status and rating."""
    step_create_movie_with_status(context, title, status)
    if status == "watched":
        response = context.client.patch(
            f"/api/v1/movies/{context.movie_id}/rating",
            json={"rating": float(rating)},
            headers={"Authorization": f"Bearer {context.access_token}"},
        )
        assert response.status_code == 200


@then("the response status should be {status_code:d}")
def step_check_status(context, status_code: int):
    """Check response status code."""
    assert (
        context.response.status_code == status_code
    ), f"Expected {status_code}, got {context.response.status_code}: {context.response.text}"


@then('I should get error "{error_message}"')
def step_check_error(context, error_message: str):
    """Check error message in response."""
    assert context.response.status_code >= 400, "Expected error response"
    data = context.response.json()
    assert error_message.lower() in data.get("detail", "").lower(), f"Error message not found: {data}"

