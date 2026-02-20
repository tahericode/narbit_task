"""Authentication step definitions."""
import httpx
from behave import given, when, then


@when('I register with email "{email}", username "{username}", and password "{password}"')
def step_register(context, email: str, username: str, password: str):
    """Register a new user."""
    context.response = context.client.post(
        "/api/v1/auth/register",
        json={"email": email, "username": username, "password": password},
    )


@when('I try to register with email "{email}", username "{username}", and password "{password}"')
def step_try_register(context, email: str, username: str, password: str):
    """Try to register (may fail)."""
    context.response = context.client.post(
        "/api/v1/auth/register",
        json={"email": email, "username": username, "password": password},
    )


@when('I login with email "{email}" and password "{password}"')
def step_login(context, email: str, password: str):
    """Login user."""
    context.response = context.client.post(
        "/api/v1/auth/login", json={"email": email, "password": password}
    )
    if context.response.status_code == 200:
        data = context.response.json()
        context.access_token = data["access_token"]
        context.refresh_token = data["refresh_token"]


@when('I try to login with email "{email}" and password "{password}"')
def step_try_login(context, email: str, password: str):
    """Try to login (may fail)."""
    context.response = context.client.post(
        "/api/v1/auth/login", json={"email": email, "password": password}
    )


@when("I refresh my access token")
def step_refresh_token(context):
    """Refresh access token."""
    assert context.refresh_token, "No refresh token available"
    context.response = context.client.post(
        "/api/v1/auth/refresh", json={"refresh_token": context.refresh_token}
    )


@when("I get my user information")
def step_get_user_info(context):
    """Get current user information."""
    assert context.access_token, "No access token available"
    context.response = context.client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when("I try to get my user information without token")
def step_get_user_no_token(context):
    """Try to get user info without token."""
    context.response = context.client.get("/api/v1/auth/me")


@then("I should receive a user response with email {email}")
def step_check_user_email(context, email: str):
    """Check user email in response."""
    data = context.response.json()
    assert data["email"] == email, f"Expected {email}, got {data['email']}"


@then("I should receive access and refresh tokens")
def step_check_tokens(context):
    """Check tokens in response."""
    data = context.response.json()
    assert "access_token" in data, "No access token in response"
    assert "refresh_token" in data, "No refresh token in response"
    assert data["token_type"] == "bearer", "Invalid token type"


@then("I should receive a new access token")
def step_check_new_token(context):
    """Check new access token in response."""
    data = context.response.json()
    assert "access_token" in data, "No access token in response"
    assert data["token_type"] == "bearer", "Invalid token type"


@then('I should receive user data with email "{email}"')
def step_check_user_data(context, email: str):
    """Check user data in response."""
    data = context.response.json()
    assert data["email"] == email, f"Expected {email}, got {data['email']}"

