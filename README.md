# Personal_Expense_tracker
personal_expense_tracker 

A web-based expense management application developed using Python and Streamlit. The application provides a structured interface for recording, managing, reviewing, and analyzing personal expenses.

## 1. Project Overview

The Personal Expense Tracker is designed to simplify personal expense management by providing an organized platform for maintaining financial records.

The application enables users to record daily expenses, categorize transactions, review expense history, and monitor total expenditure through an interactive dashboard.

It uses Pandas for data manipulation and CSV files for local data storage.

## 2. Live Application

**Application URL:** [Access Personal Expense Tracker](https://personalexpensetracker-5dm8nygs6ndfugknjqyogd.streamlit.app/)

## 3. Key Features

- **Expense Recording:** Allows users to record expenses by entering the date, category, amount, and description.
- **Expense Management:** Supports the management of recorded expense entries.
- **Expense Categorization:** Organizes transactions according to their respective categories.
- **Expense Overview:** Displays recorded expenses in a structured format.
- **Expenditure Calculation:** Calculates total expenditure based on available records.
- **Data Visualization:** Provides visual representations of expense information.
- **CSV-Based Storage:** Maintains expense records using CSV files.
- **Record Identification:** Assigns unique identifiers to individual expense records.

## 4. Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Streamlit | Web application interface |
| Pandas | Data manipulation and processing |
| Matplotlib | Data visualization |
| CSV | Local data storage |
| Git | Version control |
| GitHub | Source code management and hosting |
| Streamlit Community Cloud | Application deployment |

## 5. Project Architecture

The application follows a modular structure to separate interface development, business logic, data management, and visualization responsibilities.

### Project Directory Structure

```text
Personal_Expense_tracker/
│
├── data/
│   └── expenses.csv
│
├── src/
│   ├── __init__.py
│   ├── expense_manager.py
│   ├── data_manager.py
│   └── visualizations.py
│
├── tests/
│   └── test_expense_manager.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Module Description

| File | Description |
|---|---|
| `app.py` | Implements the main application interface using Streamlit. |
| `expense_manager.py` | Handles expense-related operations, including adding and deleting records. |
| `data_manager.py` | Manages CSV data loading and storage operations. |
| `visualizations.py` | Contains functionality for expense data visualization. |
| `test_expense_manager.py` | Contains tests for expense management functionality. |

## 6. Application Workflow

The application follows a structured data processing workflow:

1. The user interacts with the application through the Streamlit interface.
2. Expense information is collected through the input form.
3. The expense management module processes the submitted information.
4. The data management module handles data retrieval and storage.
5. Pandas processes the expense records.
6. The records are stored in a CSV file.
7. The application retrieves the stored information to display expense summaries and visualizations.

## 7. Data Management

The application uses CSV (Comma-Separated Values) files as its local data storage mechanism.

**Storage location:**

```text
data/expenses.csv
```

The data file maintains the following information:

- Expense ID
- Date
- Category
- Amount
- Description

Pandas is used to read, manipulate, and update the stored records.

**Storage consideration:** The local CSV implementation is intended for demonstration and local application use. Streamlit Community Cloud does not guarantee persistent local file storage across application restarts or redeployments.

## 8. Installation and Configuration

Follow the instructions below to configure and execute the application locally.

### Prerequisites

- Python installed on the system.
- Git installed on the system.
- Visual Studio Code or another Python-compatible editor.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd Personal_Expense_tracker
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Execute the Application

```bash
python -m streamlit run app.py
```

The application will be accessible through the following local address:

```text
http://localhost:8501
```

## 9. Dependencies

The application requires the following Python libraries:

```text
streamlit
pandas
matplotlib
```

These dependencies are specified in `requirements.txt` and can be installed using:

```bash
pip install -r requirements.txt
```

## 10. Testing

The project includes a dedicated testing directory for validating expense management functionality.

**Test directory:**

```text
tests/
```

To execute the tests, install pytest if it is not already available:

```bash
pip install pytest
```

Then execute:

```bash
python -m pytest
```

## 11. Deployment

The application is deployed through Streamlit Community Cloud and connected to its GitHub repository.

The deployment process involves:

1. Hosting the