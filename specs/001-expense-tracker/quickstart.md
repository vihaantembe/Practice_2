# Quickstart Guide: Expense Tracker with Analytics and Goal Setting

This guide provides a quick overview of how to set up and run the Expense Tracker application.

## 1. Prerequisites

Before you begin, ensure you have the following installed:

*   **Docker & Docker Compose**: For running the PostgreSQL database and potentially other services.
*   **Python 3.10+**: For the FastAPI backend.
*   **Java 17+**: For the Spring Boot service.
*   **Node.js (LTS) & npm/yarn**: For the React frontend.

## 2. Setup Database (PostgreSQL)

The application uses PostgreSQL for data persistence. You can set up a local PostgreSQL instance using Docker Compose.

1.  Navigate to the `backend/database` directory.
2.  Create a `.env` file based on `.env.example` and fill in your database credentials.
3.  Run the database container:
    ```bash
    docker-compose up -d
    ```
4.  Apply database migrations (using Alembic for Python backend):
    ```bash
    # Navigate to backend/python-api
    cd backend/python-api
    alembic upgrade head
    ```

## 3. Setup Backend Services

### Python FastAPI Service

This service handles core expense tracking, goal management, and spending plans.

1.  Navigate to the `backend/python-api` directory.
2.  Create a `.env` file based on `.env.example` and configure your database connection string.
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Run the FastAPI application:
    ```bash
    uvicorn src.main:app --reload
    ```
    The API will be available at `http://localhost:8000`.

### Java Spring Boot Service

This service handles currency conversion and potentially other specialized tasks.

1.  Navigate to the `backend/java-service` directory.
2.  Build the project:
    ```bash
    ./mvnw clean install
    ```
3.  Run the application:
    ```bash
    java -jar target/java-service-0.0.1-SNAPSHOT.jar
    ```
    The service will typically run on `http://localhost:8080`.

## 4. Setup Frontend (React)

The frontend provides the user interface for interacting with the backend services.

1.  Navigate to the `frontend` directory.
2.  Install dependencies:
    ```bash
    npm install # or yarn install
    ```
3.  Start the development server:
    ```bash
    npm start # or yarn start
    ```
    The React application will open in your browser, usually at `http://localhost:3000`.

## 5. Using the Application

*   **Register/Login**: (Future feature)
*   **Record Expenses**: Use the frontend UI to add new expenses, specifying amount, category, date, and description.
*   **View Analytics**: Navigate to the analytics section to see spending breakdowns and trends.
*   **Set Goals**: Create financial goals with target amounts and dates, and track your progress.
*   **Create Spending Plans**: Plan your monthly budget based on historical data and goals.

## 6. API Documentation

The FastAPI backend automatically generates OpenAPI documentation. Once the Python service is running, you can access it at:

*   **Swagger UI**: `http://localhost:8000/docs`
*   **ReDoc**: `http://localhost:8000/redoc`