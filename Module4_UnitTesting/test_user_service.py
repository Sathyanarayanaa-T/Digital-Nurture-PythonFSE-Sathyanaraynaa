import pytest
from unittest.mock import patch, MagicMock

# Import the system under test (SUT)
from Module4_UnitTesting.user_service import process_user_onboarding


# Define target paths for patch. 
# Best Practice Tip: Patch where the dependency is IMPORTED and USED, 
# not where it is defined. Thus, we target the imports inside 'user_service'.
DB_PATCH_TARGET = "Module4_UnitTesting.user_service.database.get_user_by_id"
API_PATCH_TARGET = "Module4_UnitTesting.user_service.notification_service.send_welcome_email"


# --- 1. HAPPY PATH TEST ---
@patch(API_PATCH_TARGET)
@patch(DB_PATCH_TARGET)
def test_onboarding_happy_path(mock_get_user, mock_send_email):
    """
    Test Case 1: Happy Path.
    - Database returns a valid, active user.
    - Outbound HTTP API call returns a successful delivery response.
    
    Verifies that logic proceeds correctly and assertions validate precise call signatures.
    """
    # Arrange: Define mock database return value
    user_id = 42
    mock_user_record = {
        "id": user_id,
        "name": "Jane Doe",
        "email": "jane.doe@example.com",
        "is_active": True
    }
    mock_get_user.return_value = mock_user_record

    # Arrange: Define mock HTTP API return value
    mock_api_response = {
        "delivered": True,
        "message_id": "msg_987654321"
    }
    mock_send_email.return_value = mock_api_response

    # Act: Invoke the core service function
    result = process_user_onboarding(user_id)

    # Assert: Verify the output matches our expectations
    assert result == {
        "status": "success",
        "user_id": user_id,
        "email": "jane.doe@example.com",
        "delivered": True,
        "message_id": "msg_987654321"
    }

    # Assert mock invocations: Verify DB call was executed exactly once with the expected user_id
    mock_get_user.assert_called_once_with(user_id)

    # Assert mock invocations: Verify HTTP outbound API call was executed with the correct keyword arguments
    mock_send_email.assert_called_once_with(
        email="jane.doe@example.com",
        name="Jane Doe"
    )


# --- 2. EDGE CASE: INACTIVE USER ---
@patch(API_PATCH_TARGET)
@patch(DB_PATCH_TARGET)
def test_onboarding_inactive_user_skips_notification(mock_get_user, mock_send_email):
    """
    Test Case 2: Inactive User Profile.
    - Database returns a valid user who is marked inactive (is_active=False).
    - Service should skip calling the external HTTP notification API.
    
    Verifies branching logic and ensures side-effects are skipped using `assert_not_called()`.
    """
    # Arrange
    user_id = 101
    mock_user_record = {
        "id": user_id,
        "name": "John Doe",
        "email": "john.doe@example.com",
        "is_active": False  # Inactive user
    }
    mock_get_user.return_value = mock_user_record

    # Act
    result = process_user_onboarding(user_id)

    # Assert: Output status should show skipped
    assert result == {
        "status": "skipped",
        "reason": "Inactive user profiles do not receive welcome emails.",
        "user_id": user_id
    }

    # Assert mock invocations: Database call occurred
    mock_get_user.assert_called_once_with(user_id)

    # Assert mock invocations: HTTP API call was NOT triggered
    mock_send_email.assert_not_called()


# --- 3. EDGE CASE: USER NOT FOUND ---
@patch(API_PATCH_TARGET)
@patch(DB_PATCH_TARGET)
def test_onboarding_user_not_found(mock_get_user, mock_send_email):
    """
    Test Case 3: Missing User.
    - Database returns None (user not found).
    - Service should raise a ValueError and abort before any API calls.
    """
    # Arrange: DB returns None
    user_id = 404
    mock_get_user.return_value = None

    # Act & Assert: Verify ValueError is raised
    with pytest.raises(ValueError) as exc_info:
        process_user_onboarding(user_id)
        
    assert f"User with ID {user_id} does not exist." in str(exc_info.value)

    # Assert mock invocations: DB query was performed
    mock_get_user.assert_called_once_with(user_id)

    # Assert mock invocations: HTTP API call was NOT triggered
    mock_send_email.assert_not_called()


# --- 4. ERROR HANDLING: NETWORK / API TIMEOUT ---
@patch(API_PATCH_TARGET)
@patch(DB_PATCH_TARGET)
def test_onboarding_external_api_failure_handled_gracefully(mock_get_user, mock_send_email):
    """
    Test Case 4: API Failure / Network Timeout.
    - Database successfully returns active user.
    - Outbound HTTP API call raises an exception (e.g., connection timed out).
    
    Verifies that system does not crash and handles external failures gracefully, 
    decoupling service reliability from third-party vendor uptime.
    """
    # Arrange
    user_id = 7
    mock_user_record = {
        "id": user_id,
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "is_active": True
    }
    mock_get_user.return_value = mock_user_record

    # Arrange: Mock API call to raise an exception (like a network timeout)
    mock_send_email.side_effect = ConnectionError("Connection timed out to email provider API.")

    # Act
    result = process_user_onboarding(user_id)

    # Assert: Output status should show failed with detailed reason
    assert result["status"] == "failed"
    assert "External API notification failed" in result["reason"]
    assert "Connection timed out" in result["reason"]

    # Assert mock invocations: Verify both infrastructure calls were triggered as expected
    mock_get_user.assert_called_once_with(user_id)
    mock_send_email.assert_called_once_with(
        email="jane.smith@example.com",
        name="Jane Smith"
    )
