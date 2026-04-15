import pytest
from src.main import AWSIAMClient, create_user_in_pingfederate, map_user_to_aws_role, get_environment_variable
import os


def test_create_role():
    iam_client = AWSIAMClient()
    role_name = "test-role"
    assume_role_policy = {}
    arn = iam_client.create_role(role_name, assume_role_policy)
    assert "arn:aws:iam::" in arn


def test_create_user_in_pingfederate():
    result = create_user_in_pingfederate("testuser", "password")
    assert result == True


def test_map_user_to_aws_role():
    result = map_user_to_aws_role("testuser", "arn:aws:iam::123456789012:role/test-role")
    assert result == True


def test_get_environment_variable_success(monkeypatch):
    monkeypatch.setenv("TEST_VAR", "test_value")
    assert get_environment_variable("TEST_VAR") == "test_value"


def test_get_environment_variable_failure():
    with pytest.raises(ValueError):
        get_environment_variable("NON_EXISTENT_VAR")