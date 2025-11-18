"""
LPU Class Automator Bot
=======================
Automates joining classes on myclass.lpu website using Selenium WebDriver.
"""

import os
import time
import schedule
import logging
import tempfile
import shutil
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import config

# Configure logging
import os

# Create logs directory if it doesn't exist and ensure log file can be created
try:
    log_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'class_automator.log')
    
    # Try to create the log file if it doesn't exist
    if not os.path.exists(log_file):
        with open(log_file, 'w', encoding='utf-8') as f:
            f.write("")  # Create empty file
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, mode='a', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
except Exception as e:
    # Fallback to console-only logging if file creation fails
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[logging.StreamHandler()]
    )
    print(f"Warning: Could not create log file, using console logging only: {e}")

logger = logging.getLogger(__name__)

class ClassAutomator:
    def __init__(self):
        self.driver = None
        self.wait = None
        
    def setup_driver(self):
        """Initialize Chrome WebDriver with a clean, separate instance"""
        try:
            chrome_options = Options()
            
            # Basic options for stability and automation
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # Use a completely separate profile directory for automation
            # This won't interfere with your personal Chrome browsing
            automation_profile_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chrome_automation")
            
            # Create the directory if it doesn't exist
            if not os.path.exists(automation_profile_dir):
                os.makedirs(automation_profile_dir)
            
            chrome_options.add_argument(f"--user-data-dir={automation_profile_dir}")
            chrome_options.add_argument("--profile-directory=Default")
            
            # Additional options for better automation
            chrome_options.add_argument("--disable-web-security")
            chrome_options.add_argument("--allow-running-insecure-content")
            chrome_options.add_argument("--disable-features=VizDisplayCompositor")
            chrome_options.add_argument("--disable-default-apps")
            chrome_options.add_argument("--disable-sync")
            
            # Set window size for better visibility
            chrome_options.add_argument("--window-size=1200,800")
            
            # Check for headless mode
            if config.HEADLESS_MODE:
                chrome_options.add_argument("--headless")
                logger.info("Running in headless mode")
            else:
                logger.info("Running with visible browser window")
            
            # Use webdriver-manager for ChromeDriver (simple and reliable)
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Execute script to remove webdriver property (anti-detection)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            # Set up waits - optimized for speed
            self.wait = WebDriverWait(self.driver, config.ELEMENT_WAIT_TIMEOUT)
            self.driver.implicitly_wait(3)  # Reduced from 10 to 3 seconds
            
            logger.info("Clean Chrome instance initialized successfully for automation")
            logger.info(f"Using automation profile directory: {automation_profile_dir}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize WebDriver: {e}")
            return False
    
    def login(self):
        """Login to myclass.lpu website with flexible element detection"""
        try:
            logger.info("Navigating to LPU class website...")
            self.driver.get(config.CLASS_URL)
            
            # Wait for page to load - reduced time
            time.sleep(2)
            
            logger.info(f"Current page title: {self.driver.title}")
            logger.info(f"Current URL: {self.driver.current_url}")
            
            # Check if we're already logged in (useful when using existing Chrome profile)
            logger.info("Checking if already logged in...")
            already_logged_in = False
            
            login_check_indicators = [
                ("PARTIAL_LINK_TEXT", "View Class"),
                ("PARTIAL_LINK_TEXT", "Join Class"),
                ("PARTIAL_LINK_TEXT", "Dashboard"),
                ("PARTIAL_LINK_TEXT", "My Classes"),
                ("XPATH", "//a[contains(text(), 'class')]"),
            ]
            
            for selector_type, selector_value in login_check_indicators:
                try:
                    if selector_type == "PARTIAL_LINK_TEXT":
                        element = self.driver.find_element(By.PARTIAL_LINK_TEXT, selector_value)
                    elif selector_type == "XPATH":
                        element = self.driver.find_element(By.XPATH, selector_value)
                    
                    if element:
                        logger.info(f"Already logged in! Found: {selector_value}")
                        already_logged_in = True
                        break
                except:
                    continue
            
            if already_logged_in:
                logger.info("Skipping login - already authenticated!")
                return True
            
            # Try multiple ways to find username field - with shorter waits
            logger.info("Looking for username field...")
            username_field = None
            
            # Try different selectors for username
            username_selectors = [
                ("ID", "username"),
                ("ID", "user"),
                ("ID", "userid"),
                ("ID", "email"),
                ("NAME", "username"),
                ("NAME", "user"),
                ("NAME", "email"),
                ("XPATH", "//input[@type='text']"),
                ("XPATH", "//input[@type='email']"),
                ("XPATH", "//input[contains(@placeholder, 'username')]"),
                ("XPATH", "//input[contains(@placeholder, 'email')]"),
            ]
            
            for selector_type, selector_value in username_selectors:
                try:
                    # Use shorter wait times for faster detection
                    if selector_type == "ID":
                        username_field = WebDriverWait(self.driver, 2).until(
                            EC.presence_of_element_located((By.ID, selector_value))
                        )
                    elif selector_type == "NAME":
                        username_field = WebDriverWait(self.driver, 2).until(
                            EC.presence_of_element_located((By.NAME, selector_value))
                        )
                    elif selector_type == "XPATH":
                        username_field = WebDriverWait(self.driver, 2).until(
                            EC.presence_of_element_located((By.XPATH, selector_value))
                        )
                    
                    if username_field:
                        logger.info(f"Found username field using {selector_type}: {selector_value}")
                        break
                except:
                    continue
            
            if not username_field:
                logger.error("Could not find username field with any selector")
                return False
            
            # Try multiple ways to find password field - with shorter waits
            logger.info("Looking for password field...")
            password_field = None
            
            password_selectors = [
                ("ID", "password"),
                ("ID", "pass"),
                ("ID", "pwd"),
                ("NAME", "password"),
                ("NAME", "pass"),
                ("XPATH", "//input[@type='password']"),
                ("XPATH", "//input[contains(@placeholder, 'password')]"),
            ]
            
            for selector_type, selector_value in password_selectors:
                try:
                    # Use shorter wait times for faster detection
                    if selector_type == "ID":
                        password_field = WebDriverWait(self.driver, 2).until(
                            EC.presence_of_element_located((By.ID, selector_value))
                        )
                    elif selector_type == "NAME":
                        password_field = WebDriverWait(self.driver, 2).until(
                            EC.presence_of_element_located((By.NAME, selector_value))
                        )
                    elif selector_type == "XPATH":
                        password_field = WebDriverWait(self.driver, 2).until(
                            EC.presence_of_element_located((By.XPATH, selector_value))
                        )
                    
                    if password_field:
                        logger.info(f"Found password field using {selector_type}: {selector_value}")
                        break
                except:
                    continue
            
            if not password_field:
                logger.error("Could not find password field with any selector")
                return False
            
            # Enter credentials
            logger.info("Entering credentials...")
            username_field.clear()
            username_field.send_keys(config.USERNAME)
            
            password_field.clear()
            password_field.send_keys(config.PASSWORD)
            
            # Try multiple ways to find login button - with shorter waits
            logger.info("Looking for login button...")
            login_button = None
            
            login_selectors = [
                ("ID", "loginbtn"),
                ("ID", "login"),
                ("ID", "submit"),
                ("NAME", "login"),
                ("NAME", "submit"),
                ("XPATH", "//input[@type='submit']"),
                ("XPATH", "//button[@type='submit']"),
                ("XPATH", "//button[contains(text(), 'Login')]"),
                ("XPATH", "//button[contains(text(), 'Sign in')]"),
                ("XPATH", "//input[@value='Login']"),
                ("XPATH", "//input[@value='Sign in']"),
            ]
            
            for selector_type, selector_value in login_selectors:
                try:
                    # Use shorter wait times for faster detection
                    if selector_type == "ID":
                        login_button = WebDriverWait(self.driver, 2).until(
                            EC.element_to_be_clickable((By.ID, selector_value))
                        )
                    elif selector_type == "NAME":
                        login_button = WebDriverWait(self.driver, 2).until(
                            EC.element_to_be_clickable((By.NAME, selector_value))
                        )
                    elif selector_type == "XPATH":
                        login_button = WebDriverWait(self.driver, 2).until(
                            EC.element_to_be_clickable((By.XPATH, selector_value))
                        )
                    
                    if login_button:
                        logger.info(f"Found login button using {selector_type}: {selector_value}")
                        break
                except:
                    continue
            
            if not login_button:
                logger.error("Could not find login button with any selector")
                return False
            
            # Click login button
            login_button.click()
            logger.info("Clicked login button, waiting for page to load...")
            
            # Wait a bit for login to process - reduced time
            time.sleep(2)
            
            # Check if login was successful by looking for common post-login elements
            logger.info("Checking if login was successful...")
            login_success = False
            
            # Try to find elements that indicate successful login
            success_indicators = [
                ("PARTIAL_LINK_TEXT", "View Class"),
                ("PARTIAL_LINK_TEXT", "Join Class"),
                ("PARTIAL_LINK_TEXT", "Dashboard"),
                ("PARTIAL_LINK_TEXT", "My Classes"),
                ("XPATH", "//a[contains(text(), 'class')]"),
                ("XPATH", "//button[contains(text(), 'Join')]"),
            ]
            
            for selector_type, selector_value in success_indicators:
                try:
                    if selector_type == "PARTIAL_LINK_TEXT":
                        element = self.driver.find_element(By.PARTIAL_LINK_TEXT, selector_value)
                    elif selector_type == "XPATH":
                        element = self.driver.find_element(By.XPATH, selector_value)
                    
                    if element:
                        logger.info(f"Login successful! Found: {selector_value}")
                        login_success = True
                        break
                except:
                    continue
            
            if not login_success:
                logger.warning("Could not confirm login success - continuing anyway...")
                # Print current page info for debugging
                logger.info(f"Current URL after login attempt: {self.driver.current_url}")
                logger.info(f"Current page title: {self.driver.title}")
            
            return True
            
            logger.info("Login successful!")
            return True
            
        except TimeoutException:
            logger.error("Login timeout - check if credentials are correct or page structure changed")
            return False
        except Exception as e:
            logger.error(f"Login failed: {e}")
            return False
    
    def find_and_join_class(self):
        """Find and join available class"""
        try:
            logger.info("Looking for available classes...")
            
            # Navigate to class view
            view_class_link = self.wait.until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "View Class"))
            )
            view_class_link.click()
            
            time.sleep(3)  # Allow page to load
            
            # Look for join buttons - you may need to adjust these selectors
            join_buttons = self.driver.find_elements(By.CLASS_NAME, "join-button")
            
            if not join_buttons:
                # Alternative selectors to try
                join_buttons = self.driver.find_elements(By.XPATH, "//button[contains(text(), 'Join')]")
                
            if not join_buttons:
                join_buttons = self.driver.find_elements(By.XPATH, "//a[contains(text(), 'Join')]")
            
            if join_buttons:
                # Click the first available join button
                join_buttons[0].click()
                logger.info("Successfully clicked join button!")
                
                # Wait for class interface to load - reduced time
                time.sleep(2)
                
                return True
            else:
                logger.warning("No available classes found to join")
                return False
                
        except TimeoutException:
            logger.error("Timeout while trying to join class")
            return False
        except Exception as e:
            logger.error(f"Error joining class: {e}")
            return False
    
    def stay_in_class(self, duration_minutes=60):
        """Keep the browser session active for the specified duration"""
        logger.info(f"Staying in class for {duration_minutes} minutes...")
        
        # Convert minutes to seconds
        duration_seconds = duration_minutes * 60
        
        # Keep session alive with periodic activity
        start_time = time.time()
        while time.time() - start_time < duration_seconds:
            try:
                # Refresh the page title to keep session active
                self.driver.execute_script("document.title = document.title;")
                time.sleep(60)  # Check every minute
                
                remaining_time = duration_seconds - (time.time() - start_time)
                if remaining_time > 0:
                    logger.info(f"Remaining time in class: {remaining_time/60:.1f} minutes")
                    
            except Exception as e:
                logger.error(f"Error during class session: {e}")
                break
                
        logger.info("Class session completed")
    
    def cleanup(self):
        """Close browser and cleanup resources"""
        try:
            if self.driver:
                self.driver.quit()
                logger.info("Browser closed successfully")
        except Exception as e:
            logger.error(f"Error during cleanup: {e}")
    
    def join_class_session(self, duration_minutes=60):
        """Complete workflow to join a class session"""
        logger.info("="*50)
        logger.info("Starting automated class joining process...")
        
        try:
            # Setup browser
            if not self.setup_driver():
                return False
            
            # Login
            if not self.login():
                return False
            
            # Join class
            if not self.find_and_join_class():
                return False
            
            # Stay in class
            self.stay_in_class(duration_minutes)
            
            logger.info("Class session completed successfully!")
            return True
            
        except Exception as e:
            logger.error(f"Unexpected error during class session: {e}")
            return False
        finally:
            self.cleanup()

# Global automator instance
automator = ClassAutomator()

def scheduled_class_join():
    """Function to be called by scheduler"""
    logger.info(f"Scheduled class join triggered at {datetime.now()}")
    
    # Create new automator instance for each session
    session_automator = ClassAutomator()
    success = session_automator.join_class_session(config.CLASS_DURATION_MINUTES)
    
    if success:
        logger.info("Scheduled class session completed successfully")
    else:
        logger.error("Scheduled class session failed")

def setup_schedule():
    """Setup class schedule"""
    logger.info("Setting up class schedule...")
    
    # Clear any existing schedule
    schedule.clear()
    
    # Add scheduled times from config
    for class_time in config.CLASS_TIMES:
        schedule.every().day.at(class_time).do(scheduled_class_join)
        logger.info(f"Scheduled class at {class_time}")
    
    logger.info(f"Total {len(config.CLASS_TIMES)} classes scheduled")

def run_scheduler():
    """Run the scheduler continuously"""
    setup_schedule()
    
    logger.info("Class automator scheduler started!")
    logger.info("Press Ctrl+C to stop the scheduler")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Scheduler stopped by user")
    except Exception as e:
        logger.error(f"Scheduler error: {e}")

if __name__ == "__main__":
    # You can run this in different modes:
    
    print("LPU Class Automator")
    print("==================")
    print("1. Test immediately (opens Chrome now)")
    print("2. Run scheduler (waits for scheduled times)")
    print()
    
    choice = input("Choose mode (1 for immediate test, 2 for scheduler, or just press Enter for immediate test): ").strip()
    
    if choice == "2":
        # Mode 1: Run scheduler
        if len(config.CLASS_TIMES) > 0:
            run_scheduler()
        else:
            logger.warning("No class times configured. Please update config.py")
    else:
        # Mode 2: Join class immediately (default)
        print("Starting immediate test...")
        automator = ClassAutomator()
        automator.join_class_session()