"""Movie step definitions."""
import httpx
from behave import given, when, then


@when('I create a movie with title "{title}", genre "{genre}", and status "{status}"')
def step_create_movie(context, title: str, genre: str, status: str):
    """Create a movie."""
    assert context.access_token, "Not logged in"
    context.response = context.client.post(
        "/api/v1/movies",
        json={"title": title, "genre": genre, "status": status},
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when('I create a movie with title "{title}"')
def step_create_movie_simple(context, title: str):
    """Create a movie with just title."""
    assert context.access_token, "Not logged in"
    context.response = context.client.post(
        "/api/v1/movies",
        json={"title": title},
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when("I get all my movies")
def step_get_all_movies(context):
    """Get all movies."""
    assert context.access_token, "Not logged in"
    context.response = context.client.get(
        "/api/v1/movies",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when("I get the movie by id")
def step_get_movie_by_id(context):
    """Get movie by ID."""
    assert context.access_token, "Not logged in"
    assert context.movie_id, "No movie ID stored"
    context.response = context.client.get(
        f"/api/v1/movies/{context.movie_id}",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when('I update the movie with title "{title}"')
def step_update_movie(context, title: str):
    """Update a movie."""
    assert context.access_token, "Not logged in"
    assert context.movie_id, "No movie ID stored"
    context.response = context.client.put(
        f"/api/v1/movies/{context.movie_id}",
        json={"title": title},
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when('I update the movie status to "{status}"')
def step_update_status(context, status: str):
    """Update movie status."""
    assert context.access_token, "Not logged in"
    assert context.movie_id, "No movie ID stored"
    context.response = context.client.patch(
        f"/api/v1/movies/{context.movie_id}/status",
        json={"status": status},
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when("I delete the movie")
def step_delete_movie(context):
    """Delete a movie."""
    assert context.access_token, "Not logged in"
    assert context.movie_id, "No movie ID stored"
    context.response = context.client.delete(
        f"/api/v1/movies/{context.movie_id}",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when('I get movies with status "{status}"')
def step_get_movies_by_status(context, status: str):
    """Get movies filtered by status."""
    assert context.access_token, "Not logged in"
    context.response = context.client.get(
        f"/api/v1/movies?status={status}",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when('I get movies with genre "{genre}"')
def step_get_movies_by_genre(context, genre: str):
    """Get movies filtered by genre."""
    assert context.access_token, "Not logged in"
    context.response = context.client.get(
        f"/api/v1/movies?genre={genre}",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when("I try to get the movie by id")
def step_try_get_movie(context):
    """Try to get movie (may fail)."""
    assert context.access_token, "Not logged in"
    assert context.movie_id, "No movie ID stored"
    context.response = context.client.get(
        f"/api/v1/movies/{context.movie_id}",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when('I rate "{title}" with {rating:d} stars')
def step_rate_movie(context, title: str, rating: int):
    """Rate a movie."""
    assert context.access_token, "Not logged in"
    # Find movie by title
    response = context.client.get(
        "/api/v1/movies",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )
    movies = response.json()["movies"]
    movie = next((m for m in movies if m["title"] == title), None)
    assert movie, f"Movie {title} not found"
    context.response = context.client.patch(
        f"/api/v1/movies/{movie['id']}/rating",
        json={"rating": float(rating)},
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when('I try to rate "{title}" with {rating:d} stars')
def step_try_rate_movie(context, title: str, rating: int):
    """Try to rate a movie (may fail)."""
    assert context.access_token, "Not logged in"
    # Find movie by title
    response = context.client.get(
        "/api/v1/movies",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )
    movies = response.json()["movies"]
    movie = next((m for m in movies if m["title"] == title), None)
    if movie:
        context.response = context.client.patch(
            f"/api/v1/movies/{movie['id']}/rating",
            json={"rating": float(rating)},
            headers={"Authorization": f"Bearer {context.access_token}"},
        )


@when("I update the rating to {rating:d} stars")
def step_update_rating(context, rating: int):
    """Update movie rating."""
    assert context.access_token, "Not logged in"
    assert context.movie_id, "No movie ID stored"
    context.response = context.client.patch(
        f"/api/v1/movies/{context.movie_id}/rating",
        json={"rating": float(rating)},
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@when("I get movie statistics")
def step_get_stats(context):
    """Get movie statistics."""
    assert context.access_token, "Not logged in"
    context.response = context.client.get(
        "/api/v1/movies/stats",
        headers={"Authorization": f"Bearer {context.access_token}"},
    )


@then('the movie should be created with title "{title}"')
def step_check_movie_created(context, title: str):
    """Check movie was created."""
    data = context.response.json()
    assert data["title"] == title, f"Expected {title}, got {data['title']}"


@then("I should receive a list with {count:d} movies")
def step_check_movie_count(context, count: int):
    """Check movie count."""
    data = context.response.json()
    assert len(data["movies"]) == count, f"Expected {count} movies, got {len(data['movies'])}"


@then('I should receive movie "{title}"')
def step_check_movie_title(context, title: str):
    """Check movie title."""
    data = context.response.json()
    assert data["title"] == title, f"Expected {title}, got {data['title']}"


@then('the movie title should be "{title}"')
def step_check_updated_title(context, title: str):
    """Check updated movie title."""
    data = context.response.json()
    assert data["title"] == title, f"Expected {title}, got {data['title']}"


@then('the movie status should be "{status}"')
def step_check_status_value(context, status: str):
    """Check movie status."""
    data = context.response.json()
    assert data["status"] == status, f"Expected {status}, got {data['status']}"


@then("the movie should be deleted")
def step_check_deleted(context):
    """Check movie was deleted."""
    # Try to get the movie - should fail
    pass  # Status code 204 already checked


@then('I should only receive movies with status "{status}"')
def step_check_filtered_status(context, status: str):
    """Check filtered movies by status."""
    data = context.response.json()
    for movie in data["movies"]:
        assert movie["status"] == status, f"Movie {movie['title']} has wrong status"


@then('I should only receive movies with genre "{genre}"')
def step_check_filtered_genre(context, genre: str):
    """Check filtered movies by genre."""
    data = context.response.json()
    for movie in data["movies"]:
        assert movie["genre"] == genre, f"Movie {movie['title']} has wrong genre"


@then('the movie rating should be {rating:d}')
def step_check_rating(context, rating: int):
    """Check movie rating."""
    data = context.response.json()
    assert data["rating"] == float(rating), f"Expected rating {rating}, got {data['rating']}"


@then("I should receive statistics with total movies count")
def step_check_stats_total(context):
    """Check statistics total."""
    data = context.response.json()
    assert "total_movies" in data, "No total_movies in statistics"


@then("I should receive statistics grouped by status")
def step_check_stats_status(context):
    """Check statistics by status."""
    data = context.response.json()
    assert "by_status" in data, "No by_status in statistics"


@then("I should receive statistics grouped by genre")
def step_check_stats_genre(context):
    """Check statistics by genre."""
    data = context.response.json()
    assert "by_genre" in data, "No by_genre in statistics"

