# =============================================================================
# Locators.resource
# Centralized locator file for all XPaths used in Policy Center automation.
# This replaces hardcoding XPaths directly into keywords/test steps.
# All locators are derived from the original Java PageFactory @FindBy annotations.
# =============================================================================

# ---------- Header Locators ----------
${PC_MY_ACTIVITIES_HEADER}           My Activities
${PC_ENTER_ACCOUNT_INFORMATION_HEADER}    Enter Account Information
${PC_CREATE_ACCOUNT_HEADER}           Create account
${PC_ACCOUNT_FILE_SUMMARY_HEADER}     Account File Summary
${PC_NEW_SUBMISSIONS_HEADER}          New Submissions
${PC_POLICY_INFO_HEADER}              Policy Info
${PC_COVERABLES_OF_POLICY_MOTOR}      Coverables of Policy
${PC_RISK_ANALYSIS_HEADER}            Risk Analysis
${PC_POLICY_REVIEW_HEADER}            Policy Review
${PC_QUOTE_HEADER}                    Quote
${PC_BOUND_SUBMISSION_HEADER}         Submission Bound
${PC_SUMMARY_HEADER}                  Summary
${PC_PAYMENT_HEADER}                  Payment
${PC_DUPLICATE_CONTACTS_FOUND}        Potential duplicate contacts found.
${PC_NO_DUPLICATE_CONTACTS_FOUND}     No potential duplicate contacts found.

# ---------- Top Menu Locators ----------
${PC_ACCOUNT_TOP_MENU}               xpath://div[@id='TabBar-AccountTab']/div[3]/div
${PC_POLICY_TOP_MENU}                xpath://div[@id='TabBar-PolicyTab']/div[3]/div
${PC_CONTACT_TOP_MENU}               xpath://div[@id='TabBar-ContactTab']/div[3]/div
${PC_ADMINISTRATION_TOP_MENU}        xpath://div[@id='TabBar-AdminTab']/div[3]/div
${PC_SEARCH_TOP_MENU}                xpath://div[@id='TabBar-SearchTab']/div[3]/div
${PC_DESKTOP_TOP_MENU}               xpath://div[@id='TabBar-DesktopTab']/div[3]/div
${PC_SETTINGS_LOGO}                  xpath://div[@id='gw-TabBarWidget--settings']/div[1]/span
${PC_LOGOUT_BUTTON}                  xpath://div[@id='TabBar-LogoutTabBarLink']/div/div[2]

# ---------- First Level Menu Options ----------
${PC_MENU_OPTION_PART}               xpath://div[@class='gw-label' and text()='{}']

# ---------- Account Creation / Enter Account Information ----------
${PC_FIRST_NAME_TEXTBOX}             xpath://input[@name='NewAccount-NewAccountScreen-NewAccountSearchDV-GlobalPersonNameInputSet-FirstName']
${PC_LAST_NAME_TEXTBOX}              xpath://input[@name='NewAccount-NewAccountScreen-NewAccountSearchDV-GlobalPersonNameInputSet-LastName']
${PC_SEARCH_BUTTON}                  xpath://div[@id='NewAccount-NewAccountScreen-NewAccountSearchDV-SearchAndResetInputSet-SearchLinksInputSet-Search']
${PC_CREATE_NEW_ACCOUNT_BUTTON}      xpath://div[@id='NewAccount-NewAccountScreen-NewAccountButton']/div[1]
${PC_COMPANY_NAME_TEXTBOX}           xpath://span[text()='Company name']/../following-sibling::div/descendant::input[1]
${PC_TYPE_DROPDOWN}                  xpath://div[text()='Type']/following-sibling::div[1]/descendant::select
${PC_EID_FIELD}                      xpath://div[text()='EID']/following-sibling::div[1]/descendant::input
${PC_ADDRESSBOOK_SEARCH_BUTTON}      xpath://div[contains(@id,'SearchLinksInputSet-Search')]
${PC_CONTACT_SEARCH_RESULTS}         xpath://div[contains(@id,'ContactSearchResultsLV')]/descendant::tr
${PC_SELECT_BUTTON}                  xpath://div[contains(@id,'ContactSearchResultsLV')]/descendant::tr[${index}]/td[1]/descendant::div[text()='Select']
${PC_ACCOUNT_TYPE_MENU}              xpath://div[@class='gw-label' and text()='{}']

# ---------- Address Book Search Results ----------
${PC_CONTACT_SEARCH_TABLE}           xpath://div[contains(@id,'ContactSearchResultsLV-body')]/descendant::tr
${PC_EID_IN_CONTACT_ROW}             xpath://div[contains(@id,'ContactSearchResultsLV-body')]/descendant::tr[${index}]/td[3]/descendant::div[4]
${PC_SELECT_IN_CONTACT_ROW}          xpath://div[contains(@id,'ContactSearchResultsLV-body')]/descendant::tr[${index}]/td[1]/descendant::div[text()='Select']

# ---------- Account File Summary / Side Menu ----------
${PC_SIDE_ACTIONS_MENU}              xpath://a[contains(@id, 'MenuActions')]
${PC_SIDE_ACTIONS_MENU_GW}           xpath://div[@aria-label='Actions' and @role='button']/div[2]
${PC_SIDE_MENU_NEW_SUBMISSION}       xpath://div[@class='gw-label' and @aria-label='{}']
${PC_SIDE_MENU_COMMON_PART}          xpath://div[contains(@class,'gw-MenuItemWidget')]/div/descendant::div[text()='{}']
${PC_SIDE_MENU_PART}                 xpath://div[contains(@class,'MenuLink')]/div/descendant::div[text()='{}']
${PC_SIDE_MENU_PART_ALT}             xpath://div[@class='gw-subMenu gw-open']/descendant::div[text()='{}']

# ---------- New Submissions ----------
${PC_NEW_SUBMISSION_HEADER}          xpath://span[@id='SubmissionWizard:NewSubmissionScreen:ttlBar']
${PC_SELECT_POLICY_BUTTON}           xpath://div[contains(@id,'MVILineLevelSelector-LinesLV-body')]/descendant::tr[${index}]/td[1]/descendant::div[text()='Select']
${PC_ISSUE_POLICY_LABEL}             xpath://div[@class='gw-label' and text()='Issue Policy' or @aria-label='Issue Policy']

# ---------- Policy Info ----------
${PC_POLICY_INFO_HEADER}             xpath://span[@id='SubmissionWizard:PolicyInfoScreen:ttlBar']
${PC_NEXT_BUTTON}                    xpath://div[contains(@id,'Next')]/div

# ---------- Motor Coverables ----------
${PC_MOTOR_COVERABLES_HEADER}        xpath://div[contains(@id,'MVIMotorVehicle_LTScreen-ttlBar')]/div[1]/div
${PC_MOTOR_ADD_BUTTON}               xpath://div[contains(@id,'AddMotorVehicle_LT')]/div
${PC_TRAFI_SEARCH_LINK}              xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-TrafiSearchButtonId']/div
${PC_REGISTRATION_NUMBER_FIELD}      xpath://div[text()='Registration number']/following-sibling::div/descendant::input
${PC_COVERAGE_PROPOSAL_DROPDOWN}     xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-ClausePackageListNew']/div/div/select
${PC_BONUS_TAB}                      xpath://div[text()='Bonus']
${PC_VEHICLE_ROLES_TAB}              xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-OwnerHolderRoleTab']/div/div[2]
${PC_COVERAGES_TAB}                  xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-CoverageSummaryTab']/div/div[2]
${PC_OK_BUTTON}                      xpath://div[text()='OK']
${PC_QUOTE_BUTTON}                   xpath://div[contains(@id,'QuoteTypeToolbarButtonSet-Quote')]/div
${PC_BASIC_TAB}                      xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-detailsTab']/div/div[2]

# ---------- Vehicle Roles / Owner ----------
${PC_ADD_OWNER_DROPDOWN}             xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-OwnerHolderRoleTab']/div/div[2]
${PC_EXISTING_VEHICLE_OWNER_OPTION}  xpath://div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-VehicleOwnerHolderRole-MVIVehicleOwnerHolderRoleDV-OwnerLV_tb-AddDriver-AddExistingContact']/div[1]
${PC_EXISTING_POLICYHOLDER_OPTION}   xpath://div[contains(@id,'OwnerLV_tb-AddDriver-AddExistingContact-0-UnassignedOwner')]/div/div[2]
${PC_PERMS_USE_VVH_DROPDOWN}         xpath://span[text()='Permission to use VVH']

# ---------- Bind Options / Quote Page ----------
${PC_BIND_OPTIONS_BUTTON}            xpath://div[@id='SubmissionWizard-SubmissionWizard_QuoteScreen-JobWizardToolbarButtonSet-BindOptions']/div[1]
${PC_ISSUE_POLICY_BUTTON}            xpath://div[@class='gw-label' and text()='Issue Policy' or @aria-label='Issue Policy']
${PC_FINISH_QUOTE_BUTTON}            xpath://div[contains(@id,'Wizard_QuoteScreen-JobWizardToolbarButtonSet-QuoteTypeToolbarButtonSet-FinishQuote')]/div
${PC_CREATE_QUOTE_BUTTON}            xpath://div[@id='SubmissionWizard-SubmissionWizard_QuoteScreen-CreateQuoteWithSMS']/div

# ---------- Issue Policy Confirmation ----------
${PC_ALERT_OK_BUTTON}                xpath://div[text()='OK']
${PC_ISSUE_POLICY_CONFIRMATION_ALERT} xpath://*[@class='gw-confirm-overlay']

# ---------- Payments ----------
${PC_PAYMENT_HEADER}                 xpath://span[contains(@id,'Payment_LTScreen:ttlBar')]
${PC_PAYMENT_PLAN_DROPDOWN}          xpath://span[text()='Payment Plan']/following-sibling::div/descendant::select
${PC_BILLING_TABLE}                  xpath://div[contains(@id,'BillingAdjustments_LTDV-0')]/descendant::tr
${PC_PAYMENT_PLAN_IN_ROW}            xpath://div[contains(@id,'BillingAdjustments_LTDV-0')]/descendant::tr[${index}]/div

# ---------- Submission Bound ----------
${PC_SUBMISSION_BOUND_HEADER}        xpath://span[@id='JobComplete:JobCompleteScreen:ttlBar']
${PC_POLICY_NUMBER_TEXT}             xpath://div[@id='JobComplete-JobWizardInfoBar-PolicyNumber']/div[2]
${PC_POLICY_NUMBER_LINK}             xpath://div[@id='JobComplete-JobCompleteScreen-JobCompleteDV-ViewPolicy']/div/div/div[2]
${PC_ACCOUNT_NUMBER_TEXT}            xpath://div[@id='JobComplete-JobWizardInfoBar-AccountNumber']/div[2]

# ---------- Summary ----------
${PC_SUMMARY_HEADER}                 xpath://span[@id='JobComplete:JobCompleteScreen:ttlBar']

# ---------- Common Utility Locators ----------
${PC_OVERLAY}                        xpath://div[contains(@class,'gw-click-overlay')]
${PC_OVERLAY_DISABLED}               xpath://div[contains(@class,'gw-click-overlay') and contains(@class,'gw-disable-click')]
${PC_BOUNDLIST_ITEM}                 xpath://li[contains(@class,'x-boundlist-item') and text()='{}']
${PC_DROPDOWN_LABEL_PART}            xpath://div[text()='{}' or contains(text(),'{}')]/following-sibling::div/descendant::select
${PC_TEXTBOX_LABEL_PART}             xpath://div[text()='{}' or contains(text(),'{}')]/following-sibling::div/descendant::input
${PC_TEXTAREA_LABEL_PART}            xpath://div[text()='{}' or contains(text(),'{}')]/following-sibling::div/descendant::textarea
${PC_RADIOPART1}                     xpath://div[text()='{}' or contains(text(),'{}')]/following-sibling::div/descendant::span[contains(text(),'{}')]

# ---------- Settings / Logout ----------
${PC_SETTINGS_MENU}                  xpath://div[@id='gw-TabBarWidget--settings']/div[1]/span
${PC_LOGOUT_GW_BUTTON}               xpath://div[@id='TabBar-LogoutTabBarLink']/div/div[2]
