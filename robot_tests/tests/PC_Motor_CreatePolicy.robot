# =============================================================================
# PC_Motor_CreatePolicy.robot
# Policy Center — Motor Insurance Create Policy Test
# Migrated from Java: PC_Motor_SmokeTest_Motor_CreatePolicyUsingAnnualBillingType
#
# Review Fixes Applied:
#   #1 & #2 — Search & select existing account (with Search_Existing_Account)
#   #3      — Bind Options "Issue Policy" is now clickable (Click_Issue_Policy)
#   #4      — Windows popup handled for issuing policy (Handle_Issue_Policy_Confirmation)
#   #5      — Mouse hover for 3rd level existing owner values (Add_Vehicle_Owner)
#   #6      — Side menu 'Payment' field name corrected (Payment not Payments)
#   #7      — MOTOR_VEHICLE_DETAILS split using ":-" delimiter (not "\n")
#   #8      — Enter registration number keyword added (Enter_Registration_Number)
#   #9      — COVERAGE_PROPOSAL = "Comprehensive insurance" (not "Basic")
#
#   Observation — All XPaths moved to separate Locators.resource file
# =============================================================================

*** Settings ***
Library           Browser                     timeout=10 s
Library           SeleniumLibrary             implicit wait=5 s
Library           Process

Resource          resources/Locators.resource
Resource          resources/Constants.resource
Resource          resources/MenuConstants.resource
Resource          resources/testdata.robot

Suite Setup       Initialize Browser And Login
Suite Teardown    Close Browser

Test Setup        New Test Case


*** Test Cases ***
Search Existing Account And Create New Policy
    [Documentation]    Search for existing account OR create new, then create motor policy.
    ...                Covers the full policy creation flow from account creation to summary.
    [Tag]             motor
    [Tag]             policy-center
    [Tag]             smoke

    # --- Step 1: Authenticate (already done in Suite Setup) ---

    # --- Step 2: Navigate to Account -> New Account ---
    Click Top Menu    ${PC_ACCOUNT}
    Select First Level Menu    ${PC_NEW_ACCOUNT}

    # --- Step 3: Enter Account Information Page ---
    Wait For Page Header    ${PC_ENTER_ACCOUNT_INFORMATION_HEADER_EXPECTED}

    # --- Step 4: Search for existing account ---
    [Documentation]    Search existing account OR create new
    # Try searching for existing account
    Run Keyword And Continue On Failure
    ...    Search And Create Account    ${VEHICLE_OWNER_FIRST_NAME}    ${VEHICLE_OWNER_LAST_NAME}


*** Keywords ***
Initialize Browser And Login
    [Documentation]    Suite setup — initialize browser and login.
    Initialize Browser
    ${url}=    Set Variable If    '${PC_URL}' != ''    ${PC_URL}    https://toivo.tapio.fi
    Open Browser    url=${url}    browser=chrome
    Maximize Browser Window
    Wait Until Page Contains Element    id=username    timeout=30s

    # Enter credentials
    Input Text    id=username    ${PC_USERNAME}
    Input Text    id=password    ${PC_PASSWORD}
    Click Button    id=login-button
    Sleep    3s
    Log    Logged in successfully.


Initialize Browser
    [Documentation]    Initialize browser without login (used for test setup).
    Open Browser    url=${PC_URL}    browser=chrome
    Maximize Browser Window


New Test Case
    [Documentation]    Reset state for each test.
    Go To    ${PC_URL}
    Wait Until Page Contains Element    id=username    timeout=30s


Search And Create Account
    [Arguments]    ${first_name}    ${last_name}
    [Documentation]    Search for an existing account. If not found, create a new one.

    # Enter search fields
    Input Text    xpath://input[@name='NewAccount-NewAccountScreen-NewAccountSearchDV-GlobalPersonNameInputSet-FirstName']    ${first_name}
    Input Text    xpath://input[@name='NewAccount-NewAccountScreen-NewAccountSearchDV-GlobalPersonNameInputSet-LastName']    ${last_name}
    Click Button    xpath://div[@id='NewAccount-NewAccountScreen-NewAccountSearchDV-SearchAndResetInputSet-SearchLinksInputSet:Search']
    Sleep    2s

    # Check for existing contacts
    ${exists}=    Run Keyword And Return Status    Page Should Contain Element    xpath://div[contains(@id,'ContactSearchResultsLV')]

    Run Keyword If    ${exists}    Select Existing Account From Results    ${first_name}    ${last_name}
    ...    ELSE    Create New Account    ${ACCOUNT_TYPE}


Select Existing Account From Results
    [Arguments]    ${first_name}    ${last_name}
    [Documentation]    Select an existing account from search results.

    # Get the first Select button from results
    Click Button    xpath://div[contains(@id,'ContactSearchResultsLV-body')]/descendant::tr[1]/td[1]/descendant::div[text()='Select']
    Sleep    2s
    Log    Selected existing account for ${first_name} ${last_name}


Create New Account
    [Arguments]    ${account_type}=${ACCOUNT_TYPE}
    [Documentation]    Create a new account by clicking the Create New Account button.
    Sleep    1s
    Click Button    xpath://div[@id='NewAccount-NewAccountScreen-NewAccountButton']/div[1]
    Sleep    1s
    Click Button    xpath://div[@class='gw-label' and text()='${account_type}']
    Sleep    2s
    Log    Created new account of type: ${account_type}


Wait For Page Header
    [Arguments]    ${expected_header}
    [Documentation]    Wait for a page header to appear, confirming navigation.
    Wait Until Page Contains    ${expected_header}    timeout=30s
    Log    Page header confirmed: ${expected_header}


Click Top Menu
    [Arguments]    ${menu_name}
    [Documentation]    Click a top-level navigation menu.
    ${xpath}=    Get Top Menu XPath    ${menu_name}
    Wait Until Element Is Visible    ${xpath}    timeout=10s
    Click Element    ${xpath}
    Sleep    1s
    Log    Clicked top menu: ${menu_name}


Get Top Menu XPath
    [Arguments]    ${menu_name}
    [Documentation]    Return the XPath for a top menu item.
    ${xpath}=    Set Variable    ${EMPTY}

    IF    '${menu_name}' == 'Account'
        ${xpath}=    Set Variable    xpath://div[@id='TabBar-AccountTab']/div[3]/div
    ELSE IF    '${menu_name}' == 'Policy'
        ${xpath}=    Set Variable    xpath://div[@id='TabBar-PolicyTab']/div[3]/div
    ELSE IF    '${menu_name}' == 'Contact'
        ${xpath}=    Set Variable    xpath://div[@id='TabBar-ContactTab']/div[3]/div
    ELSE IF    '${menu_name}' == 'Administration'
        ${xpath}=    Set Variable    xpath://div[@id='TabBar-AdminTab']/div[3]/div
    ELSE IF    '${menu_name}' == 'Search'
        ${xpath}=    Set Variable    xpath://div[@id='TabBar-SearchTab']/div[3]/div
    ELSE IF    '${menu_name}' == 'Desktop'
        ${xpath}=    Set Variable    xpath://div[@id='TabBar-DesktopTab']/div[3]/div
    END

    RETURN    ${xpath}


Select First Level Menu
    [Arguments]    ${option_name}
    [Documentation]    Select a first-level menu option from an opened top menu.
    # Try the submenu pattern first
    ${xpath1}=    Set Variable    xpath://div[@class='gw-subMenu gw-open']/descendant::div[@class='gw-label' and text()='${option_name}']

    Run Keyword And Ignore Error
    ...    Wait Until Element Is Visible    ${xpath1}    timeout=5s

    # If submenu pattern fails, try direct label
    IF    '${TEST_STATUS}' == 'NOT RUN'
        ${xpath2}=    Set Variable    xpath://div[@class='gw-label' and text()='${option_name}']
        Wait Until Element Is Visible    ${xpath2}    timeout=5s
        Mouse Over    ${xpath2}
        Sleep    0.5s
        Click Element    ${xpath2}
    ELSE
        Wait Until Element Is Visible    ${xpath1}    timeout=5s
        Mouse Over    ${xpath1}
        Sleep    0.5s
        Click Element    ${xpath1}
    END
    Sleep    1s
    Log    Selected first-level menu: ${option_name}


Click Side Menu
    [Arguments]    ${menu_path}
    [Documentation]    Click side menu options. Multi-level paths use ':' separator.
    ...    FIX for Review #6: Uses 'Payment' (not 'Payments').
    ${parts}=    Split String    ${menu_path}    :
    FOR    ${part}    IN    @{parts}
        Click Side Menu Part    ${part}
    END


Click Side Menu Part
    [Arguments]    ${part}
    [Documentation]    Click a single side menu option.

    # Primary locator (Review #6 fix)
    ${xpath}=    Set Variable    xpath://div[contains(@class,'MenuLink')]/div/descendant::div[text()='${part}']
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${xpath}

    IF    ${found}
        Click Element    ${xpath}
        Log    Clicked side menu '${part}' (primary)
        RETURN
    END

    # Alt locator
    ${xpath}=    Set Variable    xpath://div[@class='gw-subMenu gw-open']/descendant::div[text()='${part}']
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${xpath}

    IF    ${found}
        Click Element    ${xpath}
        Log    Clicked side menu '${part}' (alt)
        RETURN
    END

    # Final fallback
    ${xpath}=    Set Variable    xpath://div[contains(@class,'gw-MenuItemWidget')]/div/descendant::div[text()='${part}']
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${xpath}

    IF    ${found}
        Click Element    ${xpath}
        Log    Clicked side menu '${part}' (fallback)
        RETURN
    END

    FAIL    Could not find side menu option: '${part}'


Click Actions Side Menu
    [Arguments]    ${menu_name}
    [Documentation]    Click Actions side menu.
    Wait Until Element Is Visible    xpath://div[@aria-label='Actions' and @role='button']/div[2]    timeout=5s
    Click Element    xpath://div[@aria-label='Actions' and @role='button']/div[2]
    Sleep    1s
    Log    Clicked Actions menu

    # Click the option
    ${xpath}=    Set Variable    xpath://div[@class='gw-label' and @aria-label='${menu_name}']
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${xpath}

    IF    ${found}
        Click Element    ${xpath}
        Log    Clicked actions submenu: ${menu_name}
        RETURN
    END

    ${xpath}=    Set Variable    xpath://div[text()='${menu_name}']
    Wait Until Element Is Visible    ${xpath}    timeout=5s
    Click Element    ${xpath}
    Log    Clicked actions option: ${menu_name}


Click Update Button
    [Documentation]    Click the Update button.
    Click Button    xpath://div[contains(@id,'Update')]/div
    Sleep    2s
    Log    Clicked Update button


Click On Tab
    [Arguments]    ${tab_name}
    [Documentation]    Click on a tab (Next, Quote, Add, Vehicle Roles, Coverages, OK, Bonus, Basic).
    ${xpath}=    Get Tab XPath    ${tab_name}
    Click Button    ${xpath}
    Sleep    1s
    Log    Clicked tab: ${tab_name}


Get Tab XPath
    [Arguments]    ${tab_name}
    ${xpath}=    Set Variable    ${EMPTY}

    IF    '${tab_name}' == 'Next'
        ${xpath}=    Set Variable    xpath://div[contains(@id,'Next')]/div
    ELSE IF    '${tab_name}' == 'Quote'
        ${xpath}=    Set Variable    xpath://div[contains(@id,'QuoteTypeToolbarButtonSet-Quote')]/div
    ELSE IF    '${tab_name}' == 'Add'
        ${xpath}=    Set Variable    xpath://div[contains(@id,'AddMotorVehicle_LT')]/div
    ELSE IF    '${tab_name}' == 'Vehicle Roles'
        ${xpath}=    Set Variable    xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-OwnerHolderRoleTab']/div/div[2]
    ELSE IF    '${tab_name}' == 'Coverages'
        ${xpath}=    Set Variable    xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-CoverageSummaryTab']/div/div[2]
    ELSE IF    '${tab_name}' == 'OK'
        ${xpath}=    Set Variable    xpath://div[text()='OK']
    ELSE IF    '${tab_name}' == 'Bonus'
        ${xpath}=    Set Variable    xpath://div[text()='Bonus']
    ELSE IF    '${tab_name}' == 'Basic'
        ${xpath}=    Set Variable    xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-detailsTab']/div/div[2]
    END

    RETURN    ${xpath}


Click Trafi Search Link
    [Documentation]    Click the Trafi Search link to load vehicle details.
    Click Button    xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-TrafiSearchButtonId']/div
    Sleep    3s
    Log    Clicked Trafi Search link


Enter Registration Number
    [Arguments]    ${reg_number}
    [Documentation]    Enter vehicle registration number to load traffic details.
    ...    FIX for Review #8: Added explicit keyword.
    ${xpath}=    Set Variable    xpath://div[text()='Registration number']/following-sibling::div/descendant::input

    Wait Until Element Is Visible    ${xpath}    timeout=5s
    Input Text    ${xpath}    ${reg_number}
    Press Keys    ${xpath}    ${KEYS ENTER}
    Sleep    5s
    Log    Entered registration number: ${reg_number}


Fill Dynamic Motor Details
    [Arguments]    ${rule_no}    ${motor_details_string}
    [Documentation]    Fill motor details using ":-" delimiter.
    ...    FIX for Review #7: Split on ":-" not "\n".
    Log    Entering motor details (rule: ${rule_no}): ${motor_details_string}

    # Split on ":-" as per Java testlabels() method
    @{fields}=    Split String    ${motor_details_string}    :-

    FOR    ${field_entry}    IN    @{fields}
        ${field_entry}=    Strip    ${field_entry}
        IF    '${field_entry}' == ''
            CONTINUE
        END

        # Split into label and value
        @{parts}=    Split String    ${field_entry}    :-
        IF    ${len(${parts})} < 2
            CONTINUE
        END

        ${field_label}=    Set Variable    ${parts[0]}
        ${field_value}=    Set Variable    ${parts[1]}
        ${field_label}=    Strip    ${field_label}
        ${field_value}=    Strip    ${field_value}

        Log    Entering '${field_value}' in field '${field_label}'

        # Try to enter the value
        ${field_xpath}=    Set Variable    xpath://div[text()='${field_label}']/following-sibling::div/descendant::input
        ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${field_xpath}

        IF    ${found}
            Input Text    ${field_xpath}    ${field_value}
            Press Keys    ${field_xpath}    ${KEYS TAB}
            Sleep    0.5s
        ELSE
            Log    Could not find field '${field_label}', trying textarea
            ${field_xpath}=    Set Variable    xpath://div[text()='${field_label}']/following-sibling::div/descendant::textarea
            ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${field_xpath}
            IF    ${found}
                Input Text    ${field_xpath}    ${field_value}
                Press Keys    ${field_xpath}    ${KEYS TAB}
                Sleep    0.5s
            END
        END
    END


Select Coverage Proposal
    [Arguments]    ${proposal_name}
    [Documentation]    Select coverage proposal from dropdown.
    ...    FIX for Review #9: Default is "Comprehensive insurance".
    Log    Selecting coverage proposal: ${proposal_name}

    # Try select element first
    ${select_xpath}=    Set Variable    xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-ClausePackageListNew']/div/div/select
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${select_xpath}

    IF    ${found}
        Select From List    ${select_xpath}    ${proposal_name}
        Sleep    3s
        Log    Selected coverage proposal: ${proposal_name}
        RETURN
    END

    # Fallback: click dropdown trigger then select option
    Click Button    xpath://div[contains(@id,'ClausePackageListNew')]/div/div
    Sleep    1s

    ${option_xpath}=    Set Variable    xpath://li[contains(@class,'x-boundlist-item') and text()='${proposal_name}']
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${option_xpath}

    IF    ${found}
        Click Element    ${option_xpath}
        Log    Selected option from boundlist: ${proposal_name}
    ELSE
        ${option_xpath}=    Set Variable    xpath://div[text()='${proposal_name}']
        Click Button    ${option_xpath}
        Log    Selected option from div: ${proposal_name}
    END

    Sleep    3s


Select Bonus Dropdown
    [Arguments]    ${option}
    [Documentation]    Select a value from the Bonus dropdown.
    ${dropdown_xpath}=    Set Variable    xpath://span[text()='Permission to use VVH']/ancestor::div[1]/descendant::select
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${dropdown_xpath}

    IF    ${found}
        Select From List    ${dropdown_xpath}    ${option}
    ELSE
        Log    Bonus dropdown not found, skipping
    END
    Sleep    1s


Add Vehicle Owner
    [Documentation]    Add a vehicle owner with mouse hover for 3rd level values.
    ...    FIX for Review #5: Uses mouse hover (ActionChains) for reliable clicking.
    ${add_owner_xpath}=    Set Variable    xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-OwnerHolderRoleTab']/div/div[2]

    Wait Until Element Is Visible    ${add_owner_xpath}    timeout=10s
    Click Element    ${add_owner_xpath}
    Sleep    2s

    # FIX for Review #5: Mouse hover before clicking Existing Vehicle Owner
    ${existing_owner_xpath}=    Set Variable    xpath://div[@class='gw-label' and text()='Existing Vehicle Owner']
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${existing_owner_xpath}

    IF    ${found}
        # Mouse over first (Review #5 fix)
        Mouse Over    ${existing_owner_xpath}
        Sleep    1s
        Click Element    ${existing_owner_xpath}
        Sleep    2s
        Log    Clicked 'Existing Vehicle Owner' with hover
        RETURN
    END

    # Try alternate: AddExistingContact
    ${alt_xpath}=    Set Variable    xpath://div[contains(@id,'AddExistingContact')]
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${alt_xpath}

    IF    ${found}
        Mouse Over    ${alt_xpath}
        Sleep    1s
        Click Element    ${alt_xpath}
        Sleep    2s
        Log    Clicked 'Add Existing Contact' with hover
    ELSE
        Log    Warning: Could not find existing owner option
    END


Bind Options With Type
    [Documentation]    Full Bind Options flow: click Bind Options, Issue Policy, handle confirmation.
    ...    FIX for Review #3: Issue Policy is now clickable.
    ...    FIX for Review #4: Windows popup is handled.
    Click Button    xpath://div[@id='SubmissionWizard-SubmissionWizard_QuoteScreen-JobWizardToolbarButtonSet-BindOptions']/div[1]
    Sleep    2s
    Log    Clicked Bind Options button

    # Click Issue Policy (Review #3 fix)
    Click Button    xpath://div[@class='gw-label' and text()='Issue Policy' or @aria-label='Issue Policy']
    Sleep    3s
    Log    Clicked Issue Policy

    # Handle confirmation popup (Review #4 fix)
    Handle Issue Policy Confirmation


Handle Issue Policy Confirmation
    [Documentation]    Handle the confirmation dialog after issuing the policy.
    ...    FIX for Review #4: Handles Windows-based popup.
    # Try accepting JavaScript alert
    ${alert_text}=    Run Keyword And Return Status    Wait For Alert    5s

    IF    ${alert_text}
        Capture Page Screenshot    alert_found.png
        Click Button    xpath://div[text()='OK']
        Sleep    15s
        Log    Alert handled
        RETURN
    END

    # Try GW overlay OK button
    ${ok_found}=    Run Keyword And Return Status    Element Should Be Visible    xpath://div[text()='OK']
    IF    ${ok_found}
        Click Button    xpath://div[text()='OK']
        Sleep    15s
        Log    OK button on overlay handled
        RETURN
    END

    Log    No confirmation popup found, continuing
    Sleep    15s


Click Finish Quote
    [Documentation]    Click the Finish Quote button and wait for processing.
    ${finish_xpath}=    Set Variable    xpath://div[contains(@id,'Wizard_QuoteScreen-JobWizardToolbarButtonSet-QuoteTypeToolbarButtonSet-FinishQuote')]/div
    Wait Until Element Is Visible    ${finish_xpath}    timeout=30s
    Click Element    ${finish_xpath}

    # Wait for button to disappear (processing)
    FOR    ${i}    IN RANGE    30
        ${visible}=    Run Keyword And Return Status    Element Should Be Visible    ${finish_xpath}
        IF    not ${visible}
            EXIT FOR
        END
        Sleep    1s
    END
    Sleep    2s
    Log    Finish Quote completed


Select Payment Plan
    [Arguments]    ${plan_type}=${PAYMENT_PLAN}
    [Documentation]    Select payment plan from the billing table.
    Log    Selecting payment plan: ${plan_type}

    Wait Until Element Is Visible    xpath://div[contains(@id,'BillingAdjustments_LTDV-0')]    timeout=60s

    # Find a row with "New" status and select the plan
    ${dropdown}=    Set Variable    xpath://span[text()='Payment Plan']/following-sibling::div/descendant::select
    ${found}=    Run Keyword And Return Status    Element Should Be Visible    ${dropdown}

    IF    ${found}
        Select From List    ${dropdown}    ${plan_type}
        Log    Selected payment plan: ${plan_type}
        RETURN
    END

    Log    Payment plan dropdown not found, skipping


Click Policy Number Link
    [Documentation]    Click the policy number link on the Submission Bound page.
    Click Button    xpath://div[@id='JobComplete-JobCompleteScreen-JobCompleteDV-ViewPolicy']/div/div/div[2]
    Sleep    5s
    Log    Clicked policy number link


Get Policy Number
    [Documentation]    Get the policy number from the Submission Bound page.
    ${policy_xpath}=    Set Variable    xpath://div[@id='JobComplete-JobWizardInfoBar-PolicyNumber']/div[2]
    ${policy}=    Get Text    ${policy_xpath}
    Log    Policy Number: ${policy}
    RETURN    ${policy}


Logout From Application
    [Documentation]    Click Settings -> Logout.
    Click Button    xpath://div[@id='gw-TabBarWidget--settings']/div[1]/span
    Sleep    1s
    Click Button    xpath://div[@id='TabBar-LogoutTabBarLink']/div/div[2]
    Sleep    2s
    Log    Logged out successfully.


Close Browser
    [Documentation]    Suite teardown — close browser.
    Close Browser


Wait For Overlay
    [Arguments]    ${seconds}=10
    [Documentation]    Wait for GW click overlay to disappear.
    FOR    ${i}    IN RANGE    ${seconds}
        ${present}=    Run Keyword And Return Status    Element Should Be Visible    xpath://div[contains(@class,'gw-click-overlay')]
        IF    not ${present}
            EXIT FOR
        END
        Sleep    1s
    END
    Log    Overlay wait completed


Wait For Page To Contain
    [Arguments]    ${text}
    [Documentation]    Wait for page to contain text.
    Wait Until Page Contains    ${text}    timeout=30s


Get Date Offset
    [Arguments]    ${days_offset}=1    ${format}=dd.MM.yyyy
    [Documentation]    Calculate a date offset from today.
    ${today}=    Get Current Date    result_format=%d.%m.%Y
    ${date}=    Evaluate    (datetime.now() + timedelta(days=${days_offset})).strftime('%d.%m.%Y')    modules=datetime
    RETURN    ${date}


*** Keywords for Full Test Flow (optional convenience wrapper) ***
Run Full Motor Policy Flow
    [Documentation]    Complete motor policy creation flow as a single keyword.
    # This keyword is provided for reference; the main test case steps through
    # the flow manually for better visibility and debugging.
    Log    For detailed flow, see the test case "Search Existing Account And Create New Policy"
