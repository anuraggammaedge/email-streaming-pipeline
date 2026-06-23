from app.consumer.templates import (
    welcome_template,
    account_updated_template,
    account_deleted_template,
)

EMAIL_CONFIG = {
    "ACCOUNT_CREATED": {
        "subject": "Welcome to the Team!",
        "template": welcome_template,
    },
    "ACCOUNT_UPDATED": {
        "subject": "Account Updated",
        "template": account_updated_template,
    },
    "ACCOUNT_DELETED": {
        "subject": "Account Deleted",
        "template": account_deleted_template,
    },
}
