"""Unit tests for configuration utilities."""

from src.config import (
    get_language_from_extension,
    get_supported_languages,
    is_supported_language,
)


def test_rust_in_supported_languages() -> None:
    """Config reports Rust as a supported language."""
    assert "rust" in get_supported_languages()


def test_get_language_from_rs_extension() -> None:
    """Rust extension resolves to the rust language ID."""
    assert get_language_from_extension("main.rs") == "rust"
    assert get_language_from_extension("src/lib.RS") == "rust"


def test_is_supported_language_rust() -> None:
    """`is_supported_language` returns True for Rust."""
    assert is_supported_language("rust")
