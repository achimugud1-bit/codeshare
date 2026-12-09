# CodeShare

A Flask and JavaScript workspace for editing and sharing code snippets. It helps identify the language, highlights syntax and saves a library in the current browser. A separate tool compresses images locally.

![CodeShare editor and output showing a JavaScript snippet](docs/screenshot.webp)

## Run locally

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run
```

Open http://127.0.0.1:5000. Share small snippets using a link that places the content in its fragment. Anyone with the link can read the code. Use the download option for larger snippets. The legacy server API uses temporary in-memory storage and loses its entries on restart.

The compressor reads JPEG, PNG, WebP, AVIF and GIF when supported by your browser. It exports JPEG, PNG or WebP, and flattens animated images to a single frame. Video compression is unavailable.

## Test

```sh
python -m unittest discover -s tests -v
node tests/language.test.cjs
```
