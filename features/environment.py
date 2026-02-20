"""Behave environment configuration."""
from features.steps.common_steps import TestContext


def before_all(context):
    """Set up test environment before all tests."""
    context.test_context = TestContext()


def after_all(context):
    """Clean up after all tests."""
    if hasattr(context, "test_context"):
        context.test_context.client.close()


def before_scenario(context, scenario):
    """Set up before each scenario."""
    context.client = context.test_context.client
    context.response = None
    context.access_token = context.test_context.access_token
    context.refresh_token = context.test_context.refresh_token
    context.movie_id = context.test_context.movie_id
    context.movies = []


def after_scenario(context, scenario):
    """Clean up after each scenario."""
    # Reset state but keep client
    context.response = None
    context.movie_id = None
    context.movies = []

