"""
Generic Class Joining Script
============================
Works with any website using configuration-based selectors
"""

import time
import logging
import schedule
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import *

logging.basicConfig(level=getattr(logging, LOG_LEVEL), format='%(asctime)s - %(levelname)s - %(message)s')

# ===== TIME CALCULATION FUNCTIONS =====

def get_current_time():
    """Get current time in HH:MM format"""
    return datetime.now().strftime("%H:%M")

def get_current_datetime():
    """Get current datetime object"""
    return datetime.now()

def parse_time_string(time_str):
    """Parse time string (HH:MM) to datetime object for today"""
    current_date = datetime.now().date()
    time_obj = datetime.strptime(time_str, "%H:%M").time()
    return datetime.combine(current_date, time_obj)

def calculate_login_time(class_time_str, minutes_before=2):
    """Calculate login time (X minutes before class)"""
    class_time = parse_time_string(class_time_str)
    login_time = class_time - timedelta(minutes=minutes_before)
    return login_time.strftime("%H:%M")

def is_time_to_login(class_time_str, minutes_before=2):
    """Check if it's time to login (X minutes before class)"""
    current_time = get_current_datetime()
    class_time = parse_time_string(class_time_str)
    login_time = class_time - timedelta(minutes=minutes_before)
    
    # Check if current time is at or after login time but before class time
    return login_time <= current_time < class_time

def is_class_time(class_time_str):
    """Check if it's exactly class time or after"""
    current_time = get_current_datetime()
    class_time = parse_time_string(class_time_str)
    return current_time >= class_time

def time_until_class(class_time_str):
    """Get time remaining until class in seconds"""
    current_time = get_current_datetime()
    class_time = parse_time_string(class_time_str)
    time_diff = class_time - current_time
    return max(0, time_diff.total_seconds())

def time_until_login(class_time_str, minutes_before=2):
    """Get time remaining until login time in seconds"""
    current_time = get_current_datetime()
    class_time = parse_time_string(class_time_str)
    login_time = class_time - timedelta(minutes=minutes_before)
    time_diff = login_time - current_time
    return max(0, time_diff.total_seconds())

def format_time_remaining(seconds):
    """Format seconds into human readable time (e.g., '1h 16m 30s')"""
    if seconds <= 0:
        return "0s"
    
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)
    
    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if seconds > 0:
        parts.append(f"{seconds}s")
    
    return " ".join(parts)

def get_today_schedule():
    """Get today's class schedule"""
    current_day = datetime.now().weekday()  # 0=Monday, 6=Sunday
    
    if current_day not in ACTIVE_DAYS:
        logging.info(f"📅 Today is not a class day. Active days: {ACTIVE_DAYS}")
        return []
    
    return CLASS_SCHEDULE

def get_next_class_day():
    """Get the next day when classes are scheduled"""
    current_day = datetime.now().weekday()  # 0=Monday, 6=Sunday
    
    # Look for the next active day
    for i in range(1, 8):  # Check next 7 days
        next_day = (current_day + i) % 7
        if next_day in ACTIVE_DAYS:
            return next_day, i  # Return day of week and days from now
    
    # If no active days found (shouldn't happen with our config), default to Monday
    return 0, 7 - current_day if current_day != 6 else 1

def get_time_until_next_class_day():
    """Calculate seconds until the next class day starts"""
    current_time = get_current_datetime()
    next_day, days_ahead = get_next_class_day()
    
    # Calculate next class day at midnight
    next_class_date = current_time.date() + timedelta(days=days_ahead)
    next_class_datetime = datetime.combine(next_class_date, datetime.min.time().replace(hour=8, minute=30))  # 8:30 AM
    
    # Get the first class of that day
    next_day_schedule = []
    for class_info in CLASS_SCHEDULE:
        class_applies_to_day = False
        
        if 'day' in class_info:
            if class_info['day'] == next_day:
                class_applies_to_day = True
        elif 'days' in class_info:
            if next_day in class_info['days']:
                class_applies_to_day = True
        else:
            if next_day in ACTIVE_DAYS:
                class_applies_to_day = True
        
        if class_applies_to_day:
            next_day_schedule.append(class_info)
    
    if next_day_schedule:
        # Find the earliest class for that day
        earliest_class = min(next_day_schedule, key=lambda x: x['actual_class_time'])
        earliest_time = parse_time_string(earliest_class['actual_class_time'])
        next_class_datetime = datetime.combine(next_class_date, earliest_time.time())
        # Subtract 2 minutes for login time
        login_datetime = next_class_datetime - timedelta(minutes=2)
        
        seconds_until = (login_datetime - current_time).total_seconds()
        return max(0, seconds_until), login_datetime
    
    return 0, next_class_datetime

def get_next_class():
    """Get the next upcoming class for today"""
    current_time = get_current_datetime()
    current_day = current_time.weekday()  # 0=Monday, 6=Sunday
    today_schedule = get_today_schedule()
    
    # Filter classes for today
    today_classes = []
    for class_info in today_schedule:
        # Check if class is scheduled for today
        class_applies_today = False
        
        if 'day' in class_info:
            # Single day specification
            if class_info['day'] == current_day:
                class_applies_today = True
        elif 'days' in class_info:
            # Multiple days specification
            if current_day in class_info['days']:
                class_applies_today = True
        else:
            # No day specification, apply to all active days
            if current_day in ACTIVE_DAYS:
                class_applies_today = True
        
        if class_applies_today:
            today_classes.append(class_info)
    
    # Find next class - prioritize classes that haven't started yet, then ongoing classes
    upcoming_classes = []
    ongoing_classes = []
    
    for class_info in today_classes:
        class_time = parse_time_string(class_info["actual_class_time"])
        class_end = class_time + timedelta(minutes=class_info["duration_minutes"])
        
        if current_time < class_time:
            # Class hasn't started yet
            upcoming_classes.append((class_info, class_time))
        elif current_time < class_end:
            # Class is currently ongoing
            ongoing_classes.append((class_info, class_time))
    
    # Sort both lists by start time
    upcoming_classes.sort(key=lambda x: x[1])
    ongoing_classes.sort(key=lambda x: x[1])
    
    # Logic: If there are ongoing classes, join the earliest ongoing class first
    # Only look at upcoming classes if no ongoing classes exist
    if ongoing_classes:
        return ongoing_classes[0][0]
    elif upcoming_classes:
        return upcoming_classes[0][0]
    
    return None

# ===== SCHEDULER FUNCTIONS =====

def create_driver():
    """Create and return a Chrome WebDriver instance"""
    chrome_options = webdriver.ChromeOptions()
    if HEADLESS_MODE:
        chrome_options.add_argument('--headless')
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    return driver

def scheduled_class_join():
    """Main automated class joining function with early login and wait"""
    logging.info("🚀 Starting scheduled class join process...")
    
    # Get next class
    next_class = get_next_class()
    if not next_class:
        logging.info("📅 No upcoming classes today or all classes have ended")
        return False
    
    class_time = next_class["actual_class_time"]
    login_time = calculate_login_time(class_time, 2)  # 2 minutes before
    
    logging.info(f"📚 Next class: {next_class['description']}")
    logging.info(f"⏰ Class time: {class_time}")
    logging.info(f"🔐 Login time: {login_time}")
    
    # Wait until it's time to login (2 minutes before class) - unless we're already past that time
    if not is_time_to_login(class_time, 2) and not is_class_time(class_time):
        while not is_time_to_login(class_time, 2):
            current_time = get_current_time()
            login_seconds_remaining = time_until_login(class_time, 2)
            
            logging.info(f"⏳ Current time: {current_time}, login in {format_time_remaining(login_seconds_remaining)} at {login_time}")
            
            if login_seconds_remaining > 60:  # More than 1 minute to wait
                time.sleep(60)  # Check every minute
            else:
                time.sleep(10)  # Check every 10 seconds when close
    else:
        logging.info(f"🚨 Already past login time or class time - starting immediately!")
    
    # Time to login! (2 minutes before class)
    logging.info(f"🔐 Time to login! Current time: {get_current_time()}")
    
    # Start browser and login
    driver = None
    try:
        driver = create_driver()
        
        logging.info(f"🌐 Navigating to {CLASS_URL}")
        driver.get(CLASS_URL)
        time.sleep(3)
        
        # Login 2 minutes before class
        if not generic_login(driver):
            logging.error("❌ Login failed")
            return False
        
        # Navigate to classes page
        if not navigate_to_classes(driver):
            logging.error("❌ Failed to navigate to classes")
            return False
        
        # Wait until actual class time (unless we're already past it)
        if not is_class_time(class_time):
            logging.info(f"⏰ Logged in early, waiting until {class_time} to reload and join...")
            while not is_class_time(class_time):
                current_time = get_current_time()
                seconds_remaining = time_until_class(class_time)
                
                logging.info(f"⏳ Waiting for class time... Current: {current_time}, Class: {class_time} (in {format_time_remaining(seconds_remaining)})")
                
                if seconds_remaining > 30:
                    time.sleep(10)  # Check every 10 seconds
                else:
                    logging.info(f"🔥 Almost class time! {format_time_remaining(seconds_remaining)} remaining...")
                    time.sleep(1)  # Check every second when very close
        else:
            logging.info(f"🚨 Already past class time - joining immediately!")
        
        # It's class time! Reload page and check for class availability
        logging.info(f"🕐 Class time reached! {get_current_time()} - Checking for class availability...")
        
        # Keep reloading every 5 seconds until class becomes available
        max_wait_time = 600  # 10 minutes max wait for class to start
        start_wait_time = get_current_datetime()
        
        while True:
            current_wait_time = get_current_datetime()
            elapsed_wait = (current_wait_time - start_wait_time).total_seconds()
            
            if elapsed_wait > max_wait_time:
                logging.error(f"❌ Class didn't start after {max_wait_time/60} minutes of waiting")
                break
            
            logging.info(f"🔄 Reloading page to check class status... (waited {int(elapsed_wait)}s)")
            driver.refresh()
            time.sleep(3)
            
            # Try to join the class
            success = attempt_to_join_class(driver)
            
            if success:
                logging.info("✅ Successfully joined class!")
                break
            else:
                logging.info("🔴 Class appears to be red/not started yet - waiting 5 seconds before retry...")
                time.sleep(5)
        
        # If we broke out of the loop, success variable contains the result
        
        if success:
            logging.info("🎉 Successfully joined class!")
            # Calculate exact end time based on actual class start time
            class_start_time = parse_time_string(next_class["actual_class_time"])
            class_end_time = class_start_time + timedelta(minutes=next_class["duration_minutes"])
            current_time_joined = get_current_datetime()
            
            # Calculate remaining time from now until class should end
            remaining_duration_seconds = (class_end_time - current_time_joined).total_seconds()
            remaining_duration_seconds = max(0, remaining_duration_seconds)  # Don't go negative
            
            logging.info(f"📚 Class started at {next_class['actual_class_time']}, ends at {class_end_time.strftime('%H:%M')}")
            logging.info(f"📚 Staying in class for {int(remaining_duration_seconds/60)} more minutes...")
            
            # Break the wait into 5-minute intervals for monitoring
            check_interval = 300  # 5 minutes
            total_waited = 0
            
            while total_waited < remaining_duration_seconds:
                remaining_time = remaining_duration_seconds - total_waited
                wait_time = min(check_interval, remaining_time)
                
                time.sleep(wait_time)
                total_waited += wait_time
                
                remaining_minutes = (remaining_duration_seconds - total_waited) // 60
                logging.info(f"📚 Still in class... {remaining_minutes} minutes remaining")
                
                # Check if there's a next class starting soon or now
                current_time_now = get_current_datetime()
                
                # Get the next class that starts AFTER the current class ends
                current_class_end_time = parse_time_string(next_class["actual_class_time"]) + timedelta(minutes=next_class["duration_minutes"])
                
                # Look for classes that start at or after the current class ends
                today_schedule = get_today_schedule()
                current_day = current_time_now.weekday()
                
                next_classes_after_current = []
                for class_info in today_schedule:
                    # Check if class applies to today
                    class_applies_today = False
                    if 'day' in class_info:
                        if class_info['day'] == current_day:
                            class_applies_today = True
                    elif 'days' in class_info:
                        if current_day in class_info['days']:
                            class_applies_today = True
                    else:
                        if current_day in ACTIVE_DAYS:
                            class_applies_today = True
                    
                    if class_applies_today and class_info != next_class:
                        class_start_time = parse_time_string(class_info["actual_class_time"])
                        if class_start_time >= current_class_end_time:
                            next_classes_after_current.append((class_info, class_start_time))
                
                # Sort by start time and get the earliest one
                if next_classes_after_current:
                    next_classes_after_current.sort(key=lambda x: x[1])
                    next_upcoming_class = next_classes_after_current[0][0]
                    next_class_time = next_classes_after_current[0][1]
                    time_to_next_class = (next_class_time - current_time_now).total_seconds()
                    
                    if time_to_next_class <= 0:  # Next class should have started already
                        logging.info(f"🚨 Next class '{next_upcoming_class['description']}' should have started! Exiting immediately!")
                        break
                    elif time_to_next_class <= 120:  # Next class within 2 minutes
                        logging.info(f"🚀 Next class '{next_upcoming_class['description']}' starts in {int(time_to_next_class/60)} minutes - exiting current class early!")
                        break
                    elif time_to_next_class <= 300:  # Next class within 5 minutes
                        logging.info(f"⏰ Next class '{next_upcoming_class['description']}' starts in {int(time_to_next_class/60)} minutes - will exit soon")
                
                # Check if class ended early by monitoring URL
                try:
                    current_url = driver.current_url.lower()
                    if "login" in current_url or "signin" in current_url:
                        logging.info("🚪 Class appears to have ended early - exited automatically")
                        break
                except:
                    pass
            
            logging.info("🏁 Class duration completed")
        else:
            logging.error("❌ Failed to join class after all attempts")
        
        return success
        
    except Exception as e:
        logging.error(f"❌ Error in scheduled class join: {e}")
        return False
    finally:
        if driver:
            try:
                driver.quit()
            except:
                pass

def attempt_to_join_class(driver):
    """Attempt to find and join an available class"""
    max_attempts = 1  # Reduced since we'll be called in a loop
    
    for attempt in range(1, max_attempts + 1):
        logging.info(f"🔍 Checking for available classes...")
        
        try:
            # Save screenshot for debugging
            driver.save_screenshot(f"class_check_{get_current_time().replace(':', '')}.png")
            
            # First try to join - if successful, class is available
            if try_generic_class_join(driver):
                logging.info("✅ Successfully joined a class!")
                return True
            
            # If join failed, check if there are any classes visible but not joinable (red)
            page_source = driver.page_source.lower()
            
            # Look for specific indicators that classes exist but aren't ready
            red_indicators = [
                'class="red"', 'style="color: red"', 'color:red', 
                'not started', 'scheduled', 'waiting to start',
                'class not active', 'disabled'
            ]
            
            has_red_indicators = any(indicator in page_source for indicator in red_indicators)
            
            # Also check if there are any class elements visible at all
            has_classes = any(word in page_source for word in [
                'ongoing', 'class', 'meeting', 'lecture', 'session'
            ])
            
            if has_red_indicators and has_classes:
                logging.info("🔴 Found specific red/not-started class indicators")
                return False
            elif not has_classes:
                logging.info("❌ No classes found on the page")
                return False
            else:
                logging.info("⚠️ Classes found but couldn't join - may be a different issue")
                return False
        
        except Exception as e:
            logging.error(f"❌ Error while checking for classes: {e}")
            return False
    
    return False

def continuous_scheduler():
    """Continuous scheduler that runs all day"""
    logging.info("🤖 Starting continuous class scheduler...")
    logging.info(f"📅 Today's schedule: {CLASS_SCHEDULE}")
    
    while True:
        try:
            current_time = get_current_time()
            next_class = get_next_class()
            
            if next_class:
                class_time = next_class["actual_class_time"]
                login_time = calculate_login_time(class_time, 2)
                
                # Calculate exact time remaining
                login_seconds_remaining = time_until_login(class_time, 2)
                class_seconds_remaining = time_until_class(class_time)
                
                logging.info(f"⏰ Current time: {current_time}")
                logging.info(f"📚 Next class: {next_class['description']} at {class_time}")
                logging.info(f"🔐 Will login at: {login_time} (in {format_time_remaining(login_seconds_remaining)})")
                logging.info(f"🕐 Class starts in: {format_time_remaining(class_seconds_remaining)}")
                
                # Check if it's time for this class
                if is_time_to_login(class_time, 2) or is_class_time(class_time):
                    logging.info("🚀 Time to start class joining process!")
                    success = scheduled_class_join()
                    
                    if success:
                        logging.info("✅ Class completed successfully!")
                    else:
                        logging.error("❌ Class joining failed")
                    
                    # Check if there's another class soon 
                    current_time_after_class = get_current_datetime()
                    next_class_after = get_next_class()
                    
                    if next_class_after:
                        next_class_time = parse_time_string(next_class_after["actual_class_time"])
                        time_to_next = (next_class_time - current_time_after_class).total_seconds()
                        login_time_next = next_class_time - timedelta(minutes=2)
                        time_to_login_next = (login_time_next - current_time_after_class).total_seconds()
                        
                        logging.info(f"🔍 Next class: {next_class_after['description']} at {next_class_after['actual_class_time']}")
                        logging.info(f"⏰ Time to next class: {format_time_remaining(time_to_next)}")
                        logging.info(f"🔐 Time to login: {format_time_remaining(time_to_login_next)}")
                        
                        if time_to_login_next <= 0:
                            # We're past login time for next class - start immediately!
                            logging.info("🚨 Already past login time for next class - starting immediately!")
                            continue
                        elif time_to_login_next <= 300:  # Login time within 5 minutes
                            logging.info(f"🔄 Next class login soon - checking every 5 seconds...")
                            time.sleep(5)  # 5 second check when class is soon
                        elif time_to_next <= 1800:  # Next class within 30 minutes
                            logging.info(f"🔄 Next class coming up - checking every 30 seconds...")
                            time.sleep(30)  # 30 second check when moderately close
                        else:
                            logging.info("⏳ Next class is far away - checking in 2 minutes...")
                            time.sleep(120)  # 2 minute check when far away
                    else:
                        # No more classes today - calculate time until next class day
                        seconds_until_next, next_login_time = get_time_until_next_class_day()
                        
                        if seconds_until_next > 3600:  # More than 1 hour
                            hours_until = seconds_until_next / 3600
                            logging.info(f"📅 No more classes today. Next class is {format_time_remaining(seconds_until_next)} away at {next_login_time.strftime('%Y-%m-%d %H:%M:%S')}")
                            
                            if hours_until > 12:  # More than 12 hours - wait in larger chunks
                                logging.info(f"⏳ Long wait ahead - checking again in 2 hours...")
                                time.sleep(7200)  # 2 hours
                            elif hours_until > 4:  # More than 4 hours - wait 1 hour
                                logging.info(f"⏳ Several hours until next class - checking again in 1 hour...")
                                time.sleep(3600)  # 1 hour
                            else:  # Less than 4 hours - wait 30 minutes
                                logging.info(f"⏳ Next class approaching - checking again in 30 minutes...")
                                time.sleep(1800)  # 30 minutes
                        else:
                            # Less than 1 hour until next class day
                            logging.info(f"🔄 Next class day starting soon in {format_time_remaining(seconds_until_next)} - checking every 2 minutes...")
                            time.sleep(120)  # 2 minutes
                else:
                    # Not time yet, wait and check again with smart intervals
                    if login_seconds_remaining > 1800:  # More than 30 minutes
                        logging.info(f"⏳ Next check in 10 minutes...")
                        time.sleep(600)  # Wait 10 minutes
                    elif login_seconds_remaining > 300:  # More than 5 minutes
                        logging.info(f"⏳ Getting closer, next check in 2 minutes...")
                        time.sleep(120)  # Wait 2 minutes
                    elif login_seconds_remaining > 60:  # More than 1 minute
                        logging.info(f"⏳ Almost time, next check in 30 seconds...")
                        time.sleep(30)  # Wait 30 seconds
                    else:
                        logging.info(f"⏳ Very close, checking again in 10 seconds...")
                        time.sleep(10)  # Wait 10 seconds
            else:
                # No more classes today - calculate time until next class day
                seconds_until_next, next_login_time = get_time_until_next_class_day()
                
                if seconds_until_next > 3600:  # More than 1 hour
                    hours_until = seconds_until_next / 3600
                    logging.info(f"📅 No more classes today. Next class is {format_time_remaining(seconds_until_next)} away at {next_login_time.strftime('%Y-%m-%d %H:%M:%S')}")
                    
                    if hours_until > 12:  # More than 12 hours - wait in larger chunks
                        logging.info(f"⏳ Long wait ahead - checking again in 2 hours...")
                        time.sleep(7200)  # 2 hours
                    elif hours_until > 4:  # More than 4 hours - wait 1 hour
                        logging.info(f"⏳ Several hours until next class - checking again in 1 hour...")
                        time.sleep(3600)  # 1 hour
                    else:  # Less than 4 hours - wait 30 minutes
                        logging.info(f"⏳ Next class approaching - checking again in 30 minutes...")
                        time.sleep(1800)  # 30 minutes
                else:
                    # Less than 1 hour until next class day
                    logging.info(f"🔄 Next class day starting soon in {format_time_remaining(seconds_until_next)} - checking every 2 minutes...")
                    time.sleep(120)  # 2 minutes
                
        except KeyboardInterrupt:
            logging.info("🛑 Scheduler stopped by user")
            break
        except Exception as e:
            logging.error(f"❌ Error in scheduler: {e}")
            logging.info("⏳ Waiting 2 minutes before retry...")
            time.sleep(120)

# ===== EXISTING FUNCTIONS =====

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
    logging.info("🔍 Looking for join button after clicking on class...")
    
    # Wait for page to load
    time.sleep(3)
    
    # Save screenshot for debugging
    try:
        driver.save_screenshot("after_class_click.png")
        logging.info("📸 Saved screenshot: after_class_click.png")
    except:
        pass
    
    # Multiple approaches to find join button
    join_found = False
    
    # Approach 1: Use configured selectors
    join_alternatives = ALTERNATIVE_SELECTORS.get('join_button_class', [])
    join_button = find_element_by_alternatives(driver, 'join_button_class', join_alternatives)
    
    if join_button:
        logging.info("✅ Found join button with configured selectors")
        join_button.click()
        time.sleep(5)
        join_found = True
    else:
        # Approach 2: Look for common join button patterns
        logging.info("🔍 Trying common join button patterns...")
        join_patterns = [
            "//button[contains(text(), 'Join')]",
            "//a[contains(text(), 'Join')]",
            "//input[@value='Join']",
            "//button[@value='Join']",
            "//button[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'join')]",
            "//a[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'join')]",
            "//button[@type='submit']",
            "//input[@type='submit']"
        ]
        
        for pattern in join_patterns:
            try:
                join_elements = driver.find_elements(By.XPATH, pattern)
                if join_elements:
                    for join_elem in join_elements:
                        if join_elem.is_displayed() and join_elem.is_enabled():
                            logging.info(f"✅ Found join button with pattern: {pattern}")
                            logging.info(f"   Button text: '{join_elem.text}' | Value: '{join_elem.get_attribute('value') or 'N/A'}'")
                            join_elem.click()
                            time.sleep(5)
                            join_found = True
                            break
                if join_found:
                    break
            except Exception as e:
                logging.warning(f"Pattern {pattern} failed: {e}")
                continue
    
    if not join_found:
        # Approach 3: Look for any clickable element with 'join' or related text
        logging.info("🔍 Searching for any element with join-related text...")
        try:
            all_elements = driver.find_elements(By.XPATH, "//*[text() or @value or @title]")
            for elem in all_elements:
                try:
                    if elem.is_displayed() and elem.is_enabled():
                        text_content = (elem.text + ' ' + 
                                      (elem.get_attribute('value') or '') + ' ' + 
                                      (elem.get_attribute('title') or '')).lower()
                        
                        if any(keyword in text_content for keyword in ['join', 'enter', 'start', 'go']):
                            if elem.tag_name in ['button', 'a', 'input']:
                                logging.info(f"🎯 Trying element: {elem.tag_name} with text: '{text_content.strip()[:50]}'")
                                elem.click()
                                time.sleep(5)
                                join_found = True
                                break
                except:
                    continue
        except Exception as e:
            logging.error(f"Element search failed: {e}")
    
    if not join_found:
        logging.error("❌ No join button found - it is not clicking on join after clicking on ongoing class")
        return False
    
    # Handle audio dialog if configured
    if AUDIO_JOIN_OPTION == 'listen_only':
        handle_generic_audio_dialog(driver)
    
    return check_if_joined(driver)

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
    try:
        # Save screenshot for verification
        driver.save_screenshot("join_verification.png")
        logging.info("📸 Saved screenshot: join_verification.png")
        
        # Multiple indicators that we've joined successfully
        success_indicators = [
            "meeting", "class", "conference", "video", "audio", "mute", "camera", 
            "microphone", "participants", "chat", "screen", "share", "leave", 
            "end", "recording", "joined", "connected"
        ]
        
        # Check page title
        page_title = driver.title.lower()
        logging.info(f"📝 Current page title: {page_title}")
        
        # Check URL for meeting indicators
        current_url = driver.current_url.lower()
        logging.info(f"🌐 Current URL: {current_url}")
        
        # Check if any success indicators are in title or URL
        for indicator in success_indicators:
            if indicator in page_title or indicator in current_url:
                logging.info(f"✅ Success indicator found: '{indicator}' in page title/URL")
                return True
        
        # Check page content
        page_content = driver.page_source.lower()
        found = [indicator for indicator in success_indicators if indicator in page_content]
        
        if found:
            logging.info(f"✅ Join success indicators in page content: {found}")
            return True
            
        # If we've made it here, check if we're at least on a different page
        if "login" not in current_url and "signin" not in current_url:
            logging.info("✅ Appears to have navigated away from login - likely joined")
            return True
            
        logging.warning("⚠️ Could not definitively confirm if joined")
        return False
        
    except Exception as e:
        logging.error(f"Error checking if joined: {e}")
        return False

if __name__ == "__main__":
    import sys
    
    # Check if user wants to run scheduler or manual join
    if len(sys.argv) > 1 and sys.argv[1].lower() == 'manual':
        # Manual mode - join immediately
        logging.info("🚀 Starting manual class join...")
        success = generic_join_class()
        if success:
            logging.info("🎉 Successfully joined a class!")
        else:
            logging.error("❌ Failed to join any class")
    else:
        # Automatic scheduler mode (default)
        logging.info("🤖 Starting automatic class scheduler...")
        logging.info("📋 Features:")
        logging.info("   • Automatically calculates when to login (2 minutes before class)")
        logging.info("   • Waits until actual class time, then reloads page")
        logging.info("   • Stays connected during entire class duration")
        logging.info("   • Handles errors and retries automatically")
        logging.info("")
        logging.info("🕐 Your class schedule:")
        for class_info in CLASS_SCHEDULE:
            login_time = calculate_login_time(class_info["actual_class_time"], 2)
            logging.info(f"   • {class_info['description']}")
            logging.info(f"     Login: {login_time} | Class: {class_info['actual_class_time']} | Duration: {class_info['duration_minutes']} min")
        logging.info("")
        logging.info("💡 To run manual mode instead: python precise_join.py manual")
        logging.info("🛑 Press Ctrl+C to stop the scheduler")
        logging.info("")
        
        try:
            continuous_scheduler()
        except KeyboardInterrupt:
            logging.info("🛑 Scheduler stopped by user. Goodbye!")
        except Exception as e:
            logging.error(f"❌ Critical error in scheduler: {e}")
            logging.info("🔄 Please restart the script")
