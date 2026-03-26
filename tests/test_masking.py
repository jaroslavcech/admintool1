from src.masking import mask_sensitive_text


def test_masks_password_and_bearer_values() -> None:
    text = "curl -H 'Authorization: Bearer abc123' --password mysecret"

    masked = mask_sensitive_text(text)

    assert "abc123" not in masked
    assert "mysecret" not in masked
    assert "Bearer ********" in masked
    assert "--password ********" in masked


def test_masks_connection_string_password() -> None:
    text = "postgres://user:supersecret@localhost:5432/app"

    masked = mask_sensitive_text(text)

    assert "supersecret" not in masked
    assert "postgres://user:********@localhost:5432/app" == masked
