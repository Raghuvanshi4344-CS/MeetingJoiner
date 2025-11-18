"""
Debug script to inspect the LPU login page structure
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def debug_lpu_page():
    """Debug the LPU login page to find correct selectors"""
    
    print("Starting debug session...")
    
    # Setup Chrome
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        print("Navigating to LPU class website...")
        driver.get('https://myclass.lpu.in')
        
        print("Waiting 5 seconds for page to load...")
        time.sleep(5)
        
        print(f"Current page title: {driver.title}")
        print(f"Current URL: {driver.current_url}")
        
        # Look for input fields
        print("\n=== Looking for input fields ===")
        inputs = driver.find_elements(By.TAG_NAME, "input")
        for i, input_elem in enumerate(inputs):
            input_type = input_elem.get_attribute("type")
            input_id = input_elem.get_attribute("id")
            input_name = input_elem.get_attribute("name")
            input_class = input_elem.get_attribute("class")
            input_placeholder = input_elem.get_attribute("placeholder")
            
            print(f"Input {i+1}:")
            print(f"  Type: {input_type}")
            print(f"  ID: {input_id}")
            print(f"  Name: {input_name}")
            print(f"  Class: {input_class}")
            print(f"  Placeholder: {input_placeholder}")
            print()
        
        # Look for buttons
        print("=== Looking for buttons ===")
        buttons = driver.find_elements(By.TAG_NAME, "button")
        for i, button in enumerate(buttons):
            button_text = button.text
            button_id = button.get_attribute("id")
            button_class = button.get_attribute("class")
            button_type = button.get_attribute("type")
            
            print(f"Button {i+1}:")
            print(f"  Text: {button_text}")
            print(f"  ID: {button_id}")
            print(f"  Class: {button_class}")
            print(f"  Type: {button_type}")
            print()
        
        # Look for submit inputs
        print("=== Looking for submit inputs ===")
        submits = driver.find_elements(By.XPATH, "//input[@type='submit']")
        for i, submit in enumerate(submits):
            submit_value = submit.get_attribute("value")
            submit_id = submit.get_attribute("id")
            submit_class = submit.get_attribute("class")
            
            print(f"Submit {i+1}:")
            print(f"  Value: {submit_value}")
            print(f"  ID: {submit_id}")
            print(f"  Class: {submit_class}")
            print()
        
        print("=== Page Source (first 500 characters) ===")
        print(driver.page_source[:500])
        
        print("\nDebug session complete. Check the output above to find the correct selectors.")
        print("Press Enter to close the browser...")
        input()
        
    except Exception as e:
        print(f"Error during debug: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    debug_lpu_page()