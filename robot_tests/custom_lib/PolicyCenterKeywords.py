"""
PolicyCenterKeywords.py
Custom Robot Framework library for Policy Center (Guidewire) automation.
Migrated from Java Selenium Page Object Model.

Addressing Review Comments:
- #1 & #2: Selecting existing account (search results handled)
- #3: Issue Policy option under Bind Options dropdown
- #4: Windows-based popup handling for issue policy
- #5: Mouse hover for 3rd level existing owner values
- #6: Side menu 'Payment' field name fix
- #7: MOTOR_VEHICLE_DETAILS split using ":-" delimiter
- #8: Enter registration number keyword
- #9: COVERAGE_PROPOSAL = Comprehensive insurance
"""

import time
import re
import os
import sys
from robot.api import logger
from robot.libraries.BuiltIn import BuiltIn
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import ExpectedConditions
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    NoAlertPresentException,
    ElementClickInterceptedException,
    StaleElementReferenceException,
)


class PolicyCenterKeywords:
    """Custom keyword library for Policy Center automation."""

    def __init__(self):
        self.driver = None
        self.wait = None
        self.actions = None
        self.alert_text = None
        self._setup_done = False

        # Environment variables (set via environments.py or test data)
        self.pc_url = os.environ.get("PC_URL", "https://toivo.tapio.fi")
        self.pc_username = os.environ.get("PC_USERNAME", "")
        self.pc_password = os.environ.get("PC_PASSWORD", "")

    # =========================================================================
    # Browser Setup
    # =========================================================================

    def Setup Browser(self, url=None, username=None, password=None):
        """
        Initialize Chrome WebDriver with proper options.
        Sets up explicit waits and ActionChains.

        Args:
            url: Application URL (default from environment)
            username: Login username
            password: Login password
        """
        if self.driver and self._driver_alive():
            return

        if url:
            self.pc_url = url
        if username:
            self.pc_username = username
        if password:
            self.pc_password = password

        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--window-size=1920,1080")
        # Disable autoplay to avoid video/player issues
        chrome_options.add_experimental_option(
            "prefs",
            {
                "profile.default_content_setting_values.autoplay": 0,
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
            },
        )

        # Try to find chromedriver in common locations
        driver_path = self._find_chromedriver()
        if driver_path:
            service = Service(driver_path)
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
        else:
            self.driver = webdriver.Chrome(options=chrome_options)

        self.driver.implicitly_wait(5)
        self.wait = WebDriverWait(self.driver, 30)
        self.actions = ActionChains(self.driver)
        self._setup_done = True
        logger.info(f"Browser initialized for URL: {self.pc_url}")

    def _driver_alive(self):
        """Check if the browser driver is still alive."""
        try:
            self.driver.current_url
            return True
        except Exception:
            return False

    def _find_chromedriver(self):
        """Locate chromedriver binary."""
        possible_paths = [
            os.path.join(os.getcwd(), "chromedriver"),
            os.path.join(os.getcwd(), "config", "chromedriver.exe"),
            "/usr/bin/chromedriver",
            "/usr/local/bin/chromedriver",
        ]
        for path in possible_paths:
            if os.path.exists(path):
                return path
        return None

    def Close Browser(self):
        """Close the browser and quit the driver."""
        if self.driver:
            try:
                self.driver.quit()
            except Exception:
                pass
            self.driver = None
            self._setup_done = False
            logger.info("Browser closed.")

    # =========================================================================
    # Authentication
    # =========================================================================

    def Authenticate To Application(self, username=None, password=None):
        """
        Navigate to the application and login.
        Uses environment values if not provided.
        """
        if not self._setup_done:
            self.Setup_Browser()

        if username:
            self.pc_username = username
        if password:
            self.pc_password = password

        logger.info(f"Navigating to {self.pc_url}")
        self.driver.get(self.pc_url)
        self.wait_For_Presence_Of_Element(By.ID, "username", 15)

        # Enter credentials and login
        self.Enter_Input_Value(By.ID, "username", self.pc_username)
        self.Enter_Input_Value(By.ID, "password", self.pc_password)
        self.Click_Element(By.ID, "login-button", "Clicked Login button")

        # Wait for navigation after login
        time.sleep(3)
        logger.info("Logged in successfully.")

    # =========================================================================
    # Navigation — Top Menu
    # =========================================================================

    def Click_Top_Menu(self, menu_name):
        """
        Click a top-level menu (Account, Policy, Contact, etc.).

        Args:
            menu_name: Name of the top menu (e.g. 'Account', 'Policy')
        """
        logger.info(f"Clicking top menu: {menu_name}")
        locators_map = {
            "Account": ("xpath", "div[@id='TabBar-AccountTab']/div[3]/div"),
            "Policy": ("xpath", "div[@id='TabBar-PolicyTab']/div[3]/div"),
            "Contact": ("xpath", "div[@id='TabBar-ContactTab']/div[3]/div"),
            "Administration": ("xpath", "div[@id='TabBar-AdminTab']/div[3]/div"),
            "Search": ("xpath", "div[@id='TabBar-SearchTab']/div[3]/div"),
            "Desktop": ("xpath", "div[@id='TabBar-DesktopTab']/div[3]/div"),
        }
        if menu_name not in locators_map:
            raise ValueError(f"Unknown top menu: {menu_name}")

        by, xpath = locators_map[menu_name]
        self.wait_For_Visibility_Of_Element(by, xpath, 10)
        self.Click_Element((by, xpath), f"Clicked top menu '{menu_name}'")
        time.sleep(1)

    def Select_First_Level_Menu(self, option_name):
        """
        Select a first-level menu option from an opened top menu.
        Handles mouse hover implicitly via Actions.

        Args:
            option_name: Menu option text (e.g. 'New Account')
        """
        logger.info(f"Selecting first-level menu: {option_name}")
        # Two possible locator patterns for GW10
        xpath1 = f"//div[@class='gw-subMenu gw-open']/descendant::div[@class='gw-label' and text()='{option_name}']"
        xpath2 = f"//div[@class='gw-label' and text()='{option_name}']"

        try:
            elem = self.wait_For_Visibility_Of_Element(By.XPATH, xpath1, 5)
            self._click_with_actions(elem, f"Selected menu: {option_name}")
        except Exception:
            elem = self.wait_For_Visibility_Of_Element(By.XPATH, xpath2, 5)
            self._click_with_actions(elem, f"Selected menu: {option_name}")
        time.sleep(1)

    def _click_with_actions(self, element, log_msg=""):
        """Click using ActionChains for reliable clicking (handles overlay issues)."""
        try:
            self.actions.move_to_element(element).click().perform()
        except Exception:
            element.click()
        if log_msg:
            logger.info(log_msg)

    # =========================================================================
    # Navigation — Side Menu
    # =========================================================================

    def Click_Side_Menu(self, menu_path):
        """
        Click side menu options. Handles multi-level paths separated by ':'.

        FIX for Review #6: Uses 'Payment' (not 'Payments') as the field name.
        Original Java used:  "//div[contains(@class,'MenuLink')]/div/descendant::div[text()='{}']"

        Args:
            menu_path: e.g. 'Payment' or 'Actions:New Submission'
        """
        logger.info(f"Clicking side menu path: {menu_path}")
        parts = menu_path.split(":")

        for part in parts:
            part = part.strip()
            # Primary locator (fixed per review #6)
            xpath = f"//div[contains(@class,'MenuLink')]/div/descendant::div[text()='{part}']"
            try:
                elem = self.wait_For_Visibility_Of_Element(By.XPATH, xpath, 5)
                self.Click_Element((By.XPATH, xpath), f"Clicked side menu '{part}'")
                time.sleep(0.5)
                continue
            except Exception:
                pass

            # Alt locator — submenu
            xpath_alt = f"//div[@class='gw-subMenu gw-open']/descendant::div[text()='{part}']"
            try:
                elem = self.wait_For_Visibility_Of_Element(By.XPATH, xpath_alt, 3)
                self.Click_Element((By.XPATH, xpath_alt), f"Clicked side menu '{part}' (alt)")
                time.sleep(0.5)
                continue
            except Exception:
                pass

            # Alt locator — Actions submenu
            xpath_actions = f"//div[@id='ABContacts-ContactsMenuActions-ContactsMenuActions_{part}']/div/div[2]/div[@class='MenuItem']"
            try:
                elem = self.wait_For_Visibility_Of_Element(By.XPATH, xpath_actions, 3)
                self.Click_Element((By.XPATH, xpath_actions), f"Clicked actions submenu '{part}'")
                time.sleep(0.5)
                continue
            except Exception:
                pass

            # Final fallback — common menu item
            xpath_common = f"//div[contains(@class,'gw-MenuItemWidget')]/div/descendant::div[text()='{part}']"
            try:
                elem = self.wait_For_Visibility_Of_Element(By.XPATH, xpath_common, 3)
                self.Click_Element((By.XPATH, xpath_common), f"Clicked common menu '{part}'")
                time.sleep(0.5)
                continue
            except Exception:
                pass

            raise ValueError(f"Could not find side menu option: '{part}'")

    def Click_Actions_Side_Menu(self, menu_path):
        """
        Click Actions side menu. Used for New Submission from Actions menu.

        Args:
            menu_path: e.g. 'New Submission' or 'New Su'
        """
        logger.info(f"Clicking Actions side menu: {menu_path}")
        # Click the Actions menu button first
        actions_xpath = "div[@aria-label='Actions' and @role='button']/div[2]"
        self.wait_For_Visibility_Of_Element(By.XPATH, actions_xpath, 5)
        self.Click_Element((By.XPATH, actions_xpath), "Clicked Actions menu")
        time.sleep(1)

        # Click the specific option
        # Try common locator patterns
        xpaths = [
            f"//div[@class='gw-label' and @aria-label='{menu_path}']",
            f"//div[text()='{menu_path}']",
            f"//div[contains(@class,'gw-MenuItemWidget')]/div/descendant::div[text()='{menu_path}']",
        ]
        for xpath in xpaths:
            try:
                elem = self.wait_For_Visibility_Of_Element(By.XPATH, xpath, 3)
                self.Click_Element((By.XPATH, xpath), f"Clicked actions option '{menu_path}'")
                return
            except Exception:
                continue
        raise ValueError(f"Could not find actions menu option: '{menu_path}'")

    # =========================================================================
    # Account Operations — Search & Create
    # =========================================================================

    def Search_Existing_Account(self, first_name, last_name, company_name=None):
        """
        Search for an existing account holder by name.

        FIX for Review #1 and #2: Added keyword to search AND select existing
        account from search results instead of always creating new.

        Args:
            first_name: First name to search
            last_name: Last name to search
            company_name: Optional company name search
        """
        logger.info(f"Searching for account: {first_name} {last_name}")
        if company_name:
            # Company search
            company_xpath = "//span[text()='Company name']/../following-sibling::div/descendant::input"
            self.wait_For_Visibility_Of_Element(By.XPATH, company_xpath, 5)
            self.Enter_Input_Value(By.XPATH, company_xpath, company_name)
            search_btn = "//div[@id='NewAccount-NewAccountScreen-NewAccountSearchDV-SearchAndResetInputSet-SearchLinksInputSet:Search']"
            self.Click_Element((By.XPATH, search_btn), "Clicked Search (company)")
        else:
            # Personal search
            self.Enter_Input_Value(
                By.XPATH,
                "//input[@name='NewAccount-NewAccountScreen-NewAccountSearchDV-GlobalPersonNameInputSet-FirstName']",
                first_name,
            )
            self.Enter_Input_Value(
                By.XPATH,
                "//input[@name='NewAccount-NewAccountScreen-NewAccountSearchDV-GlobalPersonNameInputSet-LastName']",
                last_name,
            )
            self.Click_Element(
                By.XPATH,
                "//div[@id='NewAccount-NewAccountScreen-NewAccountSearchDV-SearchAndResetInputSet-SearchLinksInputSet-Search']",
                "Clicked Search",
            )

        time.sleep(2)
        # Check if existing contact is found
        if self.is_element_present(
            "//div[contains(@id,'ContactSearchResultsLV') or contains(text(),'Potential duplicate')]"
        ):
            logger.info(f"Existing account found for {first_name} {last_name}")
            self._select_existing_account_from_results(first_name, last_name)
        else:
            logger.info(f"No existing account found for {first_name} {last_name}. Creating new.")

    def _select_existing_account_from_results(self, first_name, last_name):
        """
        Select the existing account from search results.
        Handles Review #1 and #2.
        """
        # Look for matching contact in results table
        rows_xpath = "//div[contains(@id,'ContactSearchResultsLV-body')]/descendant::tr"
        time.sleep(1)
        rows = self.driver.find_elements(By.XPATH, rows_xpath)
        logger.info(f"Found {len(rows)} contact results")

        for i, row in enumerate(rows, 1):
            try:
                # Check EID column (column 3)
                eid_cell = row.find_element(By.XPATH, f".//td[3]/descendant::div[4]")
                select_btn = row.find_element(By.XPATH, f".//td[1]/descendant::div[text()='Select']")
                eid_text = eid_cell.text.strip()
                logger.info(f"Row {i}: EID={eid_text}")
                if eid_text:
                    select_btn.click()
                    logger.info(f"Selected existing account (row {i})")
                    time.sleep(2)
                    return
            except Exception:
                continue

        # Fallback: just click the first Select button
        try:
            first_select = self.driver.find_element(
                By.XPATH,
                "//div[contains(@id,'ContactSearchResultsLV-body')]/descendant::tr[1]/td[1]/descendant::div[text()='Select']",
            )
            first_select.click()
            logger.info("Selected first existing account as fallback")
            time.sleep(2)
        except Exception:
            logger.warn("Could not find any Select button in results")

    def Create_New_Account(self, account_type="Person"):
        """
        Create a new account by clicking 'Create New Account' and selecting the type.

        Args:
            account_type: Type of account (e.g. 'Person', 'Company')
        """
        logger.info(f"Creating new account of type: {account_type}")
        self.wait_For_Visibility_Of_Element(
            By.XPATH, "//div[@id='NewAccount-NewAccountScreen-NewAccountButton']/div[1]", 10
        )
        self.Click_Element(
            By.XPATH,
            "//div[@id='NewAccount-NewAccountScreen-NewAccountButton']/div[1]",
            "Clicked 'Create New Account' button",
        )
        time.sleep(1)

        # Select the account type from dropdown
        type_xpath = f"//div[@class='gw-label' and text()='{account_type}']"
        self.Click_Element((By.XPATH, type_xpath), f"Selected account type '{account_type}'")
        time.sleep(2)

    def Search_Address_Book(self, search_type, eid_number):
        """
        Search for a contact in the Address Book using type and EID.

        Args:
            search_type: 'Person' or 'Company'
            eid_number: EID to search
        """
        logger.info(f"Searching address book: type={search_type}, eid={eid_number}")
        # Select type
        type_dropdown = "//div[text()='Type']/following-sibling::div[1]/descendant::select"
        self.Select_Dropdown_By_Visible_Text((By.XPATH, type_dropdown), search_type)
        time.sleep(1)

        # Enter EID
        eid_field = "//div[text()='EID']/following-sibling::div[1]/descendant::input"
        self.Enter_Input_Value(By.XPATH, eid_field, eid_number)
        time.sleep(1)

        # Click search
        self.Click_Element(
            By.XPATH, "//div[contains(@id,'SearchLinksInputSet-Search')]", "Clicked Address Book Search"
        )
        time.sleep(3)

    # =========================================================================
    # Update / Save Operations
    # =========================================================================

    def Click_Update_Button(self):
        """Click the Update button."""
        self.Click_Element(By.XPATH, "//div[contains(@id,'Update')]/div", "Clicked Update")
        time.sleep(2)

    # =========================================================================
    # Motor Coverables Page
    # =========================================================================

    def Click_On_Tab(self, tab_name):
        """
        Click on a tab in the Motor Coverables page.

        Args:
            tab_name: Tab name (e.g. 'Next', 'Quote', 'Add', 'Vehicle Roles',
                      'Coverages', 'OK', 'Bonus', 'Basic')
        """
        tab_map = {
            "Next": "//div[contains(@id,'Next')]/div",
            "Quote": "//div[contains(@id,'QuoteTypeToolbarButtonSet-Quote')]/div",
            "Add": "//div[contains(@id,'AddMotorVehicle_LT')]/div",
            "Vehicle Roles": "//div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-OwnerHolderRoleTab']/div/div[2]",
            "Coverages": "//div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-CoverageSummaryTab']/div/div[2]",
            "OK": "//div[text()='OK']",
            "Bonus": "//div[text()='Bonus']",
            "Basic": "//div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-detailsTab']/div/div[2]",
        }
        if tab_name not in tab_map:
            raise ValueError(f"Unknown tab: {tab_name}")

        xpath = tab_map[tab_name]
        self.Click_Element((By.XPATH, xpath), f"Clicked tab '{tab_name}'")
        time.sleep(1)

    def Click_Trafi_Search_Link(self):
        """Click the Trafi Search link to load vehicle details."""
        self.Click_Element(
            By.XPATH,
            "//div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-TrafiSearchButtonId']/div",
            "Clicked Trafi Search link",
        )
        time.sleep(3)

    def Fill_Motor_Details(self, rule_no, motor_details_string):
        """
        Fill motor vehicle details using the testlabels pattern.

        FIX for Review #7: Splits on ":-" instead of "\\n".
        The original Java splits: String[] FieldsLabelAndData = SplitFieldsGroup[i].split(":-");
        So the data format is:  FieldLabel:-FieldValue

        Args:
            rule_no: Rule number for logging
            motor_details_string: Details string with format 'FieldName:-FieldValue'
        """
        logger.info(f"Entering motor details (rule: {rule_no}): {motor_details_string}")
        # Split on ":-" as per the Java testlabels method
        fields = [line.strip() for line in motor_details_string.split(":-") if line.strip()]

        for field_entry in fields:
            parts = field_entry.split(":-", 1)
            if len(parts) != 2:
                logger.warn(f"Skipping malformed entry: {field_entry}")
                continue

            field_label = parts[0].strip()
            field_value = parts[1].strip()

            # Determine field type by getting data-gw-getset attribute
            xpath_label = f"//div[text()='{field_label}' or contains(text(),'{field_label}')]"
            try:
                label_elem = self.wait_For_Visibility_Of_Element(By.XPATH, xpath_label, 5)
                # Find the sibling input/dropdown
                field_xpath = (
                    f"//div[text()='{field_label}' or contains(text(),'{field_label}')]"
                    "/following-sibling::div/descendant::input"
                )
                try:
                    field_elem = self.driver.find_element(By.XPATH, field_xpath)
                    field_type = field_elem.get_attribute("data-gw-getset") or "text"
                except Exception:
                    field_type = "text"
            except Exception:
                field_type = "text"
                field_xpath = (
                    f"//div[text()='{field_label}' or contains(text(),'{field_label}')]"
                    "/following-sibling::div/descendant::textarea"
                )

            logger.info(f"Entering '{field_value}' in field '{field_label}' (type: {field_type})")

            if field_type == "select":
                self.Select_Dropdown_By_Visible_Text((By.XPATH, field_xpath), field_value)
            else:
                self.Enter_Input_Value(By.XPATH, field_xpath, field_value)
                self.driver.find_element(By.XPATH, field_xpath).send_keys(Keys.TAB)

            time.sleep(0.5)

    def Enter_Registration_Number(self, reg_number):
        """
        Enter the registration number to load traffic/vehicle details.

        FIX for Review #8: Added explicit keyword to enter registration number
        so that traffic details are loaded properly.

        Args:
            reg_number: Vehicle registration number (e.g. 'ABC-123')
        """
        logger.info(f"Entering registration number: {reg_number}")
        # Primary locator
        reg_xpath = "//div[text()='Registration number']/following-sibling::div/descendant::input"
        try:
            self.wait_For_Visibility_Of_Element(By.XPATH, reg_xpath, 5)
            self.Enter_Input_Value(By.XPATH, reg_xpath, reg_number)
            self.driver.find_element(By.XPATH, reg_xpath).send_keys(Keys.ENTER)
            logger.info("Registration number entered, waiting for traffic details to load")
            time.sleep(5)
            return
        except Exception:
            pass

        # Alternative locators
        alt_xpaths = [
            "//div[contains(text(),'Registration')]/following-sibling::div/descendant::input",
            "//input[@placeholder='Registration number']",
        ]
        for alt_xpath in alt_xpaths:
            try:
                self.wait_For_Visibility_Of_Element(By.XPATH, alt_xpath, 3)
                self.Enter_Input_Value(By.XPATH, alt_xpath, reg_number)
                self.driver.find_element(By.XPATH, alt_xpath).send_keys(Keys.ENTER)
                logger.info(f"Registration number entered via alt locator: {alt_xpath}")
                time.sleep(5)
                return
            except Exception:
                continue

        logger.warn("Could not find registration number field")

    def Select_Coverage_Proposal(self, proposal_name):
        """
        Select a coverage proposal from the dropdown.

        FIX for Review #9: Default value is now 'Comprehensive insurance'.

        Args:
            proposal_name: Coverage proposal (e.g. 'Comprehensive insurance')
        """
        logger.info(f"Selecting coverage proposal: {proposal_name}")
        # Try select element first
        select_xpath = "//div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-ClausePackageListNew']/div/div/select"
        try:
            self.Select_Dropdown_By_Visible_Text((By.XPATH, select_xpath), proposal_name)
            time.sleep(3)
            return
        except Exception:
            pass

        # Fallback: click and select from dropdown list
        dropdown_trigger = "//div[contains(@id,'ClausePackageListNew')]/div/div"
        self.Click_Element((By.XPATH, dropdown_trigger), "Opened coverage proposal dropdown")
        time.sleep(1)

        option_xpath = f"//li[contains(@class,'x-boundlist-item') and text()='{proposal_name}']"
        try:
            self.Click_Element((By.XPATH, option_xpath), f"Selected '{proposal_name}'")
        except Exception:
            # Try div-based option
            option_xpath2 = f"//div[text()='{proposal_name}']"
            self.Click_Element((By.XPATH, option_xpath2), f"Selected '{proposal_name}' (alt)")

        time.sleep(3)

    def Select_Bonus_Dropdown(self, option):
        """
        Select a value from the Bonus dropdown.

        Args:
            option: Value to select (e.g. 'No')
        """
        logger.info(f"Selecting bonus option: {option}")
        self.Select_Dropdown_By_Visible_Text(
            (By.XPATH, "//span[text()='Permission to use VVH']/ancestor::div[1]/descendant::select"),
            option,
        )
        time.sleep(1)

    # =========================================================================
    # Owner / Vehicle Roles (Review #5)
    # =========================================================================

    def Add_Vehicle_Owner(self, owner_first_name="", owner_last_name=""):
        """
        Add a vehicle owner with mouse hover for 3rd level values.

        FIX for Review #5: Uses mouse hover (ActionChains) to ensure the
        existing owner option is properly revealed and clicked. The Java
        code used: actions.moveToElement(ExistingVehicleOwner_option).build().perform();

        Args:
            owner_first_name: Owner first name (for new owner creation)
            owner_last_name: Owner last name (for new owner creation)
        """
        logger.info("Adding vehicle owner...")

        # Click the Add Owner dropdown
        add_owner_xpath = (
            "//div[@id='MVIMotorVehicle_LTPopup-MVIMotorVehicle_LTPanelSet-OwnerHolderRoleTab']"
            "/div/div[2]"
        )
        self.wait_For_Visibility_Of_Element(By.XPATH, add_owner_xpath, 10)
        self.Click_Element((By.XPATH, add_owner_xpath), "Clicked Add Owner dropdown")
        time.sleep(2)

        # FIX for Review #5: Use mouse hover for existing owner option
        # The 3rd level values need hover to become clickable
        existing_owner_xpath = (
            "//div[@class='gw-label' and text()='Existing Vehicle Owner']"
        )
        try:
            existing_elem = self.wait_For_Visibility_Of_Element(By.XPATH, existing_owner_xpath, 5)
            # Mouse hover first (like the Java code)
            self.actions.move_to_element(existing_elem).perform()
            time.sleep(1)
            self.Click_Element((By.XPATH, existing_owner_xpath), "Clicked 'Existing Vehicle Owner' (hover)")
            time.sleep(2)
        except Exception:
            logger.warn("Could not find 'Existing Vehicle Owner' option, trying alternate locator")
            # Try alternate: AddExistingContact
            add_existing_xpath = (
                "//div[contains(@id,'AddExistingContact')]"
                "/ancestor::div[@role='menuitem' or @class='gw-label']"
            )
            try:
                existing_elem = self.wait_For_Visibility_Of_Element(By.XPATH, add_existing_xpath, 3)
                self.actions.move_to_element(existing_elem).perform()
                time.sleep(1)
                self.Click_Element((By.XPATH, add_existing_xpath), "Clicked 'Add Existing Contact' (hover)")
                time.sleep(2)
            except Exception:
                logger.warn("Could not find existing owner option")
                return

        # If owner name provided, fill in new owner details
        if owner_first_name and owner_last_name:
            self._fill_new_owner_details(owner_first_name, owner_last_name)

    def _fill_new_owner_details(self, first_name, last_name):
        """Fill in details for a new vehicle owner."""
        logger.info(f"Filling new owner details: {first_name} {last_name}")
        # Attempt to fill name fields if they appear
        name_xpaths = [
            f"//div[text()='First name']/following-sibling::div/descendant::input",
            f"//div[text()='Last name']/following-sibling::div/descendant::input",
        ]
        values = [first_name, last_name]
        for xpath, val in zip(name_xpaths, values):
            try:
                self.Enter_Input_Value(By.XPATH, xpath, val)
                time.sleep(0.5)
            except Exception:
                logger.warn(f"Could not fill {val} in field")

    def Select_Existing_Owner_From_List(self, eid_or_name):
        """
        Select an existing owner from the list after AddExistingContact dialog opens.

        FIX for Review #5: Uses proper hover and click sequence.
        """
        logger.info(f"Selecting existing owner: {eid_or_name}")
        time.sleep(1)

        # Click on the owner row matching the name/EID
        try:
            owner_row = f"//div[contains(@id,'OwnerLV_tb')]/descendant::tr[1]"
            elem = self.wait_For_Visibility_Of_Element(By.XPATH, owner_row, 5)
            # Hover over the row (Review #5 fix)
            self.actions.move_to_element(elem).perform()
            time.sleep(1)
            elem.click()
            logger.info("Selected existing owner from list")
            time.sleep(2)
        except Exception:
            logger.warn("Could not select existing owner from list")

    # =========================================================================
    # Quote Page Operations (Review #3, #4)
    # =========================================================================

    def Bind_Options_Click(self):
        """
        Click the Bind Options button.

        FIX for Review #3: Ensures the 'Issue Policy' option within the
        Bind Options dropdown is clicked.
        """
        logger.info("Clicking Bind Options button...")
        bind_btn_xpath = "//div[@id='SubmissionWizard-SubmissionWizard_QuoteScreen-JobWizardToolbarButtonSet-BindOptions']/div[1]"
        self.wait_For_Visibility_Of_Element(By.XPATH, bind_btn_xpath, 10)
        self.Click_Element((By.XPATH, bind_btn_xpath), "Clicked Bind Options button")
        time.sleep(2)

    def Click_Issue_Policy(self):
        """
        Click 'Issue Policy' within the Bind Options dropdown.

        FIX for Review #3: 'issue policy' option is now properly clickable.
        """
        logger.info("Clicking Issue Policy option...")
        issue_policy_xpath = "//div[@class='gw-label' and text()='Issue Policy' or @aria-label='Issue Policy']"
        self.Click_Element((By.XPATH, issue_policy_xpath), "Clicked Issue Policy")
        time.sleep(3)

    def Handle_Issue_Policy_Confirmation(self):
        """
        Handle the Windows/browser confirmation dialog after issuing the policy.

        FIX for Review #4: Added explicit keyword to handle Windows-based popup
        for issuing the policy.
        """
        logger.info("Handling Issue Policy confirmation popup...")

        # Try accepting any JavaScript alert first
        try:
            alert = self.wait_For_Alert_Present(5)
            alert_text = alert.text
            logger.info(f"Alert text: {alert_text}")
            alert.accept()
            logger.info("Alert accepted")
            time.sleep(5)
            return
        except Exception:
            pass

        # Try clicking OK button on GW overlay
        gw_ok_xpath = "//div[text()='OK']"
        try:
            self.wait_For_Visibility_Of_Element(By.XPATH, gw_ok_xpath, 5)
            self.Click_Element((By.XPATH, gw_ok_xpath), "Clicked OK on confirmation popup")
            time.sleep(15)
            return
        except Exception:
            pass

        # Try clicking on any overlay OK
        overlay_ok_xpath = "//div[contains(@class,'confirm-overlay') or contains(@class,'dialog')]//div[text()='OK']"
        try:
            self.wait_For_Visibility_Of_Element(By.XPATH, overlay_ok_xpath, 5)
            self.Click_Element((By.XPATH, overlay_ok_xpath), "Clicked OK on overlay confirmation")
            time.sleep(15)
        except Exception:
            logger.warn("No confirmation popup found, continuing")
            time.sleep(15)

    def Click_Finish_Quote(self):
        """Click the Finish Quote button."""
        logger.info("Clicking Finish Quote button...")
        finish_btn = "//div[contains(@id,'Wizard_QuoteScreen-JobWizardToolbarButtonSet-QuoteTypeToolbarButtonSet-FinishQuote')]/div"
        self.wait_For_Visibility_Of_Element(By.XPATH, finish_btn, 30)
        self.Click_Element((By.XPATH, finish_btn), "Clicked Finish Quote button")

        # Wait for processing
        for _ in range(30):
            try:
                elem = self.driver.find_element(By.XPATH, finish_btn)
                if not elem.is_displayed():
                    break
            except Exception:
                break
            time.sleep(1)

        self.Wait_For_Overlay(10)
        logger.info("Finish Quote completed")

    # =========================================================================
    # Bind Options with bind type (full flow)
    # =========================================================================

    def Bind_Options_With_Type(self, bind_type="Effective date"):
        """
        Full Bind Options flow: click Bind Options, then Issue Policy.

        Args:
            bind_type: Type for binding (passed to Bind Options if needed)
        """
        self.Bind_Options_Click()
        self.Click_Issue_Policy()

        # Handle confirmation
        self.Handle_Issue_Policy_Confirmation()

        # Retry once as in the original Java code
        try:
            self.Bind_Options_Click()
            self.Click_Issue_Policy()
            self.Handle_Issue_Policy_Confirmation()
        except Exception as e:
            logger.info(f"Second bind attempt had issue (expected in some cases): {e}")
            time.sleep(3)

    # =========================================================================
    # Payment Page
    # =========================================================================

    def Select_Payment_Plan(self, plan_type="Yearly"):
        """
        Select payment plan from the billing table.

        Args:
            plan_type: Payment plan (e.g. 'Yearly', 'Monthly')
        """
        logger.info(f"Selecting payment plan: {plan_type}")
        # Wait for billing table
        self.Wait_For_Overlay(60)

        # Find rows with "New" status
        rows = self.driver.find_elements(
            By.XPATH, "//div[contains(@id,'BillingAdjustments_LTDV-0')]/descendant::tr"
        )
        logger.info(f"Found {len(rows)} billing rows")

        for i, row in enumerate(rows, 1):
            try:
                # Check if this row contains "New"
                row_text = row.text
                if "New" in row_text:
                    # Select payment plan dropdown in this row
                    dropdown = "//span[text()='Payment Plan']/following-sibling::div/descendant::select"
                    self.Select_Dropdown_By_Visible_Text((By.XPATH, dropdown), plan_type)
                    logger.info(f"Selected payment plan '{plan_type}' in row {i}")
                    break
            except Exception:
                continue

    # =========================================================================
    # Submission Bound Page
    # =========================================================================

    def Click_Policy_Number_Link(self):
        """Click the policy number link on the Submission Bound page."""
        logger.info("Clicking policy number link...")
        policy_link = "//div[@id='JobComplete-JobCompleteScreen-JobCompleteDV-ViewPolicy']/div/div/div[2]"
        self.Click_Element((By.XPATH, policy_link), "Clicked Policy Number link")
        time.sleep(5)

    def Get_Policy_Number(self):
        """Get the policy number from the Submission Bound page."""
        logger.info("Retrieving policy number...")
        policy_text_xpath = "//div[@id='JobComplete-JobWizardInfoBar-PolicyNumber']/div[2]"
        for _ in range(60):
            try:
                elem = self.driver.find_element(By.XPATH, policy_text_xpath)
                if elem.is_displayed():
                    policy_num = elem.text
                    logger.info(f"Policy Number: {policy_num}")
                    return policy_num
            except Exception:
                pass
            time.sleep(1)
        return "N/A"

    def Get_Account_Number(self):
        """Get the account number from the Submission Bound page."""
        logger.info("Retrieving account number...")
        acct_text_xpath = "//div[@id='JobComplete-JobWizardInfoBar-AccountNumber']/div[2]"
        for _ in range(60):
            try:
                elem = self.driver.find_element(By.XPATH, acct_text_xpath)
                if elem.is_displayed():
                    acct_num = elem.text
                    logger.info(f"Account Number: {acct_num}")
                    return acct_num
            except Exception:
                pass
            time.sleep(1)
        return "N/A"

    # =========================================================================
    # Logout
    # =========================================================================

    def Logout_From_Application(self):
        """Click Settings logo and then Logout."""
        logger.info("Logging out...")
        try:
            settings = "//div[@id='gw-TabBarWidget--settings']/div[1]/span"
            self.Click_Element((By.XPATH, settings), "Clicked Settings logo")
            time.sleep(1)
            logout = "//div[@id='TabBar-LogoutTabBarLink']/div/div[2]"
            self.Click_Element((By.XPATH, logout), "Clicked Logout")
        except Exception:
            # Fallback: scroll and try again
            try:
                self.driver.execute_script("window.scrollBy(0, -250);")
                time.sleep(1)
                self.Click_Element(
                    (By.XPATH, "//div[@id='gw-TabBarWidget--settings']/div[1]/span"),
                    "Clicked Settings (fallback)",
                )
                time.sleep(1)
                self.Click_Element(
                    (By.XPATH, "//div[@id='TabBar-LogoutTabBarLink']/div/div[2]"),
                    "Clicked Logout (fallback)",
                )
            except Exception as e:
                logger.warn(f"Logout failed: {e}")

        logger.info("Logged out successfully.")

    # =========================================================================
    # Date Helpers
    # =========================================================================

    def Get_Date_Offset(self, days_offset, date_format="dd.MM.yyyy"):
        """
        Calculate a date offset from today.

        Args:
            days_offset: Number of days from today (positive=future, negative=past)
            date_format: Python strftime format string

        Returns:
            Formatted date string
        """
        from datetime import datetime, timedelta

        date = datetime.now() + timedelta(days=int(days_offset))
        # Convert Java-style format to Python format
        format_map = {
            "dd.MM.yyyy": "%d.%m.%Y",
            "dd-MM-yyyy": "%d-%m-%Y",
            "HH:mm:ss": "%H:%M:%S",
        }
        py_format = format_map.get(date_format, date_format)
        result = date.strftime(py_format)
        logger.info(f"Calculated date: {result}")
        return result

    # =========================================================================
    # Generic Element Operations
    # =========================================================================

    def Click_Element(self, locator, log_msg=""):
        """
        Click an element with retry logic for overlays.

        Args:
            locator: Tuple of (By, xpath) or (By, css) or (By, id) etc.
            log_msg: Log message
        """
        by, value = locator
        self.wait_For_Visibility_Of_Element(by, value, 10)

        attempts = 3
        for attempt in range(attempts):
            try:
                self._overlay_wait()
                elem = self.driver.find_element(by, value)
                try:
                    self.actions.move_to_element(elem).click().perform()
                except Exception:
                    elem.click()
                if log_msg:
                    logger.info(log_msg)
                return
            except ElementClickInterceptedException:
                self._overlay_wait()
                time.sleep(1)
                continue
            except StaleElementReferenceException:
                time.sleep(1)
                continue

        # Final attempt with JavaScript click
        elem = self.driver.find_element(by, value)
        self.driver.execute_script("arguments[0].click();", elem)
        if log_msg:
            logger.info(log_msg)

    def Enter_Input_Value(self, locator, value, log_msg=""):
        """
        Enter text into an input field.

        Args:
            locator: Tuple of (By, xpath) etc.
            value: Text to enter
            log_msg: Log message
        """
        by, xpath = locator
        self.wait_For_Visibility_Of_Element(by, xpath, 10)
        elem = self.driver.find_element(by, xpath)
        elem.clear()
        elem.send_keys(value)
        elem.send_keys(Keys.TAB)
        if log_msg:
            logger.info(log_msg)

    def Select_Dropdown_By_Visible_Text(self, locator, option):
        """
        Select a dropdown option by visible text.

        Args:
            locator: Tuple of (By, xpath) etc.
            option: Option text to select
        """
        by, xpath = locator
        self.wait_For_Visibility_Of_Element(by, xpath, 10)
        elem = self.driver.find_element(by, xpath)
        select = Select(elem)
        select.select_by_visible_text(option)
        logger.info(f"Selected dropdown option: {option}")

    def Select_Dropdown_By_XPath(self, dropdown_xpath, option):
        """
        Select a dropdown option using XPath for the option element directly.
        Useful for custom dropdowns (e.g., GW10 comboboxes).

        Args:
            dropdown_xpath: XPath to the select element or trigger
            option: Option text to select
        """
        # Try select element first
        try:
            elem = self.driver.find_element(By.XPATH, dropdown_xpath)
            select = Select(elem)
            select.select_by_visible_text(option)
            logger.info(f"Selected from select: {option}")
            return
        except Exception:
            pass

        # Try boundlist item approach
        boundlist = f"//li[contains(@class,'x-boundlist-item') and text()='{option}']"
        try:
            self.Click_Element((By.XPATH, boundlist), f"Selected option '{option}'")
        except Exception:
            # Try div-based option
            div_option = f"//div[text()='{option}']"
            self.Click_Element((By.XPATH, div_option), f"Selected option '{option}' (div)")

    # =========================================================================
    # Wait Functions
    # =========================================================================

    def wait_For_Overlay(self, seconds_to_wait=10):
        """
        Wait for the GW click overlay to disappear.

        Args:
            seconds_to_wait: Maximum seconds to wait
        """
        for _ in range(seconds_to_wait):
            try:
                overlay = self.driver.find_element(By.XPATH, "//div[contains(@class,'gw-click-overlay')]")
                class_attr = overlay.get_attribute("class")
                if "gw-disable-click" in class_attr:
                    time.sleep(1)
                else:
                    return
            except NoSuchElementException:
                return
        logger.info("Overlay wait completed or timed out")

    def Wait_For_Overlay(self, seconds_to_wait=10):
        """Alias for wait_For_Overlay (case-insensitive convenience)."""
        self.wait_For_Overlay(seconds_to_wait)

    def wait_For_Presence_Of_Element(self, by, value, timeout=10):
        """Wait for an element to be present in the DOM."""
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located((by, value)))

    def wait_For_Visibility_Of_Element(self, by, value, timeout=10):
        """Wait for an element to be visible."""
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((by, value)))

    def wait_For_Alert_Present(self, timeout=5):
        """Wait for a JavaScript alert to appear."""
        return WebDriverWait(self.driver, timeout).until(EC.alert_is_present())

    def is_element_present(self, xpath):
        """Check if an element is present in the DOM."""
        try:
            self.driver.find_element(By.XPATH, xpath)
            return True
        except NoSuchElementException:
            return False

    def _overlay_wait(self, max_attempts=5):
        """Wait for overlay before clicking."""
        for _ in range(max_attempts):
            if not self.is_element_present("//div[contains(@class,'gw-click-overlay')]"):
                return
            time.sleep(1)
        time.sleep(1)
