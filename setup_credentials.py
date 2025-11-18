"""
Setup Script for LPU Class Automator
=====================================
This script helps you set up your private credentials securely.
"""

import os

def setup_credentials():
    print("🔐 LPU Class Automator - Credential Setup")
    print("=" * 45)
    print()
    
    # Check if private_config.py already exists
    if os.path.exists('private_config.py'):
        print("✅ private_config.py already exists!")
        choice = input("Do you want to update your credentials? (y/n): ").lower().strip()
        if choice != 'y':
            print("Setup cancelled.")
            return
    
    print("Please enter your LPU credentials:")
    print("(Your credentials will be saved securely in private_config.py)")
    print()
    
    # Get credentials from user
    username = input("Enter your LPU Username/Student ID: ").strip()
    password = input("Enter your LPU Password: ").strip()
    
    if not username or not password:
        print("❌ Error: Username and password cannot be empty!")
        return
    
    # Create private_config.py
    config_content = f'''# Private Credentials File
# =========================
# This file contains your actual login credentials
# DO NOT share this file or commit it to version control

# Your LPU Login Credentials
USERNAME = '{username}'
PASSWORD = '{password}'

# This file is automatically ignored by Git for security
'''
    
    try:
        with open('private_config.py', 'w') as f:
            f.write(config_content)
        
        print()
        print("✅ Credentials saved successfully!")
        print("📁 File created: private_config.py")
        print("🔒 This file is private and will not be shared")
        print()
        print("You can now run the class automator:")
        print("python class_automator.py")
        
    except Exception as e:
        print(f"❌ Error saving credentials: {e}")

if __name__ == "__main__":
    setup_credentials()