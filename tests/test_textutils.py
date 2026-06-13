from textutils import word_count, to_title_case, is_palindrome, to_slug, strip_whitespace


def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("one") == 1
    assert word_count("") == 0


def test_to_title_case():
    assert to_title_case("hello world") == "Hello World"
    assert to_title_case("HELLO") == "Hello"


def test_is_palindrome():
    assert is_palindrome("racecar") is True
    assert is_palindrome("A man a plan a canal Panama") is True
    assert is_palindrome("hello") is False


def test_to_slug():
    assert to_slug("Hello World!") == "hello-world"
    assert to_slug("  spaces  ") == "spaces"
    assert to_slug("Python 3.11") == "python-311"


def test_strip_whitespace():
    assert strip_whitespace("  hello   world  ") == "hello world"
    assert strip_whitespace("no extra") == "no extra"
    assert strip_whitespace("\t tabs \n and newlines \t") == "tabs and newlines"
