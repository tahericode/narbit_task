Feature: Movie Management
  As an authenticated user
  I want to manage my movie watchlist
  So that I can track movies I want to watch or have watched

  Background:
    Given I am logged in as "movieuser@example.com"

  Scenario: Create a new movie
    When I create a movie with title "The Matrix", genre "Sci-Fi", and status "want_to_watch"
    Then the movie should be created with title "The Matrix"
    And the response status should be 201

  Scenario: Get all my movies
    Given I have created movies "Inception", "Interstellar", and "The Matrix"
    When I get all my movies
    Then I should receive a list with 3 movies
    And the response status should be 200

  Scenario: Get a specific movie
    Given I have created a movie "The Dark Knight" with id stored
    When I get the movie by id
    Then I should receive movie "The Dark Knight"
    And the response status should be 200

  Scenario: Update a movie
    Given I have created a movie "Old Title" with id stored
    When I update the movie with title "New Title"
    Then the movie title should be "New Title"
    And the response status should be 200

  Scenario: Update movie status
    Given I have created a movie "Movie to Watch" with status "want_to_watch"
    When I update the movie status to "watching"
    Then the movie status should be "watching"
    And the response status should be 200

  Scenario: Delete a movie
    Given I have created a movie "Movie to Delete" with id stored
    When I delete the movie
    Then the movie should be deleted
    And the response status should be 204

  Scenario: Get movies filtered by status
    Given I have created movies with different statuses
    When I get movies with status "watched"
    Then I should only receive movies with status "watched"
    And the response status should be 200

  Scenario: Get movies filtered by genre
    Given I have created movies with different genres
    When I get movies with genre "Action"
    Then I should only receive movies with genre "Action"
    And the response status should be 200

  Scenario: Access another user's movie
    Given I am logged in as "user1@example.com"
    And I have created a movie "Private Movie" with id stored
    And I am logged in as "user2@example.com"
    When I try to get the movie by id
    Then I should get error "Movie not found"
    And the response status should be 404

