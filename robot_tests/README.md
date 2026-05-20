# Policy Center — Motor Insurance Robot Framework Automation

## Overview

This is a Robot Framework automation suite migrated from the original Java/Selenium
codebase (`PC_Motor_SmokeTest_Motor_CreatePolicyUsingAnnualBillingType.java`).

It automates the full motor insurance policy creation flow in Guidewire Policy Center:
1. Login to Policy Center
2. Search for or create an account
3. Create a new motor insurance submission
4. Enter motor vehicle details (via Trafi search)
5. Add vehicle owner
6. Select coverage proposal
7. Go through Risk Analysis, Policy Review, and Quote
8. Bind the policy and issue it
9. Set payment plan
10. Navigate to Summary page
11. Logout

## Prerequisites

### Python Environment

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # Linux/Mac
# or
venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt
```

### Required Packages

```bash
pip install robotframework
pip install robotframework-seleniumlibrary
pip install robotframework-browser
rfbrowser init
```

### Browser

Google Chrome must be installed. The chromedriver will be resolved automatically
via webdriver-manager, or you can place `chromedriver` in the `config/` directory.

### Configuration — Update Before Running

**IMPORTANT:** You must update the credentials in `environments.py` (or set environment variables):

```python
# environments.py
PC_URL = "https://toivo.tapio.fi"
PC_USERNAME = "your_username"   # <-- UPDATE
PC_PASSWORD = "your_password"   # <-- UPDATE
```

Or set as environment variables:
```bash
export PC_URL="https://toivo.tapio.fi"
export PC_USERNAME="your_username"
export PC_PASSWORD="your_password"
```

## Project Structure

```
robot_tests/
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── settings.cfg                       # Robot Framework settings
├── environments.py                    # Environment config (URL, credentials)
├── resources/
│   ├── Locators.resource              # ALL XPaths (centralized — no hardcoding)
│   ├── Constants.resource             # Constants from PC_CONSTANTS.java
│   ├── MenuConstants.resource         # Menu constants from PC_MENU_CONSTANTS.java
│   └── testdata.robot                 # Test data (with review fixes)
├── tests/
│   └── PC_Motor_CreatePolicy.robot    # Main test case
├── custom_lib/
│   └── PolicyCenterKeywords.py        # Custom Python keyword library
└── reports/                           # Test reports output
```

## Running Tests

### Run All Tests

```bash
cd robot_tests
robot tests/
```

### Run with Specific Tags

```bash
robot --tag motor tests/
robot --tag smoke tests/
```

### Run a Specific Test

```bash
robot --test "Search Existing Account And Create New Policy" tests/
```

### Generate Reports

Reports are auto-generated in the `reports/` directory:
- `report.html` — HTML report
- `log.html` — Detailed log
- `output.xml` — Robot Framework XML output

```bash
robot --outputdir reports tests/
```

### Headless Mode

To run in headless mode, set the environment variable:
```bash
export HEADLESS=1
```

## Review Fixes Applied

| Review # | Issue | Fix Applied |
|----------|-------|-------------|
| Setup 1 | Required libraries | `requirements.txt` with all packages |
| Setup 2 | URL/credentials | `environments.py` — update before running |
| Code 1 | Not selecting existing account | `Search_Existing_Account()` keyword added |
| Code 2 | No keyword to select existing account | `Search And Create Account` flow with selection |
| Code 3 | "Issue Policy" not clicking | Dedicated `Click_Issue_Policy()` keyword |
| Code 4 | No Windows popup handling | `Handle_Issue_Policy_Confirmation()` keyword |
| Code 5 | Existing owner 3rd level not clicking | Mouse hover before click in `Add_Vehicle_Owner()` |
| Code 6 | Payment field name wrong | Uses `'Payment'` not `'Payments'` in side menu |
| Code 7 | MOTOR_VEHICLE_DETAILS split wrong | Splits on `:-` not `\n` in `Fill_Motor_Details()` |
| Code 8 | No registration number keyword | `Enter_Registration_Number()` keyword added |
| Code 9 | Coverage Proposal wrong value | Changed to `"Comprehensive insurance"` |
| Obs. | Hardcoded XPaths in keywords | All XPaths moved to `Locators.resource` |

## Migration Notes

### From Java to Robot Framework

| Java Concept | Robot Framework Equivalent |
|---|---|
| Page Factory @FindBy | Locators.resource variables |
| Page Object classes | Robot Framework *** Keywords *** |
| GenericFunctions.java | custom_lib/PolicyCenterKeywords.py |
| CONSTANTS.java | Constants.resource + testdata.robot |
| PC_MENU_CONSTANTS.java | MenuConstants.resource |
| TestNG @Test | Robot Framework *** Test Cases *** |
| ExtentReports | Robot Framework built-in HTML reports |
| DataProvider | Robot Framework variables |

### Locator Strategy

All XPaths have been extracted from the original Java `@FindBy` annotations
and centralized in `resources/Locators.resource`. This follows best practices
for long-term maintainability. No XPath is hardcoded inside keyword definitions.

### Test Data Format

The `Fill_Motor_Details` keyword uses the `"FieldName:-FieldValue"` format
(mirroring the Java `testlabels()` method split pattern), not newline-separated.

## Troubleshooting

1. **Browser not opening**: Ensure Chrome is installed and `chromedriver` is
   available. Run `webdriver-manager install chrome` to download the driver.

2. **Login failing**: Verify credentials in `environments.py` are correct.

3. **Element not found**: Check browser network/devtools for the correct XPath.
   The Locators.resource file has multiple fallback locators per element.

4. **rfbrowser init fails**: Ensure Node.js is installed. Run `npm install -g @robotframework-browser`.

5. **Timeouts**: Increase `timeout` in `settings.cfg` or add `Sleep` keywords
   between slow steps.
