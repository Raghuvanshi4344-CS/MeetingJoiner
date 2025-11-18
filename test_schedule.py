#!/usr/bin/env python3
"""
Test script to show current time and today's class schedule
"""

from datetime import datetime, timedelta
from config import CLASS_SCHEDULE, ACTIVE_DAYS

def main():
    current_time = datetime.now()
    current_day = current_time.weekday()  # 0=Monday, 6=Sunday
    
    print("🕐 Current time:", current_time.strftime('%H:%M'))
    print("📅 Today is:", current_time.strftime('%A, %B %d, %Y'))
    print()
    
    # Check if today is an active day
    if current_day not in ACTIVE_DAYS:
        print("� No classes today - it's a rest day!")
        print()
        return
    
    # Filter classes for today only
    today_classes = []
    for class_info in CLASS_SCHEDULE:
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
    
    if not today_classes:
        print("📅 No classes scheduled for today!")
        print()
        return
    
    print("📚 Today's class schedule:")
    
    for class_info in today_classes:
        login_time_obj = datetime.strptime(class_info['actual_class_time'], '%H:%M') - timedelta(minutes=2)
        login_time = login_time_obj.strftime('%H:%M')
        print(f"   • {class_info['description']}")
        print(f"     Login at: {login_time} | Class starts: {class_info['actual_class_time']} | Duration: {class_info['duration_minutes']} minutes")
    
    print()
    print("🤖 To start the automatic scheduler: python precise_join.py")
    print("🔧 To join manually right now: python precise_join.py manual")

if __name__ == "__main__":
    main()