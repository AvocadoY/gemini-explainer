# Gemini Explainer

A command-line tool that extracts text from PowerPoint (`.pptx`) presentations and generates beginner-friendly explanations for each slide asynchronously using Google's Gemini API.

## Features

- **PowerPoint Parsing (`pptx_parser.py`):** Extracts text from all shapes across slides, sanitizes formatting/whitespace, and skips empty slides.
- **Asynchronous Gemini Integration (`gemini_client.py`):** Processes slides concurrently using `asyncio` with a semaphore concurrency limit, exponential backoff retries on `429` and `503` errors, per-request timeouts, and isolated per-slide error handling.
- **CLI & JSON Output (`main.py`):** Built with `argparse` (supporting a custom `--timeout` flag) and exports structured results to `<presentation_name>.json`.
- **End-to-End Testing (`test_explainer.py`):** Includes a `pytest` system test verifying full execution and JSON output generation on a demo presentation (`test.pptx`).

## Project Structure

```text
gemini-explainer/
├── main.py              # CLI entrypoint and JSON export
├── pptx_parser.py       # PowerPoint text extraction and sanitization
├── gemini_client.py     # Async Gemini API client with retries and timeout
├── test_explainer.py    # End-to-end system test using pytest
├── test.pptx            # Demo presentation for testing
├── requirements.txt     # Python dependencies
├── .gitignore           # Ignored files and build artifacts
└── README.md            # Project documentation
```

## Setup

1. **Clone the repository and enter the directory:**
   ```bash
   git clone [https://github.com/AvocadoY/gemini-explainer.git](https://github.com/AvocadoY/gemini-explainer.git)
   cd gemini-explainer
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows (CMD):
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set your Gemini API key as an environment variable:**
   ```bash
   # Windows (CMD):
   set GEMINI_API_KEY=your-api-key
   # macOS / Linux:
   export GEMINI_API_KEY="your-api-key"
   ```

## Usage

Run the explainer on any `.pptx` file:
```bash
python main.py test.pptx
```

Optionally specify a custom per-slide request timeout in seconds (default is `30.0`):
```bash
python main.py test.pptx --timeout 45
```

This generates `test.json` in the same directory containing a list of slides with their extracted text and Gemini-generated explanations.

## Running Tests

Make sure `GEMINI_API_KEY` is set in your environment, then run:
```bash
pytest
```