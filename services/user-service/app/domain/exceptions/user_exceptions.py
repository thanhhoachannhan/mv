"""User Domain Exceptions."""


class UserDomainException(Exception):
    """Base exception for User domain."""

    pass


class UserNotFoundException(UserDomainException):
    """Exception raised when user is not found."""

    def __init__(self, user_id: str = None, email: str = None):
        if user_id:
            message = f"User with ID {user_id} not found"
        elif email:
            message = f"User with email {email} not found"
        else:
            message = "User not found"
        super().__init__(message)


class UserAlreadyExistsException(UserDomainException):
    """Exception raised when user already exists."""

    def __init__(self, email: str = None, username: str = None):
        if email:
            message = f"User with email {email} already exists"
        elif username:
            message = f"User with username {username} already exists"
        else:
            message = "User already exists"
        super().__init__(message)


class InvalidUserStateException(UserDomainException):
    """Exception raised when user state is invalid for operation."""

    def __init__(self, message: str = "Invalid user state"):
        super().__init__(message)


class InvalidCredentialsException(UserDomainException):
    """Exception raised when credentials are invalid."""

    def __init__(self, message: str = "Invalid credentials"):
        super().__init__(message)

