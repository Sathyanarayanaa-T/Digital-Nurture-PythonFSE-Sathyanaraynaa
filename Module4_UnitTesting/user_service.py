from Module4_UnitTesting import database, notification_service

def process_user_onboarding(user_id: int) -> dict:
    """Core business logic for onboarding a user.

    Steps:
      1. Fetch user data from the database.
      2. If the user doesn't exist, raise a ValueError.
      3. If the user profile is marked as inactive, skip sending notifications.
      4. If the user is active, trigger an outbound HTTP API request to send a welcome email.
      5. Return a status report of the onboarding process.

    This function coordinates database operations and outbound API calls.
    To unit test this logic, we must completely mock all infrastructure layers
    (database and notification_service) so we only test the routing, branching,
    and side-effect conditions.
    """
    # 1. Database interaction (Infrastructure dependency)
    user_record = database.get_user_by_id(user_id)
    
    if user_record is None:
        raise ValueError(f"User with ID {user_id} does not exist.")
    
    # 2. Check business rules/conditions
    if not user_record.get("is_active", False):
        return {
            "status": "skipped",
            "reason": "Inactive user profiles do not receive welcome emails.",
            "user_id": user_id
        }
    
    # 3. HTTP Outbound API interaction (Infrastructure dependency)
    try:
        api_result = notification_service.send_welcome_email(
            email=user_record["email"],
            name=user_record["name"]
        )
        email_delivered = api_result.get("delivered", False)
        message_id = api_result.get("message_id")
    except Exception as exc:
        # Decouple service resilience from external API downtime
        return {
            "status": "failed",
            "reason": f"External API notification failed: {str(exc)}",
            "user_id": user_id
        }

    return {
        "status": "success",
        "user_id": user_id,
        "email": user_record["email"],
        "delivered": email_delivered,
        "message_id": message_id
    }
