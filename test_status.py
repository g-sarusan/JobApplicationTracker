from applications import update_application_status

update_application_status(
    application_id=111,
    new_status="Rejected",
    notes="Not selected"
)

print("Status update test completed")