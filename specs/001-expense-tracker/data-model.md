# Data Model: Expense Tracker with Analytics and Goal Setting

## Entities

### Expense

Represents a single financial outlay.

*   **Attributes**:
    *   `id`: Unique identifier (Primary Key)
    *   `amount`: Numeric value of the expense (e.g., decimal, float)
    *   `category_id`: Foreign Key referencing `Category.id`
    *   `date`: Date of the expense
    *   `description`: Optional text description
    *   `user_id`: Foreign Key referencing `User.id` (assuming user authentication)
    *   `currency`: Currency code (e.g., USD, EUR)

*   **Relationships**:
    *   Many-to-One with `Category`
    *   Many-to-One with `User`

*   **Validation Rules**:
    *   `amount` MUST be a positive number.
    *   `category_id` MUST reference an existing category.
    *   `date` MUST be a valid date.

### Category

A classification for expenses.

*   **Attributes**:
    *   `id`: Unique identifier (Primary Key)
    *   `name`: Name of the category (e.g., "Food", "Transport")
    *   `user_id`: Foreign Key referencing `User.id` (for user-defined categories, can be NULL for predefined)

*   **Relationships**:
    *   One-to-Many with `Expense`
    *   Many-to-One with `User` (optional)

*   **Validation Rules**:
    *   `name` MUST be unique (per user for user-defined, globally for predefined).

### Financial Goal

A target for saving money.

*   **Attributes**:
    *   `id`: Unique identifier (Primary Key)
    *   `name`: Name of the goal (e.g., "New Car")
    *   `target_amount`: The total amount to save
    *   `current_saved_amount`: The current amount saved towards the goal
    *   `target_date`: The date by which the goal should be achieved
    *   `user_id`: Foreign Key referencing `User.id`

*   **Relationships**:
    *   Many-to-One with `User`

*   **Validation Rules**:
    *   `target_amount` MUST be a positive number.
    *   `current_saved_amount` MUST be non-negative and less than or equal to `target_amount`.
    *   `target_date` MUST be a future date.

### Spending Plan/Budget

A monthly allocation of funds.

*   **Attributes**:
    *   `id`: Unique identifier (Primary Key)
    *   `month`: Month for the plan (e.g., 1-12)
    *   `year`: Year for the plan
    *   `user_id`: Foreign Key referencing `User.id`
    *   `category_budgets`: A JSONB or separate table storing category-wise allocated amounts (e.g., `[{category_id: 1, allocated_amount: 500}, ...]`)

*   **Relationships**:
    *   Many-to-One with `User`

*   **Validation Rules**:
    *   `month` MUST be between 1 and 12.
    *   `year` MUST be a valid year.
    *   A user can only have one spending plan per month/year combination.

### User (Implicit)

Represents an authenticated user of the application.

*   **Attributes**:
    *   `id`: Unique identifier (Primary Key)
    *   `username`: Unique username
    *   `email`: User's email address
    *   `password_hash`: Hashed password
    *   `default_currency`: User's preferred currency

*   **Relationships**:
    *   One-to-Many with `Expense`
    *   One-to-Many with `Category` (optional, for user-defined categories)
    *   One-to-Many with `Financial Goal`
    *   One-to-Many with `Spending Plan/Budget`

*   **Validation Rules**:
    *   `username` and `email` MUST be unique.
    *   `password_hash` MUST be present.