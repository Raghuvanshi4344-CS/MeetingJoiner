"""
Generic Class Joining Script
============================
Works with any website using configuration-based selectors
"""

import time
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import *

logging.basicConfig(level=getattr(logging, LOG_LEVEL), format='%(asctime)s - %(levelname)s - %(message)s')

def generic_join_class():
    """Generic function to join classes on any website"""
    driver = None
    try:
        chrome_options = webdriver.ChromeOptions()
        if HEADLESS_MODE:
            chrome_options.add_argument('--headless')
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.maximize_window()
        
        logging.info(f"🌐 Navigating to {CLASS_URL}")
        driver.get(CLASS_URL)
        time.sleep(3)
        
        # Generic login
        if not generic_login(driver):
            logging.error("❌ Login failed")
            return False
            
        # Generic navigation to classes
        if not navigate_to_classes(driver):
            logging.error("❌ Failed to navigate to classes")
            return False
            
        # Generic class joining
        return try_generic_class_join(driver)
        
    except Exception as e:
        logging.error(f"❌ Generic join failed: {e}")
        return False
    finally:
        if driver:
            input("Press Enter to close browser...")
            driver.quit()

def generic_login(driver):
    """Generic login using configuration selectors"""
    try:
        # Find username field using alternative selectors
        username_elem = find_element_by_alternatives(driver, 'username_field', ALTERNATIVE_SELECTORS.get('username_field', []))
        if username_elem:
            username_elem.clear()
            username_elem.send_keys(USERNAME)
            logging.info("✅ Username entered")
        
        # Find password field
        password_elem = find_element_by_alternatives(driver, 'password_field', ALTERNATIVE_SELECTORS.get('password_field', []))
        if password_elem:
            password_elem.clear()
            password_elem.send_keys(PASSWORD)
            logging.info("✅ Password entered")
        
        # Find login button
        login_button = find_element_by_alternatives(driver, 'login_button', ALTERNATIVE_SELECTORS.get('login_button', []))
        if login_button:
            login_button.click()
            logging.info("✅ Login clicked")
            time.sleep(5)
            return True
            
    except Exception as e:
        logging.error(f"❌ Generic login error: {e}")
    return False

def navigate_to_classes(driver):
    """Generic navigation to classes using configuration"""
    try:
        # Try to find navigation to classes/meetings
        nav_texts = ALTERNATIVE_SELECTORS.get('view_class_link', ['View Class', 'Classes', 'Meetings'])
        
        for nav_text in nav_texts:
            try:
                nav_element = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.XPATH, f"//*[contains(text(), '{nav_text}')]"))
                )
                logging.info(f"✅ Found navigation: {nav_text}")
                nav_element.click()
                time.sleep(5)
                return True
            except:
                continue
                
        # Check if already on classes page
        if check_for_classes_on_page(driver):
            logging.info("✅ Already on classes page")
            return True
            
        logging.warning("❌ Could not navigate to classes")
        return False
        
    except Exception as e:
        logging.error(f"Navigation error: {e}")
        return False

def find_element_by_alternatives(driver, element_name, alternatives):
    """Find element using alternative selectors"""
    primary_selector = SELECTORS.get(element_name)
    
    # Try primary selector first
    if primary_selector:
        try:
            if primary_selector.startswith('//'):
                element = driver.find_element(By.XPATH, primary_selector)
            else:
                element = driver.find_element(By.CSS_SELECTOR, primary_selector)
            if element.is_displayed():
                return element
        except:
            pass
    
    # Try alternatives
    for selector in alternatives:
        try:
            if selector.startswith('//'):
                element = driver.find_element(By.XPATH, selector)
            else:
                element = driver.find_element(By.CSS_SELECTOR, selector)
            if element.is_displayed():
                logging.info(f"✅ Found {element_name} with alternative: {selector}")
                return element
        except:
            continue
    
    return None

def check_for_classes_on_page(driver):
    """Check if there are classes visible on current page"""
    class_indicators = [
        'class', 'meeting', 'lecture', 'session', 'course',
        'join', 'enter', 'calendar', 'schedule'
    ]
    
    try:
        page_text = driver.page_source.lower()
        for indicator in class_indicators:
            if indicator in page_text:
                return True
    except:
        pass
    return False

def try_generic_class_join(driver):
    """Generic class joining logic"""
    logging.info("🎯 Starting generic class detection...")
    
    # Method 1: Try configured selectors
    if try_configured_selectors(driver):
        return True
    
    # Method 2: Try emergency selectors
    if try_emergency_selectors(driver):
        return True
        
    # Method 3: Try brute force
    if try_brute_force_join(driver):
        return True
        
    logging.warning("❌ All generic methods failed")
    return False

def try_configured_selectors(driver):
    """Try selectors from configuration"""
    logging.info("⚙️ Trying configured selectors...")
    
    # Try direct class/lecture links
    for selector_name, selector in SELECTORS.items():
        if 'class' in selector_name.lower() or 'lecture' in selector_name.lower():
            try:
                elements = []
                if selector.startswith('//'):
                    elements = driver.find_elements(By.XPATH, selector)
                else:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                
                for element in elements:
                    if element.is_displayed():
                        logging.info(f"🎯 Trying configured selector: {selector_name}")
                        element.click()
                        time.sleep(5)
                        
                        if handle_generic_join_process(driver):
                            return True
                        else:
                            driver.back()
                            time.sleep(2)
            except:
                continue
    
    return False

def try_emergency_selectors(driver):
    """Try emergency selectors"""
    logging.info("🆘 Trying emergency selectors...")
    
    for selector in EMERGENCY_SELECTORS:
        try:
            elements = driver.find_elements(By.XPATH, selector)
            for element in elements:
                if element.is_displayed():
                    logging.info(f"🆘 Trying emergency selector: {selector}")
                    element.click()
                    time.sleep(5)
                    
                    if handle_generic_join_process(driver):
                        return True
                    else:
                        driver.back()
                        time.sleep(2)
        except:
            continue
    
    return False

def try_brute_force_join(driver):
    """Brute force approach - try all clickable elements"""
    logging.info("💪 Trying brute force approach...")
    
    join_keywords = ['join', 'enter', 'start', 'class', 'meeting', 'lecture']
    
    try:
        # Find all clickable elements
        clickable_elements = driver.find_elements(By.XPATH, "//*[@href or @onclick or @role='button' or self::button or self::a]")
        
        for element in clickable_elements:
            try:
                if element.is_displayed():
                    text = (element.text + element.get_attribute('title') + element.get_attribute('href', '')).lower()
                    
                    if any(keyword in text for keyword in join_keywords):
                        logging.info(f"💪 Trying brute force element: {text[:50]}")
                        element.click()
                        time.sleep(5)
                        
                        if handle_generic_join_process(driver):
                            return True
                        else:
                            driver.back()
                            time.sleep(2)
            except:
                continue
                
    except Exception as e:
        logging.error(f"Brute force error: {e}")
    
    return False

def handle_generic_join_process(driver):
    """Generic join process handling"""
    # Look for join button
    join_alternatives = ALTERNATIVE_SELECTORS.get('join_button_class', [])
    join_button = find_element_by_alternatives(driver, 'join_button_class', join_alternatives)
    
    if join_button:
        logging.info("✅ Found join button")
        join_button.click()
        time.sleep(5)
        
        # Handle audio dialog if configured
        if AUDIO_JOIN_OPTION == 'listen_only':
            handle_generic_audio_dialog(driver)
        
        return check_if_joined(driver)
    
    return False

def handle_generic_audio_dialog(driver):
    """Generic audio dialog handling"""
    try:
        # Look for "Listen only" option
        listen_alternatives = ALTERNATIVE_SELECTORS.get('listen_only_button', [])
        listen_button = find_element_by_alternatives(driver, 'listen_only_button', listen_alternatives)
        
        if listen_button:
            logging.info("🎧 Found listen only option")
            listen_button.click()
            time.sleep(3)
    except:
        pass

def check_if_joined(driver):
    """Generic check if joined successfully"""
    success_indicators = [
        'meeting', 'conference', 'participants', 'microphone',
        'camera', 'chat', 'leave', 'mute', 'video'
    ]
    
    try:
        page_content = driver.page_source.lower()
        found = [indicator for indicator in success_indicators if indicator in page_content]
        
        if found:
            logging.info(f"✅ Join success indicators: {found}")
            return True
    except:
        pass
    
    return False

if __name__ == "__main__":
    logging.info("🚀 Starting generic class join...")
    success = generic_join_class()
    if success:
        logging.info("🎉 Successfully joined a class!")
    else:
        logging.error("❌ Failed to join any class")
