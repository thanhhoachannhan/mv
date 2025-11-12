"""Unit tests for User Entity."""
import pytest
from app.domain.entities.user import User
from app.domain.value_objects.email import Email
from app.domain.value_objects.password import Password
from app.domain.exceptions.user_exceptions import InvalidUserStateException


def test_create_user():
    """Test user creation."""
    user = User.create(
        email="test@example.com",
        username="testuser",
        password="SecurePass123",
        first_name="Test",
        last_name="User",
        role="customer"
    )
    
    assert user.id is not None
    assert str(user.email) == "test@example.com"
    assert user.username == "testuser"
    assert user.is_active == True
    assert user.is_verified == False


def test_email_validation():
    """Test email value object validation."""
    # Valid email
    email = Email("valid@example.com")
    assert str(email) == "valid@example.com"
    
    # Invalid email
    with pytest.raises(ValueError):
        Email("invalid-email")


def test_password_hashing():
    """Test password hashing and verification."""
    password = Password.create("SecurePass123")
    
    # Password should be hashed
    assert password.hashed_value != "SecurePass123"
    
    # Should verify correctly
    assert password.verify("SecurePass123") == True
    assert password.verify("WrongPassword") == False


def test_user_verify_email():
    """Test email verification."""
    user = User.create("test@example.com", "test", "Pass123", "Test", "User")
    
    # Initially not verified
    assert user.is_verified == False
    
    # Verify email
    user.verify_email()
    assert user.is_verified == True
    
    # Cannot verify twice
    with pytest.raises(InvalidUserStateException):
        user.verify_email()


def test_user_full_name():
    """Test full name property."""
    user = User.create("test@example.com", "test", "Pass123", "John", "Doe")
    assert user.full_name == "John Doe"

