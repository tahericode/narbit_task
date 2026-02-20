Feature: User Authentication
  As a user
  I want to register, login, and manage my authentication
  So that I can securely access the movie watchlist API

  Background:
    Given the API is running

  Scenario: Register a new user
    When I register with email "test@example.com", username "testuser", and password "testpass123"
    Then I should receive a user response with email "test@example.com"
    And the response status should be 201

  Scenario: Register with duplicate email
    Given I am registered with email "duplicate@example.com"
    When I try to register with email "duplicate@example.com", username "another", and password "pass123"
    Then I should get error "User with this email already exists"
    And the response status should be 409

  Scenario: Login with valid credentials
    Given I am registered with email "login@example.com" and password "password123"
    When I login with email "login@example.com" and password "password123"
    Then I should receive access and refresh tokens
    And the response status should be 200

  Scenario: Login with invalid credentials
    Given I am registered with email "valid@example.com" and password "correctpass"
    When I try to login with email "valid@example.com" and password "wrongpass"
    Then I should get error "Invalid email or password"
    And the response status should be 401

  Scenario: Refresh access token
    Given I am logged in as "refresh@example.com"
    When I refresh my access token
    Then I should receive a new access token
    And the response status should be 200

  Scenario: Get current user information
    Given I am logged in as "me@example.com"
    When I get my user information
    Then I should receive user data with email "me@example.com"
    And the response status should be 200

  Scenario: Get current user without authentication
    When I try to get my user information without token
    Then I should get error "Invalid authentication credentials"
    And the response status should be 401

