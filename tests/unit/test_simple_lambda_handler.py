import pytest

from src.simple_lambda.simple_lambda_handler import lambda_handler

def test_always_fails():
    assert False

def test_simple_lambda_handler():
    event = {
        "key1": "value1",
        "key2": "value2",
        "key3": "value3"
    }
    context = None  # You can create a mock context if needed

    response = lambda_handler(event, context)

    assert response["statusCode"] == 200
    assert response["body"] == ("Hello from Lambda!")
