# =============================================================================
# testdata.robot
# Test data for Policy Center Motor insurance automation.
#
# IMPORTANT FIXES APPLIED FROM REVIEWS:
# - Review #7: MOTOR_VEHICLE_DETAILS now uses ":-" as delimiter (not "\n")
#   because the testlabels() Java method splits on ":-", and the data format
#   "Registration number:-ABC-123" needs to split correctly.
# - Review #9: COVERAGE_PROPOSAL changed from "Basic" to "Comprehensive insurance"
#   as the correct value in the application.
# =============================================================================

*** Variables ***
# --- Environment ---
${PC_URL}                              https://toivo.tapio.fi
${PC_USERNAME}                         ${EMPTY}    # <-- UPDATE before running tests
${PC_PASSWORD}                         ${EMPTY}    # <-- UPDATE before running tests

# --- Account Data ---
${ACCOUNT_TYPE}                        Person
${INSURANCE_TYPE}                      Motor Insurance

# --- Policy Data ---
${POLICY_EFFECTIVE_DATE_OFFSET}        1
${INSURANCE_COMPANY}                   LocalTapiola

# --- Motor Vehicle Test Data ---
# FIX for Review #7: Use ":-" as delimiter since the testlabels keyword
# in GenericFunctions.java splits each line on ":-" :
#   String[] FieldsLabelAndData = SplitFieldsGroup[i].split(":-");
# The data format is:  FieldLabel:-FieldValue
${MOTOR_VEHICLE_REG_NUMBER}            ABC-123
${MOTOR_VEHICLE_DETAILS}               Registration number:-ABC-123
${RULE_NO}                             MotorVehicleRegNumber

# --- Vehicle Roles Data ---
${VEHICLE_ROLES_DETAILS}               Owner Name:-John Doe
${VEHICLE_OWNER_FIRST_NAME}            John
${VEHICLE_OWNER_LAST_NAME}             Doe

# --- Coverage Data ---
# FIX for Review #9: Changed from "Basic" to "Comprehensive insurance"
# Original: COVERAGE_PROPOSAL = "Basic"
# Correct value per application:
${COVERAGE_PROPOSAL}                   Comprehensive insurance

# --- Bonus ---
${BONUS_OPTION}                        No

# --- Quote Bind Data ---
${QUOTE_BIND_TYPE}                     Effective date

# --- Payment Data ---
${PAYMENT_PLAN}                        Yearly

# --- Test Case ID ---
${TESTCASE_ID}                         RBTES-TEST-001

# --- Registration Number keyword ---
# FIX for Review #8: Added keyword to enter registration number
# so that traffic details are loaded
${REGISTRATION_NUMBER_LABEL}           Registration number
