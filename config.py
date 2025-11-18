"""
Configuration file for LPU Class Automator
==========================================
Update these settings according to your requirements.
"""

# ===== LOGIN CREDENTIALS =====
# Credentials are loaded from private_config.py for security
# Edit private_config.py to set your actual username and password
try:
    from private_config import USERNAME, PASSWORD
    print("✅ Credentials loaded from private_config.py")
except ImportError:
    # Fallback if private_config.py doesn't exist
    USERNAME = 'your_username_here'  # Edit private_config.py instead
    PASSWORD = 'your_password_here'  # Edit private_config.py instead
    print("⚠️  Warning: Using default credentials. Please create private_config.py with your actual credentials.")

# ===== WEBSITE CONFIGURATION =====
CLASS_URL = 'https://myclass.lpu.in'

# ===== SCHEDULING CONFIGURATION =====
# Days when classes are scheduled (0=Monday, 1=Tuesday, 2=Wednesday, 3=Thursday, 4=Friday, 5=Saturday, 6=Sunday)
ACTIVE_DAYS = [0, 1, 2, 3, 4, 5]  # Monday, Tuesday, Wednesday, Thursday, Friday, Saturday

# Class schedule for all active days
CLASS_SCHEDULE = [
    # Monday Classes
    {
        "time": "08:58",          # Login time (2 min before class)
        "actual_class_time": "09:00",  # 9:00 AM class start
        "duration_minutes": 120,   # 2 hours (9:00-11:00 AM)
        "description": "Monday Morning class (9:00-11:00 AM)",
        "day": 0  # Monday only
    },
    {
        "time": "12:58",          # Login time (2 min before class)
        "actual_class_time": "13:00",  # 1:00 PM class start
        "duration_minutes": 120,   # 2 hours (1:00-3:00 PM)
        "description": "Monday Afternoon class (1:00-3:00 PM)",
        "day": 0  # Monday only
    },
    {
        "time": "15:58",          # Login time (2 min before class)
        "actual_class_time": "16:00",  # 4:00 PM class start
        "duration_minutes": 60,    # 1 hour (4:00-5:00 PM)
        "description": "Monday Evening class (4:00-5:00 PM)",
        "day": 0  # Monday only
    },
    
    # Friday Classes
    {
        "time": "08:58",          # Login time (2 min before class)
        "actual_class_time": "09:00",  # 9:00 AM class start
        "duration_minutes": 120,   # 2 hours (9:00-11:00 AM)
        "description": "Friday Morning class (9:00-11:00 AM)",
        "day": 4  # Friday only
    },
    {
        "time": "11:58",          # Login time (2 min before class)
        "actual_class_time": "12:00",  # 12:00 PM class start
        "duration_minutes": 120,   # 2 hours (12:00-2:00 PM)
        "description": "Friday Afternoon class (12:00-2:00 PM)",
        "day": 4  # Friday only
    },
    {
        "time": "15:58",          # Login time (2 min before class)
        "actual_class_time": "16:00",  # 4:00 PM class start
        "duration_minutes": 60,    # 1 hour (4:00-5:00 PM)
        "description": "Friday Evening class (4:00-5:00 PM)",
        "day": 4  # Friday only
    },
    
    # Tuesday, Wednesday, Thursday, Saturday Classes (same schedule for all)
    {
        "time": "10:58",          # Login time (2 min before class)
        "actual_class_time": "11:00",  # 11:00 AM class start
        "duration_minutes": 120,   # 2 hours (11:00 AM-1:00 PM)
        "description": "Morning class (11:00 AM-1:00 PM)",
        "days": [1, 2, 3, 5]  # Tuesday, Wednesday, Thursday, Saturday
    },
    {
        "time": "12:58",          # Login time (2 min before class)
        "actual_class_time": "13:00",  # 1:00 PM class start
        "duration_minutes": 60,    # 1 hour (1:00-2:00 PM)
        "description": "Afternoon class (1:00-2:00 PM)",
        "days": [1, 2, 3, 5]  # Tuesday, Wednesday, Thursday, Saturday
    },
    {
        "time": "14:58",          # Login time (2 min before class)
        "actual_class_time": "15:00",  # 3:00 PM class start
        "duration_minutes": 120,   # 2 hours (3:00-5:00 PM)
        "description": "Evening class (3:00-5:00 PM)",
        "days": [1, 2, 3, 5]  # Tuesday, Wednesday, Thursday, Saturday
    }
]

# Enhanced schedule with duration awareness for today
DURATION_AWARE_SCHEDULE = [
    {
        "start_time": "13:00",               # 1:00 PM class start
        "login_time": "12:55",               # Login 5 min early
        "duration_minutes": 60,              # 1 hour duration
        "end_time": "14:00",                 # 2:00 PM class end
        "search_times": ["13:00", "13:30"],  # Times to search for class
        "description": "Afternoon class (1:00-2:00 PM)"
    },
    {
        "start_time": "15:00",               # 3:00 PM class start
        "login_time": "14:55",               # Login 5 min early
        "duration_minutes": 120,             # 2 hours duration
        "end_time": "17:00",                 # 5:00 PM class end
        "search_times": ["15:00", "15:30", "16:00", "16:30"],  # Search times during class
        "description": "Evening class (3:00-5:00 PM)"
    }
]

# ===== CLASS TIMING CONFIGURATION =====
# Time to wait after login before attempting to join class
WAIT_AFTER_LOGIN_MINUTES = 0     # Don't wait - join immediately if class is available
JOIN_ATTEMPT_WINDOW_MINUTES = 120 # Try to join for 2 hours (extended window)
AUTO_CLOSE_DELAY_MINUTES = 5     # Close browser 5 minutes after failed join attempts

# Early login settings
ENABLE_EARLY_LOGIN = True        # Login 5 minutes before class time
EARLY_LOGIN_BUFFER_MINUTES = 5   # How many minutes early to login

# Class joining behavior - AGGRESSIVE MODE
WAIT_FOR_ACTUAL_CLASS_TIME = False   # Don't wait - join immediately if class is ongoing
CONTINUOUS_CLASS_SEARCH = True       # Keep searching for classes during join window
CLASS_SEARCH_INTERVAL_SECONDS = 10   # Check for classes every 10 seconds (more frequent)
MAX_CLASS_SEARCH_ATTEMPTS = 100      # Maximum search attempts (greatly increased)

# Join ongoing classes - NO TIME RESTRICTIONS
JOIN_ONGOING_CLASSES = True          # Join classes that have already started
ONGOING_CLASS_JOIN_WINDOW_MINUTES = 999  # Join ongoing classes anytime (virtually unlimited)
PREFER_ONGOING_OVER_UPCOMING = True  # Prefer ongoing classes over upcoming ones
IGNORE_TIME_RESTRICTIONS = True      # Ignore all time-based restrictions
JOIN_ANY_TIME = True                 # Join classes at any time of day

# Check if today is an active day before running automation
ENABLE_DAY_CHECK = True

# Legacy support - extract times for backward compatibility
CLASS_TIMES = [schedule["time"] for schedule in CLASS_SCHEDULE]

# Default duration (used as fallback)
CLASS_DURATION_MINUTES = 120  # 2 hour

# ===== CLASS TRANSITION CONFIGURATION =====
# Settings for handling back-to-back classes
ENABLE_CLASS_TRANSITIONS = True  # Navigate back to class list instead of closing browser
TRANSITION_BUFFER_MINUTES = 5    # Wait 5 minutes between classes (2:00-2:05 PM)
CHECK_NEXT_CLASS_WINDOW = 60     # Check for next class within 60 minutes
KEEP_BROWSER_OPEN = True         # Keep browser open between classes

# Auto-close settings - adjusted for class schedule
AUTO_CLOSE_IF_NO_CLASS = False   # Don't close - we have another class coming
NO_CLASS_TIMEOUT_MINUTES = 70    # Only close after 70 minutes if no class (after 5 PM)
FORCE_CLOSE_AFTER_HOURS = 6      # Force close after 6 hours

# Enhanced transition handling
TRANSITION_HANDLING = {
    'stay_active_between_classes': True,    # Stay active during gap between classes
    'monitor_next_class': True,             # Monitor for next class availability
    'auto_rejoin_if_disconnected': True,    # Rejoin if connection drops
    'transition_delay_minutes': 5,          # Wait 5 minutes between classes
    'max_transition_wait_minutes': 65,      # Max wait for next class (1 hour gap + buffer)
}

# ===== BROWSER CONFIGURATION =====
# Set to True if you want to run browser in headless mode (no visible window)
HEADLESS_MODE = False

# Use a clean, separate Chrome instance (won't interfere with your personal browsing)
USE_EXISTING_CHROME = False
CHROME_PROFILE_NAME = "ClassAutomation"  # Clean profile just for class automation
CHROME_USER_DATA_DIR = r"C:\Users\priya\Documents\Coding\Project\TaskAuto\chrome_data"

# Timeout settings (in seconds) - Optimized for speed
PAGE_LOAD_TIMEOUT = 10  # Reduced from 30
ELEMENT_WAIT_TIMEOUT = 5  # Reduced from 20

# ===== ADVANCED SETTINGS =====
# Retry settings
MAX_LOGIN_RETRIES = 3
RETRY_DELAY_SECONDS = 5

# Logging level (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL = 'INFO'

# ===== SELECTOR CACHING CONFIGURATION =====
# Cache element selectors to improve performance and reduce search time
ENABLE_SELECTOR_CACHING = True
SELECTOR_CACHE_FILE = r"C:\Users\priya\Documents\Coding\Project\TaskAuto\selector_cache.json"
CACHE_EXPIRY_DAYS = 7  # Cache expires after 7 days

# Enhanced caching settings
CACHE_ELEMENT_PROPERTIES = True  # Store element attributes, position, etc.
CACHE_XPATH_SELECTORS = True     # Store XPath for reliable element location
CACHE_VALIDATION_ENABLED = True  # Validate cached selectors before use
CACHE_AUTO_UPDATE = True         # Update cache when selectors change

# Element storage strategies (in order of preference)
ELEMENT_STORAGE_METHODS = [
    'xpath',           # XPath (most reliable)
    'css_selector',    # CSS selector
    'id',             # Element ID
    'name',           # Element name attribute
    'class_name',     # Class name
    'tag_name'        # Tag name (least reliable)
]

# Cache structure for storing multiple selector types per element
CACHED_ELEMENT_STRUCTURE = {
    'selector': '',           # Primary selector
    'xpath': '',             # XPath selector
    'css_selector': '',      # CSS selector
    'element_id': '',        # Element ID
    'class_name': '',        # Element class
    'attributes': {},        # Element attributes
    'position': {},          # Element position/size
    'last_found': '',        # Timestamp when last found
    'success_count': 0,      # How many times this selector worked
    'fail_count': 0          # How many times this selector failed
}

# ===== TWO-STEP CLASS JOINING PROCESS =====
# Handle the two-step process: View Class -> Click Class Box -> Join Button appears
TWO_STEP_JOIN_PROCESS = {
    'enable_two_step_join': True,        # Enable two-step joining process
    'step1_click_class_box': True,       # First click on the class box/tile
    'step2_wait_for_join_button': True,  # Wait for join button to appear
    'step2_click_join_button': True,     # Then click the join button
}

# Class box/tile selectors (first step)
CLASS_BOX_SELECTORS = {
    'class_tile': '.fc-event',                    # Class tile/box
    'clickable_class_area': '.fc-time-grid-event', # Clickable class area
    'class_container': '.fc-event-container',     # Class container
    'lecture_box': 'div[onclick*="showPopup"]',   # Box with showPopup onclick
    'any_class_box': 'div[onclick]',              # Any div with onclick
}

# Join button selectors (second step - appears after clicking class box)
JOIN_BUTTON_SELECTORS = {
    'join_button': 'button[id*="join"]',          # Join button with join in ID
    'enter_button': 'button[value*="Join"]',      # Button with Join text
    'meeting_join': 'input[value*="Join"]',       # Input with Join value
    'start_button': 'button[onclick*="join"]',    # Button with join onclick
    'popup_join': '.popup button',                # Join button in popup
}

# ===== LPU SPECIFIC SELECTORS (FROM ACTUAL HTML) =====
# Based on the DevTools HTML structure shown in screenshot
LPU_PRECISE_SELECTORS = {
    # Main calendar container
    'fc_content_skeleton': '.fc-content-skeleton',
    'fc_time_grid': '.fc-time-grid',
    
    # Event containers and classes
    'fc_event_container': '.fc-event-container',
    'fc_time_grid_event': 'a.fc-time-grid-event.fc-event.fc-start.fc-end',
    'ongoing_green_class': 'a[style*="background: green"]',
    'blue_scheduled_class': 'a[style*="background: rgb(55, 136, 216)"]',
    
    # Specific class links (exact from HTML)
    'cse322_ongoing': 'a[title*="CSE322-Lecture by"][style*="green"]',
    'pet513_ongoing': 'a[title*="PET513-Lecture by"][style*="green"]',
    'any_ongoing_lecture': 'a[title*="Lecture by"][style*="green"]',
    
    # href patterns for joining
    'mi_jsp_links': 'a[href*="/secure/tla/mi.jsp"]',
    'lecture_join_links': 'a[href*="secure/tla/mi.jsp"][title*="Lecture"]',
    
    # Time and content elements
    'fc_time_element': '.fc-time[data-start][data-full]',
    'fc_content_element': '.fc-content',
    'fc_title_element': '.fc-title',
}

# Custom selectors (update these if the website structure changes)
SELECTORS = {
    'username_field': 'username',      # ID of username input field
    'password_field': 'password',      # ID of password input field  
    'login_button': 'loginbtn',        # ID of login button
    'view_class_link': 'View Class',   # Text of "View Class" link
    'join_button_class': 'join-button', # Class name of join button
    'listen_only_button': 'listen-only', # Audio option - Listen Only
    'audio_join_dialog': 'audio-modal',  # Audio join dialog container
    'microphone_option': 'microphone',   # Alternative audio option with mic
    'countdown_timer': 'countdown',      # Countdown timer element
    'countdown_container': 'timer-container', # Container holding countdown
    'class_not_started': 'class-waiting', # Element shown when class hasn't started
    'leave_meeting_button': 'leave-meeting', # Button to leave current meeting
    'back_to_classes': 'back-to-classes',    # Navigation back to class list
    'meetings_page': 'meetings',             # Main meetings/classes page
    # LPU specific selectors based on actual HTML structure
    'fc_event_container': '.fc-event-container',
    'fc_time_grid_event': 'a.fc-time-grid-event.fc-event.fc-start.fc-end',
    'fc_event': '.fc-event',
    'fc_content': '.fc-content',
    'fc_title': '.fc-title',
    
    # Precise ongoing class selectors from screenshot
    'ongoing_green_classes': 'a.fc-time-grid-event[style*="background: green"]',
    'cse322_lecture': 'a[title*="CSE322-Lecture by"]',
    'pet513_lecture': 'a[title*="PET513-Lecture by"]',
    'pea306_lecture': 'a[title*="PEA306-Lecture by"]',
    
    # Join link patterns
    'any_lecture_link': 'a[title*="Lecture"]',
    'lecture_href': 'a[href*="/secure/tla/mi.jsp"]',
    'mi_jsp_join_links': 'a[href*="mi.jsp"][title*="Lecture by"]',
    
    # More specific LPU selectors based on the calendar structure
    'calendar_view': '.fc-view',                     # FullCalendar view
    'calendar_events': '.fc-event',                  # All calendar events
    'current_time_events': '.fc-now-indicator',      # Current time indicator
    'lecture_events': '.fc-event[title*="Lecture"]', # Events with "Lecture" in title
    'clickable_events': '.fc-event a',               # Clickable event links
    'event_titles': '.fc-title',                     # Event title elements
    'time_grid': '.fc-time-grid',                    # Time grid container
    'event_containers': '.fc-event-container',       # Event containers
    # Two-step joining selectors
    'step1_class_box': '.fc-event',              # Step 1: Click class box
    'step1_class_area': '.fc-time-grid-event',   # Step 1: Alternative class area
    'step2_join_button': 'button[value*="Join"]', # Step 2: Join button after popup
    'step2_popup_container': '.popup',           # Step 2: Popup container
    'step2_modal_dialog': '.modal',              # Step 2: Modal dialog
}

# Alternative selectors to try if primary ones fail
ALTERNATIVE_SELECTORS = {
    'username_field': [
        'username', 'user', 'login', 'email', 'userid', 
        'input[type="text"]', 'input[type="email"]', 
        '[placeholder*="username"]', '[placeholder*="email"]'
    ],
    'password_field': [
        'password', 'pass', 'pwd', 'input[type="password"]',
        '[placeholder*="password"]', '[name*="password"]'
    ],
    'login_button': [
        'loginbtn', 'login', 'signin', 'submit', 'btn-login',
        'button[type="submit"]', 'input[type="submit"]',
        '[value*="login"]', '[value*="sign"]'
    ],
    'view_class_link': [
        'View Class', 'Join Class', 'Enter Class', 'Class',
        'Meeting', 'Join Meeting', 'Enter Meeting'
    ],
    'join_button_class': [
        # Primary join button patterns
        'join-button', 'join', 'btn-join', 'enter-class',
        'start-meeting', 'join-now', 'enter-now', 'join-class',
        
        # Additional XPath-style patterns for button text
        '//button[contains(text(), "Join")]',
        '//a[contains(text(), "Join")]',
        '//input[@value="Join"]',
        '//button[@value="Join"]',
        '//button[contains(translate(text(), "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz"), "join")]',
        '//a[contains(translate(text(), "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz"), "join")]',
        
        # Submit buttons that might be join buttons
        '//button[@type="submit"]',
        '//input[@type="submit"]',
        
        # Common meeting platform patterns
        'button[onclick*="join"]', 'a[onclick*="join"]',
        'button[onclick*="meeting"]', 'a[onclick*="meeting"]',
        'button[onclick*="conference"]', 'a[onclick*="conference"]',
        
        # Generic action buttons
        '//button[contains(text(), "Enter")]',
        '//button[contains(text(), "Start")]',
        '//button[contains(text(), "Go")]',
        '//a[contains(text(), "Enter")]',
        '//a[contains(text(), "Start")]',
        '//a[contains(text(), "Go")]',
        
        # CSS selector alternatives
        'button[class*="join"]', 'a[class*="join"]',
        'button[id*="join"]', 'a[id*="join"]',
        '.join-btn', '.join-link', '.btn-primary',
        
        # Meeting platform specific
        'button[title*="join"]', 'a[title*="join"]',
        'button[aria-label*="join"]', 'a[aria-label*="join"]'
    ],
    'listen_only_button': [
        'listen-only', 'audio-listen', 'listen', 'no-mic',
        'join-audio', 'audio-only', 'listen-mode'
    ],
    # LPU FullCalendar specific alternatives based on HTML
    'fc_event': [
        '.fc-event', '.fc-time-grid-event', '.fc-event-container > div',
        'a[class*="fc-"]', '[class*="fc-event"]'
    ],
    'fc_content': [
        '.fc-content', '.fc-title', '.fc-event-main',
        'div[class*="fc-content"]', 'div[class*="fc-title"]'
    ],
    'any_lecture_link': [
        'a[title*="Lecture"]', 'a[title*="lecture"]', 'a[title*="LECTURE"]',
        'a[href*="secure/tla"]', 'a[href*="lecture"]', 
        'a[title*="CSE322"]', 'a[title*="PET513"]', 'a[title*="PEA306"]'
    ],
    'lecture_href': [
        'a[href*="/secure/tla/"]', 'a[href*="secure/tla"]',
        'a[href*="mj.jsp"]', 'a[href*="lecture"]'
    ],
    'fc_time_grid_event': [
        '.fc-time-grid-event', '.fc-event', 'div[class*="fc-event"]',
        'div[style*="background"]', 'div[style*="green"]', 'div[style*="blue"]'
    ],
    # Enhanced class detection selectors
    'calendar_events': [
        '.fc-event', '.fc-time-grid-event', 'div[class*="fc-event"]',
        'a[title*="Lecture"]', '[class*="event"]'
    ],
    'lecture_events': [
        '.fc-event[title*="Lecture"]', 'a[title*="Lecture"]',
        '.fc-event[title*="CSE322"]', '.fc-event[title*="PET513"]', '.fc-event[title*="PEA306"]',
        '[title*="Lecture by"]', '[title*="lecture"]'
    ],
    'clickable_events': [
        '.fc-event a', 'a[href*="secure/tla"]', 'a[href*="mj.jsp"]',
        '.fc-content a', '.fc-title a', 'div.fc-event a'
    ],
    # Two-step process alternatives
    'step1_class_box': [
        '.fc-event', '.fc-time-grid-event', 'div[onclick]',
        '.fc-event-container', 'div[onclick*="showPopup"]',
        '.class-tile', '.lecture-box', '[data-event]'
    ],
    'step2_join_button': [
        'button[value*="Join"]', 'input[value*="Join"]', 'button[id*="join"]',
        'button[onclick*="join"]', '.popup button', '.modal button',
        'button[class*="join"]', '[type="submit"]'
    ],
}

# ===== POPUP/MODAL HANDLING =====
# Handle popups and modals that appear after clicking class box
POPUP_MODAL_HANDLING = {
    'wait_for_popup': True,                  # Wait for popup to appear
    'popup_timeout_seconds': 10,             # Wait up to 10 seconds for popup
    'detect_modal_dialogs': True,            # Detect modal dialogs
    'handle_iframe_popups': True,            # Handle iframe-based popups
    'close_unwanted_popups': True,           # Close any unwanted popups
}

# Popup detection selectors
POPUP_DETECTION = {
    'popup_containers': ['.popup', '.modal', '.dialog', '.overlay'],
    'iframe_containers': ['iframe', 'frame'],
    'popup_backgrounds': ['.popup-bg', '.modal-bg', '.overlay-bg'],
}

# ===== EMERGENCY CLASS JOINING =====
# Immediate action settings for when classes are already running
EMERGENCY_JOIN_MODE = True           # Enable emergency joining of any available class
SKIP_TIME_VALIDATION = True          # Skip time checks - join any available class
FORCE_JOIN_ANY_CLASS = True          # Force join any lecture found
DEBUG_CLASS_DETECTION = True         # Enable maximum debugging
IGNORE_SCHEDULE_COMPLETELY = True    # Completely ignore the schedule
ALWAYS_ATTEMPT_JOIN = True           # Always try to join if any class is found

# Time-agnostic joining
TIME_AGNOSTIC_JOINING = {
    'join_regardless_of_time': True,     # Join any class regardless of current time
    'ignore_class_start_times': True,    # Ignore when classes are supposed to start
    'ignore_class_end_times': True,      # Ignore when classes are supposed to end
    'join_past_classes': True,           # Join classes that should have ended
    'join_future_classes': True,         # Join classes not yet started
    'any_available_class': True,         # Join any available class found
}

# ===== ENHANCED CLASS DETECTION =====
# More aggressive class detection settings
CLASS_DETECTION_ENHANCED = {
    'search_all_events': True,           # Search all calendar events
    'match_partial_titles': True,        # Match partial title text
    'case_insensitive_search': True,     # Ignore case when searching
    'search_href_attributes': True,      # Search in href attributes
    'search_onclick_attributes': True,   # Search in onclick attributes
    'log_all_found_events': True,        # Log all events found for debugging
    'detect_ongoing_classes': True,      # Detect classes that are currently running
    'detect_upcoming_classes': True,     # Detect upcoming classes
    'join_late_classes': True,          # Allow joining classes that started recently
    'detect_any_clickable_class': True,  # Detect any clickable class element
    'ignore_class_status': True,         # Ignore whether class is ongoing, upcoming, or ended
}

# All-time class detection
ALL_TIME_DETECTION = {
    'scan_entire_calendar': True,        # Scan the entire calendar for any classes
    'check_all_time_slots': True,        # Check all time slots for classes
    'detect_hidden_classes': True,       # Try to detect classes not visible
    'brute_force_search': True,          # Use brute force to find any class
    'try_all_selectors': True,           # Try all possible selectors
}

# ===== COUNTDOWN TIMER CONFIGURATION =====
# Settings for handling countdown before class starts
ENABLE_COUNTDOWN_WAIT = True  # Wait for countdown to reach zero
MAX_COUNTDOWN_WAIT_MINUTES = 10  # Maximum time to wait for countdown (safety limit)
COUNTDOWN_CHECK_INTERVAL = 5  # Check countdown every 5 seconds
COUNTDOWN_FINISHED_TEXT = "00:00"  # Text shown when countdown reaches zero

# ===== AUDIO JOIN CONFIGURATION =====
# Audio join preferences based on the screenshot dialog
AUDIO_JOIN_OPTION = 'listen_only'  # Options: 'listen_only' or 'microphone'
AUDIO_JOIN_TIMEOUT = 10  # Time to wait for audio dialog (seconds)

# Audio join dialog selectors (from screenshot)
AUDIO_JOIN_SELECTORS = {
    'audio_dialog': 'div[class*="modal"], div[class*="dialog"], div[class*="popup"]',
    'listen_only_button': 'button:contains("Listen only"), div:contains("Listen only"), [title*="Listen only"]',
    'microphone_button': 'button:contains("Microphone"), div:contains("Microphone"), [title*="Microphone"]',
    'audio_dialog_container': 'div:contains("How would you like to join the audio?")',
    'headphone_icon': '[class*="headphone"], [data-icon*="headphone"]',
    'microphone_icon': '[class*="microphone"], [data-icon*="microphone"]',
}

# Enhanced audio join selectors based on screenshot
AUDIO_JOIN_PRECISE_SELECTORS = {
    # Text-based selectors
    'listen_only_text': "//div[contains(text(), 'Listen only')]",
    'microphone_text': "//div[contains(text(), 'Microphone')]",
    'audio_question_text': "//div[contains(text(), 'How would you like to join the audio?')]",
    
    # Icon-based selectors (from screenshot - headphone icon for listen only)
    'listen_only_container': "//div[contains(text(), 'Listen only')]/parent::*",
    'microphone_container': "//div[contains(text(), 'Microphone')]/parent::*",
    
    # Clickable areas
    'listen_only_clickable': "//div[contains(text(), 'Listen only')]/ancestor::*[@onclick or @role='button']",
    'microphone_clickable': "//div[contains(text(), 'Microphone')]/ancestor::*[@onclick or @role='button']",
}

# Audio dialog detection and handling
AUDIO_DIALOG_HANDLING = {
    'wait_for_audio_dialog': True,           # Wait for audio dialog to appear
    'auto_select_listen_only': True,         # Automatically select "Listen only"
    'close_dialog_after_selection': True,    # Close dialog after selection
    'retry_audio_selection': 3,              # Retry audio selection 3 times
    'audio_dialog_timeout': 15,              # Wait up to 15 seconds for dialog
}

# ===== NOTIFICATIONS (Future feature) =====
# Email notifications (not implemented yet)
ENABLE_EMAIL_NOTIFICATIONS = False
EMAIL_SETTINGS = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'email': 'your_email@gmail.com',
    'password': 'your_app_password',
    'recipients': ['your_email@gmail.com']
}

# ===== BACKUP SCHEDULE =====
# Alternative class times (in case main schedule fails)
# Also set 5 minutes early
BACKUP_CLASS_TIMES = [
    "11:00",  # 5 minutes after early join time
    "13:00",
    "15:00",
]

# ===== DEBUGGING CONFIGURATION =====
# Enhanced debugging for troubleshooting
DEBUG_SETTINGS = {
    'log_all_elements': True,           # Log all found elements
    'log_page_html': True,              # Log page HTML source
    'screenshot_every_step': True,      # Take screenshots at each step
    'pause_between_actions': 2,         # Pause 2 seconds between actions
    'verbose_logging': True,            # Maximum verbose logging
    'save_debug_files': True,           # Save debug information to files
}

# Force element visibility
FORCE_ELEMENT_INTERACTION = {
    'scroll_to_element': True,          # Scroll to element before clicking
    'use_javascript_click': True,       # Use JavaScript to click if normal click fails
    'wait_for_element_visible': True,   # Wait for element to be visible
    'highlight_before_click': True,     # Highlight element before clicking
    'retry_failed_clicks': 3,           # Retry clicking failed elements
}

# ===== EMERGENCY SELECTORS =====
# Based on exact HTML structure from screenshot
EMERGENCY_SELECTORS = [
    # Most specific - ongoing green classes with mi.jsp links
    "//a[contains(@class, 'fc-time-grid-event') and contains(@style, 'background: green') and contains(@href, 'mi.jsp')]",
    
    # CSE322 specific (from screenshot)
    "//a[contains(@title, 'CSE322-Lecture by') and contains(@href, 'mi.jsp')]",
    
    # PET513 specific (from screenshot) 
    "//a[contains(@title, 'PET513-Lecture by') and contains(@href, 'mi.jsp')]",
    
    # Any lecture with mi.jsp
    "//a[contains(@title, 'Lecture by') and contains(@href, 'mi.jsp')]",
    
    # Green background classes
    "//a[contains(@style, 'background: green')]",
    
    # Any mi.jsp link
    "//a[contains(@href, '/secure/tla/mi.jsp')]",
    
    # fc-time-grid-event classes
    "//a[contains(@class, 'fc-time-grid-event')]",
]

# ===== ONGOING CLASS PRIORITY =====
# Prioritize classes based on current status
ONGOING_CLASS_PRIORITY = {
    'green_background_classes': 1,        # Highest priority - currently ongoing
    'cse322_classes': 2,                  # High priority - major subject
    'pet513_classes': 3,                  # High priority - major subject  
    'pea306_classes': 4,                  # Medium priority
    'any_lecture_classes': 5,             # Low priority - any lecture
    'blue_scheduled_classes': 6,          # Lowest priority - scheduled but not started
}

# ===== FAST DETECTION SETTINGS =====
# Optimized for quick detection of ongoing classes
FAST_DETECTION = {
    'use_cached_selectors_first': True,   # Use cached selectors immediately
    'prioritize_ongoing_classes': True,   # Check ongoing classes first
    'skip_non_essential_checks': True,    # Skip checks for ended/future classes
    'immediate_click_on_find': True,      # Click immediately when found
    'parallel_element_search': False,     # Search elements one by one for reliability
}