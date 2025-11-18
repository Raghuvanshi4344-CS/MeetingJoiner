# 🤖 LPU Class Automator Bot

An automated bot that joins your LPU classes on `myclass.lpu.in` at scheduled times using Selenium WebDriver.

## 🚀 Features

- ✅ **Automated Login**: Securely logs into your LPU account
- ⏰ **Smart Scheduling**: Join classes at predefined times
- 🔄 **Session Management**: Stays active in class for specified duration
- 📝 **Comprehensive Logging**: Detailed logs for monitoring and debugging
- 🛡️ **Error Handling**: Robust error handling and retry mechanisms
- ⚙️ **Configurable**: Easy-to-modify configuration file
- 🖥️ **Cross-Platform**: Works on Windows, macOS, and Linux

## 📋 Prerequisites

- **Python 3.8+** installed on your system
- **Google Chrome** browser installed
- **Internet connection** for downloading ChromeDriver automatically
- Valid **LPU credentials** for myclass.lpu.in

## 🔧 Installation & Setup

### Step 1: Clone or Download
Download this project to your computer or clone it to your desired directory.

### Step 2: Install Dependencies
Open terminal/command prompt in the project folder and run:

```bash
# Install required packages
pip install -r requirements.txt
```

**Alternative manual installation:**
```bash
pip install selenium schedule webdriver-manager
```

### Step 3: Configure Your Settings
1. Open `config.py` file
2. Update your credentials:
   ```python
   USERNAME = 'your_actual_lpu_username'  # Replace with your LPU ID
   PASSWORD = 'your_actual_password'      # Replace with your password
   ```
3. Set your class schedule:
   ```python
   CLASS_TIMES = [
       "09:00",  # 9:00 AM
       "14:00",  # 2:00 PM  
       "16:30",  # 4:30 PM - Add/remove times as needed
   ]
   ```
4. Adjust other settings as needed (duration, timeouts, etc.)

## 🎯 Usage

### Method 1: Automatic Scheduling (Recommended)
Run the bot to automatically join classes at scheduled times:

```bash
python class_automator.py
```

The bot will:
- Start the scheduler
- Wait for scheduled times
- Automatically join classes
- Stay in class for the configured duration
- Log all activities

### Method 2: Manual Testing
To test the bot immediately (without waiting for scheduled time):

1. Open `class_automator.py`
2. At the bottom, uncomment this line:
   ```python
   # automator.join_class_session()  # Remove the # to enable
   ```
3. Run: `python class_automator.py`

## 📁 Project Structure

```
TaskAuto/
├── class_automator.py    # Main automation script
├── config.py            # Configuration file (UPDATE THIS!)
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── class_automator.log # Generated log file (after first run)
```

## ⚙️ Configuration Options

### Basic Settings (`config.py`)
- `USERNAME` & `PASSWORD`: Your LPU credentials
- `CLASS_TIMES`: List of times to join classes (24-hour format)
- `CLASS_DURATION_MINUTES`: How long to stay in class (default: 60 minutes)
- `HEADLESS_MODE`: Run browser in background (True/False)

### Advanced Settings
- `PAGE_LOAD_TIMEOUT`: Maximum time to wait for pages to load
- `MAX_LOGIN_RETRIES`: Number of login attempts if first fails
- `SELECTORS`: HTML element selectors (update if website changes)

## 📊 Monitoring & Logs

The bot creates detailed logs in `class_automator.log` file:
- Login attempts and results
- Class joining status
- Error messages and troubleshooting info
- Session duration and completion

**View logs in real-time:**
```bash
# Windows
Get-Content class_automator.log -Wait

# macOS/Linux  
tail -f class_automator.log
```

## 🔧 Troubleshooting

### Common Issues & Solutions

**1. "ChromeDriver not found" error**
- The bot automatically downloads ChromeDriver
- Ensure Chrome browser is installed and updated

**2. "Login failed" or timeout errors**
- Verify your credentials in `config.py`
- Check if LPU website is accessible
- Try increasing `PAGE_LOAD_TIMEOUT` in config

**3. "Could not find 'View Class' button"**
- LPU website structure may have changed
- Update the `SELECTORS` section in `config.py`
- Check the website manually to find correct element IDs

**4. Bot joins but doesn't find classes**
- Check if you have classes scheduled at that time
- Verify the class joining button selectors
- Look at browser window (if not headless) to see current page

**5. Import errors**
- Reinstall dependencies: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

### Debug Mode
For detailed debugging, enable more verbose logging:
1. In `config.py`, change: `LOG_LEVEL = 'DEBUG'`
2. Set `HEADLESS_MODE = False` to see browser actions
3. Check the log file for detailed step-by-step information

## 🛡️ Security & Privacy

- **Credentials**: Store your credentials securely in `config.py`
- **Logs**: Log files may contain sensitive information - keep them private
- **Browser Data**: The bot doesn't save browser data or cookies permanently
- **Network**: Only connects to official LPU websites

### Security Tips:
- Don't share your `config.py` file
- Use strong, unique passwords
- Regularly update your credentials
- Monitor log files for suspicious activity

## ⚡ Advanced Usage

### Running as Background Service
**Windows (Task Scheduler):**
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger to "When computer starts"
4. Action: Start program `python.exe` with argument `path/to/class_automator.py`

**Linux/macOS (Cron):**
```bash
# Edit crontab
crontab -e

# Add line to start at boot
@reboot cd /path/to/TaskAuto && python class_automator.py
```

### Multiple Schedules
Create different config files for different schedules:
```bash
# Monday-Wednesday-Friday schedule
python class_automator.py --config config_mwf.py

# Tuesday-Thursday schedule  
python class_automator.py --config config_tt.py
```

### Customizing for Different Subjects
Modify the `find_and_join_class()` function to:
- Check class names/subjects
- Join specific classes based on time
- Handle different types of meetings (Teams, Zoom, etc.)

## 📞 Support & Updates

### When LPU Website Changes
If the website structure changes:
1. Open browser and inspect the login/class elements
2. Update `SELECTORS` in `config.py` with new element IDs/classes
3. Test with manual mode first
4. Update class joining logic if needed

### Getting Help
- Check log files for error details
- Try running in non-headless mode to see browser actions
- Verify website structure hasn't changed
- Test with manual login first

## ⚖️ Disclaimer

- This tool is for educational and personal use only
- Users are responsible for complying with LPU's terms of service
- Ensure you have permission to automate your account
- The authors are not responsible for any misuse or violations
- Always verify attendance manually as backup

## 🔄 Version History

- **v1.0.0**: Initial release with core automation features
- **v1.1.0**: Added comprehensive logging and error handling
- **v1.2.0**: Improved stability and configuration options

---

**Happy Automated Learning! 🎓**

*Remember to attend classes actively and use this tool responsibly.*