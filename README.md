# textutils

A small Python utility library for common string operations.

## Features

- Word count
- Title case conversion
- Palindrome check
- Slug generation (URL-friendly strings)

## Usage

```python
from textutils import word_count, to_slug, is_palindrome, to_title_case

word_count("hello world")      # 2
to_slug("Hello World!")        # "hello-world"
is_palindrome("racecar")       # True
to_title_case("hello world")   # "Hello World"
```

## Running tests

```bash
python -m pytest tests/
```
