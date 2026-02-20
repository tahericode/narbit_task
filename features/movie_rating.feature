Feature: Movie Rating
  As a user
  I want to rate movies I've watched
  So that I can track my opinions

  Background:
    Given I am logged in as "ratinguser@example.com"

  Scenario: Rate a watched movie
    Given I have a movie "The Matrix" with status "watched"
    When I rate "The Matrix" with 5 stars
    Then the movie rating should be 5
    And the response status should be 200

  Scenario: Cannot rate an unwatched movie
    Given I have a movie "Inception" with status "want_to_watch"
    When I try to rate "Inception" with 5 stars
    Then I should get error "Can only rate watched movies"
    And the response status should be 400

  Scenario: Invalid rating value - too high
    Given I have a movie "The Matrix" with status "watched"
    When I try to rate "The Matrix" with 6 stars
    Then I should get error "Rating must be between 1 and 5"
    And the response status should be 400

  Scenario: Invalid rating value - too low
    Given I have a movie "The Matrix" with status "watched"
    When I try to rate "The Matrix" with 0 stars
    Then I should get error "Rating must be between 1 and 5"
    And the response status should be 400

  Scenario: Update movie rating
    Given I have a movie "Inception" with status "watched" and rating 3
    When I update the rating to 5 stars
    Then the movie rating should be 5
    And the response status should be 200

  Scenario: Get movie statistics
    Given I have created multiple movies with different statuses and ratings
    When I get movie statistics
    Then I should receive statistics with total movies count
    And I should receive statistics grouped by status
    And I should receive statistics grouped by genre
    And the response status should be 200

