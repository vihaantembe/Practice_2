# Expense Tracker Java Service

This directory contains the Spring Boot Java service for the Expense Tracker application. This service can be used for specific complex financial calculations or integrations, complementing the Python API.

## Setup

1.  **Ensure Java 17+ and Maven are installed.**
2.  **Configure database connection**:
    Edit `src/main/resources/application.properties` with your PostgreSQL database details.
3.  **Build the application**:
    ```bash
    mvn clean install
    ```
4.  **Run the application**:
    ```bash
    mvn spring-boot:run
    ```

The service will typically run on `http://localhost:8080`.