# Meeting Minutes Generator

An AI-powered meeting minutes generator built with Python, Streamlit, and Google's Gemini API.

Convert raw meeting notes and transcripts into structured, professional meeting minutes.

## Features

- **AI-powered summarization:** Generate structured meeting minutes using Gemini.
- **Discussion points:** Identify important topics discussed.
- **Decision extraction:** Separate key decisions from general discussions.
- **Action items:** Extract tasks, owners, and deadlines when specified.
- **Open questions:** Identify unresolved topics.
- **Token tracking:** Monitor input, output, and total token usage.
- **Cost estimation:** Calculate estimated API costs when pricing is configured.
- **Markdown export:** Download generated minutes.
- **Input validation:** Handle empty and excessively long meeting notes.

## Tech Stack

- Python
- Google Gemini API (`google-genai`)
- Streamlit
- uv
- pytest
- Ruff

## Project Structure

```text
meeting-minutes/
├── src/
│   └── meeting_minutes/
│       ├── __init__.py
│       ├── config.py
│       ├── service.py
│       └── cost.py
├── tests/
├── app.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd meeting-minutes
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure Gemini API

Create a `.env` file using the example:

```bash
cp .env.example .env
```

Add your Gemini API key to `.env`:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_gemini_model
GEMINI_MAX_OUTPUT_TOKENS=1200
```

Keep your API key private. Never commit `.env` to GitHub.

### 4. Run the application

```bash
uv run streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## Running Tests

```bash
uv run pytest
```

## Code Quality

Check code using Ruff:

```bash
uv run ruff check .
```

Format code using Ruff:

```bash
uv run ruff format .
```

## Security and Limitations

- API keys are stored in environment variables.
- Meeting notes are sent to the Gemini API for processing.
- Generated minutes should be reviewed for factual accuracy.
- AI-generated content may omit context or misinterpret ambiguous statements.
- API costs depend on the selected Gemini model and usage.

## Future Improvements

- Meeting transcript file uploads.
- PDF export.
- Meeting history.
- Improved action-item tracking.
- Support for additional AI providers.

## Author

**Aarya Karpe**

GitHub: [Aarya916](https://github.com/Aarya916)