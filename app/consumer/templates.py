def welcome_template(name: str):

    return f"""

    Hello {name},

    Welcome to our platform.

    Your account has been successfully created and is now ready to use. You can sign in and begin accessing the available features and services.

    If you have any questions or require assistance, please contact our support team.

    Thank you for choosing our platform.

    Best regards,
    Data Engineering Team
    Anurag Dubey
    """


def account_updated_template(name: str):

    return f"""

    Hello {name},

    This is to confirm that your account information has been successfully updated.

    The changes have been processed and are now reflected in our system. If you did not request these updates, please contact our support team immediately.

    Thank you for keeping your account information up to date.

    Best regards,
    Data Engineering Team
    Anurag Dubey
    """


def account_deleted_template(name: str):

    return f"""

    Hello {name},

    We would like to inform you that your account has been successfully deleted from our platform.

    As a result, you will no longer be able to access platform services using this account. If this action was not intended or was performed in error, please contact our support team as soon as possible.

    Thank you for being part of our platform.

    Best regards,
    Data Engineering Team
    Anurag Dubey
    """
