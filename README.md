# CodeShare

A browser workspace for saving code snippets, detecting languages, highlighting syntax and previewing supported snippets. The media compressor is available at `/compressor`.

## Stack and architecture

Flask renders Jinja templates and provides JSON endpoints. The frontend uses HTML, CSS and plain JavaScript. Python regular expressions power language detection and highlighting. HTML previews use a sandboxed iframe, and the browser downloads Pyodide 0.26.4 for Python execution. The media compressor uses browser APIs and JSZip 3.10.2 for ZIP export.

The editor uses `localStorage` for the browser's snippets and theme. Flask also keeps an in-memory snippet list. Each process has its own list and resets on restart. There is no database or account system.

| Method and route | Purpose |
| --- | --- |
| GET `/`, `/compressor` | Editor and compressor |
| POST `/api/detect` | Detect language from `code` |
| POST `/api/highlight` | Highlight `code` using `language` |
| GET, POST `/api/snippets` | List or create temporary snippets |
| GET, DELETE `/api/snippets/<id>` | Read or delete a temporary snippet |
| GET `/api/languages` | List supported languages |

## Run and test

Use Python 3.12 and run from the repository root.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m flask --app app run
```

Open http://127.0.0.1:5000. Network access is required for the CDN libraries. No environment variables are required.

## Hosting and limitations

Use a Python host with a WSGI server. For example, install Gunicorn and start `gunicorn app:app --bind 0.0.0.0:$PORT` with `PORT` set by your host. The public demo URL is https://codeshare-five-beta.vercel.app. The repository carries no Vercel configuration. Use a single worker if you want one shared, temporary in-memory list for a demo.

Treat the snippet API as public demo data. Keep credentials and private snippets out of it. The API needs authentication, per-user storage and request limits before use as a shared service. Browser execution is intended for code you trust.
