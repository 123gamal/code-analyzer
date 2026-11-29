# Code Analyzer

![Python](https://img.shields.io/badge/Python-3-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-API-009688)

A FastAPI service that accepts source code or an uploaded file and returns a structured code review with issues and recommendations, using the configured Gemini API.

## Features

- `POST /review` reviews source code submitted as JSON.
- `POST /review_file` reviews an uploaded source file.
- Returns structured review data through Pydantic response models.
- Uses environment-based credentials for the external model API.

## Tech stack

Python, FastAPI, Pydantic, Requests, python-dotenv, and Google Gemini API.

## Project structure

```text
api/       FastAPI routes and request/response models
chains/    Review prompt and output parsing
models/    Structured review output models
services/  Gemini request and review orchestration
```

## Installation and setup

Use Python 3.10 or newer. Install the dependencies used by the project (`fastapi`, `uvicorn`, `python-multipart`, `requests`, and `python-dotenv`). Copy `.env.example` to `.env` and set `GEMINI_API_KEY` to your own key. The `.env` file is ignored by Git. `HF_TOKEN`, `HF_MODEL`, and `MAX_TOKENS` are also listed for the local model configuration used by this project.

## Usage

Run the API from the project root:

```bash
uvicorn api.main:app --reload
```

Open `http://127.0.0.1:8000/docs` to try the review endpoints.

## Screenshots

<!-- Add an API docs or review response screenshot here. -->

## Author

123gamal

