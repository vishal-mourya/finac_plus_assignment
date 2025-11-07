# Test Automation Project

This project contains UI and API automation tests using Python.

## Project Structure

```
├── bookstore_test.py       # UI automation for DemoQA bookstore
├── api_test.py            # API automation for ReqRes/JSONPlaceholder
├── config.ini             # User credentials (create from template)
├── config_template.ini    # Template for credentials
├── requirements.txt       # Python dependencies
└── book_details.txt       # Output file (generated after UI test)
```

## Setup

1. **Install dependencies:**
```bash
pip install -r requirements.txt
playwright install chromium
```

2. **Configure credentials (for UI test only):**
```bash
cp config_template.ini config.ini
# Edit config.ini and add your DemoQA credentials
```

## Running Tests

### UI Test (DemoQA Bookstore)
```bash
python3 bookstore_test.py
```

**What it does:**
- Navigates to https://demoqa.com/
- Logs in with configured credentials
- Validates username and logout button
- Navigates to Book Store via left pane menu
- Searches for "Learning JavaScript Design Patterns"
- Validates search results
- Extracts book details (Title, Author, Publisher) to `book_details.txt`
- Logs out

### API Test (ReqRes / JSONPlaceholder)
```bash
python3 api_test.py
```

**What it does:**
- Creates a new user and validates HTTP status code (201)
- Stores the user ID
- Gets user details and validates the response
- Updates user's name and validates the change

**Note:** Script automatically falls back to JSONPlaceholder API if ReqRes is blocked by network.

## Technologies Used

- **Python 3.9+**
- **Playwright** - Browser automation for UI tests
- **Requests** - HTTP library for API tests

## Test Output

- **UI Test:** Creates `book_details.txt` with book information
- **API Test:** Displays all API responses and validations in console

## Requirements

- Python 3.9 or higher
- Internet connection
- DemoQA account (for UI test - register at https://demoqa.com/)

