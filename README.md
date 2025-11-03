# URL Shortener

A simple URL shortener built with FastAPI and Python.

## Features

- Shortens long URLs to short codes using base62 encoding.
- Redirects short codes to original URLs.
- Stores URL mappings in a JSON file.

## Getting Started

1. **Install dependencies:**
   ```
   pip install fastapi uvicorn pydantic
   ```

2. **Run the server:**
   ```
   uvicorn fastapimain:app --reload
   ```

3. **Usage:**
   - POST `/shorten` with a JSON body: `{"url": "https://example.com"}`
   - GET `/fetch/{key}` to retrieve the original URL.
   - GET `/{key}` to redirect to the original URL.

## Future Improvements

- Use a database for storage.
- Add caching.
- Implement authentication and analytics.