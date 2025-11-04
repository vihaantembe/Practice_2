# Expense Tracker Python API

This directory contains the FastAPI backend for the Expense Tracker application.

## Setup

1.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    ```
2.  **Activate the virtual environment**:
    -   On Windows: `.\venv\Scripts\activate`
    -   On macOS/Linux: `source venv/bin/activate`
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Configure environment variables**:
    Create a `.env` file in this directory based on `.env.example` and fill in your database URL and exchange rate API key.
5.  **Run the application**:
    ```bash
    uvicorn src.main:app --reload
    ```

The API will be accessible at `http://127.0.0.1:8000`.