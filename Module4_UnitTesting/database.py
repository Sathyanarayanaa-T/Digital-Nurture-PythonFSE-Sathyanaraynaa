def get_user_by_id(user_id: int) -> dict:
    """Fetches a user record from the database.

    In a real application, this would run a SQL query on a PostgreSQL database connection.
    If called during unit testing without mocking, it will fail due to lack of a real database connection.
    """
    # Simulate a database connection failure to prove isolation in tests
    raise ConnectionError(
        f"Database connection failed! Attempted to query user {user_id} "
        "from PostgreSQL database without mocking the database layer."
    )
