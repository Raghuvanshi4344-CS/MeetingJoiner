"""
Emergency Class Joining Script for LPU
====================================
Handles the specific LPU class structure with mi.jsp links
"""

import time
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config import *
from selector_cache import SelectorCache

# Setup logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Initialize cache
cache = SelectorCache()

def find_element_cached(driver, element_name, fallback_selectors=None):
    """Find element using cache first, then fallback selectors"""
    current_url = driver.current_url
    
    # Try cached selector first
    cached_data = cache.get_selector(element_name, current_url)
    if cached_data:
        try:
            selector = cached_data.get("xpath") or cached_data.get("css_selector") or cached_data.get("selector")
            selector_type = cached_data.get("selector_type", "xpath")
            
            logging.info(f"🚀 Using cached selector for {element_name}: {selector}")
            
            if selector_type == "xpath":
                element = driver.find_element(By.XPATH, selector)
            else:
                element = driver.find_element(By.CSS_SELECTOR, selector)
            
            if element.is_displayed():
                logging.info(f"✅ Cached selector worked for {element_name}")
                return element
        except Exception as e:
            logging.warning(f"❌ Cached selector failed for {element_name}: {e}")
            cache.mark_selector_failed(element_name, current_url, selector)
    
    # Fallback to trying multiple selectors
    if fallback_selectors:
        for i, selector in enumerate(fallback_selectors):
            try:
                if selector.startswith('//'):
                    element = driver.find_element(By.XPATH, selector)
                    selector_type = "xpath"
                else:
                    element = driver.find_element(By.CSS_SELECTOR, selector)
                    selector_type = "css_selector"
                
                if element.is_displayed():
                    logging.info(f"✅ Found {element_name} with fallback selector {i+1}: {selector}")
                    
                    # Cache this working selector
                    cache.cache_selector(element_name, current_url, {
                        "selector": selector,
                        "xpath": selector if selector_type == "xpath" else "",
                        "css_selector": selector if selector_type == "css_selector" else "",
                        "selector_type": selector_type,
                        "element_tag": element.tag_name,
                        "success_count": 1,
                        "fail_count": 0
                    })
                    
                    return element
            except:
                continue
    
    return None

def find_elements_cached(driver, element_name, fallback_selectors=None):
    """Find multiple elements using cache"""
    current_url = driver.current_url
    
    # Try cached selector first
    cached_data = cache.get_selector(element_name, current_url)
    if cached_data:
        try:
            selector = cached_data.get("xpath") or cached_data.get("css_selector") or cached_data.get("selector")
            selector_type = cached_data.get("selector_type", "xpath")
            
            logging.info(f"🚀 Using cached selector for multiple {element_name}: {selector}")
            
            if selector_type == "xpath":
                elements = driver.find_elements(By.XPATH, selector)
            else:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
            
            if elements:
                logging.info(f"✅ Cached selector found {len(elements)} {element_name} elements")
                return elements
        except Exception as e:
            logging.warning(f"❌ Cached selector failed for multiple {element_name}: {e}")
            cache.mark_selector_failed(element_name, current_url, selector)
    
    # Fallback to trying multiple selectors
    if fallback_selectors:
        for i, selector in enumerate(fallback_selectors):
            try:
                if selector.startswith('//'):
                    elements = driver.find_elements(By.XPATH, selector)
                    selector_type = "xpath"
                else:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    selector_type = "css_selector"
                
                if elements:
                    logging.info(f"✅ Found {len(elements)} {element_name} with fallback selector {i+1}: {selector}")
                    
                    # Cache this working selector
                    cache.cache_selector(element_name, current_url, {
                        "selector": selector,
                        "xpath": selector if selector_type == "xpath" else "",
                        "css_selector": selector if selector_type == "css_selector" else "",
                        "selector_type": selector_type,
                        "success_count": 1,
                        "fail_count": 0
                    })
                    
                    return elements
            except:
                continue
    
    return []

def emergency_join_class():
    """Emergency function to join any available class"""
    driver = None
    try:
        # Setup Chrome
        chrome_options = webdriver.ChromeOptions()
        if HEADLESS_MODE:
            chrome_options.add_argument('--headless')
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.maximize_window()
        
        # Navigate to class URL
        logging.info(f"Navigating to {CLASS_URL}")
        driver.get(CLASS_URL)
        time.sleep(3)
        
        # Login
        login_success = emergency_login(driver)
        if not login_success:
            logging.error("Login failed")
            return False
            
        # Try to join any available class
        return try_lpu_class_join(driver)
        
    except Exception as e:
        logging.error(f"Emergency join failed: {e}")
        return False
    finally:
        if driver:
            input("Press Enter to close browser...")  # Keep browser open for debugging
            driver.quit()

def emergency_login(driver):
    """Emergency login function"""
    try:
        # Find username field with caching
        username_elem = find_element_cached(driver, "username_field", [
            "//input[@type='text']",
            "//input[@name='username']",
            "//input[@id='username']",
            "#username",
            "input[name='username']"
        ])
        
        if username_elem:
            username_elem.clear()
            username_elem.send_keys(USERNAME)
            logging.info("✅ Username entered using cached/optimized selector")
        
        # Find password field with caching
        password_elem = find_element_cached(driver, "password_field", [
            "//input[@type='password']",
            "//input[@name='password']",
            "//input[@id='password']",
            "#password",
            "input[type='password']"
        ])
        
        if password_elem:
            password_elem.clear()
            password_elem.send_keys(PASSWORD)
            logging.info("✅ Password entered using cached/optimized selector")
        
        # Find login button with caching
        login_button = find_element_cached(driver, "login_button", [
            "//button[@type='submit']",
            "//input[@type='submit']",
            "//button[contains(text(), 'Login')]",
            "//input[@value='Login']",
            "button[type='submit']",
            "input[type='submit']"
        ])
        
        if login_button:
            login_button.click()
            logging.info("✅ Login button clicked using cached/optimized selector")
            time.sleep(5)
            return True
            
    except Exception as e:
        logging.error(f"Login error: {e}")
    return False

def try_lpu_class_join(driver):
    """Try to join LPU classes using timetable awareness and ongoing detection"""
    logging.info("Starting LPU-specific class join with timetable awareness...")
    
    # Method 1: Try timetable-based class detection
    if try_timetable_based_join(driver):
        return True
    
    # Method 2: Try ongoing classes (any green classes)
    if try_ongoing_classes(driver):
        return True
    
    # Method 3: Try any available classes
    if try_any_available_classes(driver):
        return True
        
    logging.warning("All LPU join methods failed")
    return False

def try_timetable_based_join(driver):
    """Try to join classes based on current time and timetable"""
    logging.info("Attempting timetable-based class joining...")
    
    from datetime import datetime
    current_time = datetime.now()
    current_hour = current_time.hour
    current_minute = current_time.minute
    current_time_str = f"{current_hour:02d}:{current_minute:02d}"
    
    logging.info(f"Current time: {current_time_str}")
    
    # Check each class in schedule
    for class_info in CLASS_SCHEDULE:
        actual_start = class_info.get('actual_class_time', class_info['time'])
        duration = class_info.get('duration_minutes', 120)
        description = class_info.get('description', 'Class')
        
        # Calculate if class should be ongoing
        start_hour, start_minute = map(int, actual_start.split(':'))
        start_total_minutes = start_hour * 60 + start_minute
        current_total_minutes = current_hour * 60 + current_minute
        end_total_minutes = start_total_minutes + duration
        
        # Check if we're within class time window
        if start_total_minutes <= current_total_minutes <= end_total_minutes:
            logging.info(f"🎯 Found matching class time: {description} ({actual_start}-{end_total_minutes//60:02d}:{end_total_minutes%60:02d})")
            
            # Try to find and join this class
            if try_find_specific_class(driver, class_info):
                return True
        
        # Also try if we're up to 45 minutes late (ongoing class detection)
        elif start_total_minutes <= current_total_minutes <= (start_total_minutes + 45):
            logging.info(f"⏰ Found ongoing class (late join): {description}")
            if try_find_specific_class(driver, class_info):
                return True
    
    return False

def try_find_specific_class(driver, class_info):
    """Try to find and join a specific class based on class info"""
    description = class_info.get('description', '')
    actual_start = class_info.get('actual_class_time', class_info['time'])
    
    logging.info(f"Looking for class: {description} at {actual_start}")
    
    try:
        # Look for classes with specific subject codes mentioned in your screenshot
        subject_codes = ['CSE322', 'PET513', 'PEA306']
        
        # Method 1: Try mi.jsp links with subject codes
        for subject in subject_codes:
            if try_subject_specific_links(driver, subject):
                return True
        
        # Method 2: Try time-based detection
        if try_time_based_detection(driver, actual_start):
            return True
            
        # Method 3: Try green (ongoing) classes around this time
        if try_green_classes_for_time(driver, actual_start):
            return True
            
    except Exception as e:
        logging.error(f"Error finding specific class: {e}")
    
    return False

def try_subject_specific_links(driver, subject_code):
    """Try to find links for specific subject codes"""
    logging.info(f"Looking for {subject_code} classes...")
    
    try:
        # Look for links containing the subject code
        subject_links = driver.find_elements(By.XPATH, f"//a[contains(@title, '{subject_code}')]")
        
        for link in subject_links:
            try:
                if link.is_displayed():
                    title = link.get_attribute('title')
                    href = link.get_attribute('href')
                    style = link.get_attribute('style') or ''
                    
                    logging.info(f"Found {subject_code} link: {title}")
                    
                    # Prefer green (ongoing) classes
                    priority = 1 if 'green' in style.lower() else 2
                    
                    logging.info(f"Trying {subject_code} class (Priority: {priority})")
                    driver.execute_script("arguments[0].scrollIntoView(true);", link)
                    time.sleep(1)
                    link.click()
                    time.sleep(5)
                    
                    if check_and_join_meeting(driver):
                        logging.info(f"✅ Successfully joined {subject_code} class!")
                        return True
                    else:
                        driver.back()
                        time.sleep(2)
                        
            except Exception as e:
                logging.warning(f"Failed to click {subject_code} link: {e}")
                continue
                
    except Exception as e:
        logging.error(f"Subject-specific search error for {subject_code}: {e}")
    
    return False

def try_ongoing_classes(driver):
    """Try to join any ongoing (green) classes"""
    logging.info("🟢 Looking for ongoing classes with cached selectors...")
    
    # Use cached selectors for faster detection
    ongoing_classes = find_elements_cached(driver, "ongoing_classes", [
        "//a[contains(@style, 'green')]",
        "//a[contains(@style, 'background: green')]",
        "//a[contains(@style, 'background-color: green')]",
        "a[style*='green']",
        ".fc-event[style*='green']"
    ])
    
    logging.info(f"Found {len(ongoing_classes)} ongoing classes")
    
    for i, green_class in enumerate(ongoing_classes):
        try:
            if green_class.is_displayed():
                title = green_class.get_attribute('title')
                href = green_class.get_attribute('href')
                
                logging.info(f"🟢 Trying cached ongoing class {i+1}: {title}")
                
                driver.execute_script("arguments[0].scrollIntoView(true);", green_class)
                time.sleep(0.5)  # Reduced wait time due to caching
                green_class.click()
                time.sleep(3)
                
                if check_and_join_meeting(driver):
                    logging.info("✅ Successfully joined ongoing class!")
                    return True
                else:
                    driver.back()
                    time.sleep(1)
                    
        except Exception as e:
            logging.warning(f"Failed to join ongoing class {i+1}: {e}")
            continue
    
    return False

def try_any_available_classes(driver):
    """Try any available classes with caching"""
    logging.info("🔍 Comprehensive cached search for any available classes...")
    
    # Use cached selectors for much faster detection
    class_patterns = [
        ("mi_jsp_links", ["//a[contains(@href, 'mi.jsp')]", "a[href*='mi.jsp']"]),
        ("lecture_links", ["//a[contains(@title, 'Lecture')]", "a[title*='Lecture']"]),
        ("cse_classes", ["//a[contains(@title, 'CSE')]", "a[title*='CSE']"]),
        ("pet_classes", ["//a[contains(@title, 'PET')]", "a[title*='PET']"]),
        ("pea_classes", ["//a[contains(@title, 'PEA')]", "a[title*='PEA']"]),
        ("fc_events", ["//a[contains(@class, 'fc-event')]", "a.fc-event"])
    ]
    
    all_found_links = []
    
    # Fast cached detection for each pattern
    for pattern_name, selectors in class_patterns:
        links = find_elements_cached(driver, pattern_name, selectors)
        all_found_links.extend(links)
        logging.info(f"Found {len(links)} links for {pattern_name}")
    
    # Remove duplicates quickly
    unique_links = []
    seen_hrefs = set()
    for link in all_found_links:
        href = link.get_attribute('href')
        if href and href not in seen_hrefs:
            unique_links.append(link)
            seen_hrefs.add(href)
    
    logging.info(f"⚡ Found {len(unique_links)} unique class links using cached selectors")
    
    # Sort by priority (green first, then others)
    def link_priority(link):
        style = link.get_attribute('style') or ''
        title = link.get_attribute('title') or ''
        
        # High priority: green ongoing classes
        if 'green' in style.lower():
            return 1
        # Medium priority: classes with subject codes in title
        elif any(code in title for code in ['CSE322', 'PET513', 'PEA306']):
            return 2
        # Low priority: other classes
        else:
            return 3
    
    unique_links.sort(key=link_priority)
    
    # Try each link
    for i, link in enumerate(unique_links):
        try:
            if link.is_displayed():
                title = link.get_attribute('title')
                href = link.get_attribute('href')
                priority = link_priority(link)
                
                logging.info(f"Trying class {i+1}/{len(unique_links)} (Priority {priority}): {title}")
                
                driver.execute_script("arguments[0].scrollIntoView(true);", link)
                time.sleep(1)
                link.click()
                time.sleep(5)
                
                if check_and_join_meeting(driver):
                    logging.info(f"✅ Successfully joined class: {title}")
                    return True
                else:
                    driver.back()
                    time.sleep(2)
                    
        except Exception as e:
            logging.warning(f"Failed to try class {i+1}: {e}")
            continue
                
    return False

def try_time_based_detection(driver, target_time):
    """Try to find classes based on time slots"""
    logging.info(f"Looking for classes at time: {target_time}")
    
    # This would need more specific implementation based on how LPU displays time
    # For now, we'll use the comprehensive search
    return False

def try_green_classes_for_time(driver, target_time):
    """Try to find green classes around specific time"""
    logging.info(f"Looking for green classes around {target_time}")
    
    # Similar to try_ongoing_classes but time-aware
    return try_ongoing_classes(driver)

def check_and_join_meeting(driver):
    """Check if we're on join page and try to join"""
    logging.info("Checking for join button on current page...")
    
    try:
        # Wait a moment for page to load
        time.sleep(3)
        
        # Look for various join button patterns
        join_selectors = [
            "//button[contains(text(), 'Join')]",
            "//input[@value='Join']",
            "//button[@value='Join']", 
            "//a[contains(text(), 'Join')]",
            "//button[contains(@onclick, 'join')]",
            "//input[contains(@onclick, 'join')]",
            "//button[@type='submit']",
            "//input[@type='submit']"
        ]
        
        for selector in join_selectors:
            try:
                join_button = driver.find_element(By.XPATH, selector)
                if join_button.is_displayed():
                    logging.info(f"Found join button with selector: {selector}")
                    logging.info(f"Button text: {join_button.text}")
                    
                    # Scroll to button and click
                    driver.execute_script("arguments[0].scrollIntoView(true);", join_button)
                    time.sleep(1)
                    join_button.click()
                    logging.info("Join button clicked!")
                    time.sleep(5)
                    
                    # Check if we successfully joined
                    if check_if_in_meeting(driver):
                        return True
                    
            except:
                continue
        
        # If no join button found, log page details for debugging
        logging.info("No join button found. Page details:")
        logging.info(f"Current URL: {driver.current_url}")
        logging.info(f"Page title: {driver.title}")
        
        # Log some page content for debugging
        try:
            page_text = driver.page_source[:1000]  # First 1000 chars
            logging.info(f"Page content preview: {page_text}")
        except:
            pass
            
    except Exception as e:
        logging.error(f"Join check error: {e}")
    
    return False

def check_if_in_meeting(driver):
    """Check if we successfully joined a meeting"""
    meeting_indicators = [
        "microphone", "camera", "participants", "chat", 
        "leave meeting", "end meeting", "join audio",
        "mute", "unmute", "video", "screen share"
    ]
    
    try:
        # Check URL for meeting indicators
        current_url = driver.current_url.lower()
        if any(indicator in current_url for indicator in ['meeting', 'conference', 'session']):
            logging.info(f"Meeting URL detected: {current_url}")
            return True
        
        # Check page content
        page_text = driver.page_source.lower()
        for indicator in meeting_indicators:
            if indicator in page_text:
                logging.info(f"Meeting indicator found: {indicator}")
                return True
                
        # Check for specific meeting page elements
        meeting_elements = [
            "//button[contains(text(), 'Leave')]",
            "//*[contains(text(), 'microphone')]",
            "//*[contains(text(), 'camera')]", 
            "//*[contains(text(), 'participants')]"
        ]
        
        for selector in meeting_elements:
            try:
                if driver.find_element(By.XPATH, selector):
                    logging.info(f"Meeting element found: {selector}")
                    return True
            except:
                continue
                
    except Exception as e:
        logging.error(f"Meeting check error: {e}")
    
    return False

if __name__ == "__main__":
    logging.info("Starting LPU emergency class join...")
    success = emergency_join_class()
    if success:
        logging.info("✅ Successfully joined a class!")
    else:
        logging.error("❌ Failed to join any class")
