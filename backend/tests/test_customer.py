import pytest
from pydantic import ValidationError
from app.schemas.customer import CustomerCreate


def test_create_valid_customer():
    customer = CustomerCreate(
        name="Alice",
        email="alice@example.com",
        company="Example GmbH"
    )

    assert customer.name == "Alice"
    assert customer.email == "alice@example.com"
    assert customer.company == "Example GmbH"

# This test checks that creating a CustomerCreate instance with valid data works as expected.

def test_create_invalid_customer_email():
    with pytest.raises(ValidationError):
        CustomerCreate(
            name="Bob",
            email="not-an-email",
            company="Example GmbH"
        )

# This test checks that creating a CustomerCreate instance with an invalid email raises a ValidationError.

def test_create_empty_company():
    customer = CustomerCreate(
        name="Cynthia",
        email="cynthia@example.com",
    )
    assert customer.name == "Cynthia"
    assert customer.email == "cynthia@example.com"
    assert customer.company is None

# This test checks that creating a CustomerCreate instance without a company sets the company attribute to None.

def test_create_empty_name():
    with pytest.raises(ValidationError):
        CustomerCreate(
            name="",
            email="anonymus@example.com",
            company="Example GmbH"
        )

# This test checks that creating a CustomerCreate instance with an empty name raises a ValidationError.