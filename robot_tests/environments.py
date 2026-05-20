"""
environments.py
Environment configuration for Policy Center Robot Framework tests.

IMPORTANT: Update the following values before running tests:
  - PC_URL: Application URL
  - PC_USERNAME: Login username
  - PC_PASSWORD: Login password
"""

# =============================================================================
# Environment Configuration
# =============================================================================

# Application URL — UPDATE this before running tests
PC_URL = "https://toivo.tapio.fi"

# Login credentials — UPDATE these before running tests
PC_USERNAME = ""    # TODO: Set your username here
PC_PASSWORD = ""    # TODO: Set your password here

# Browser settings
BROWSER = "chrome"
HEADLESS = False

# Wait times (seconds)
IMPLICIT_WAIT = 5
EXPLICIT_WAIT = 30
DEFAULT_SLEEP = 1

# Test data defaults
INSURANCE_COMPANY = "LocalTapiola"
ACCOUNT_TYPE = "Person"
COVERAGE_PROPOSAL = "Comprehensive insurance"  # Fixed per Review #9
QUOTE_BIND_TYPE = "Effective date"
PAYMENT_PLAN = "Yearly"
BONUS_OPTION = "No"

# Motor test data
MOTOR_VEHICLE_REG_NUMBER = "ABC-123"
MOTOR_VEHICLE_DETAILS = "Registration number:-ABC-123"  # Fixed per Review #7

# Report output
REPORT_DIR = "reports"
