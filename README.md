# 🎮 EB Games Canada Monitor & Checkout Bot

A comprehensive GUI desktop application for monitoring EB Games Canada product availability and automating the checkout process with advanced features including proxy rotation and captcha solving.

## ✨ Features

### 🖥️ Modern GUI Interface
- **Product Monitoring Tab**: Configure product URLs and stock check intervals
- **Checkout Details Tab**: Store shipping address, payment information, and EB Games account credentials
- **Proxy Settings Tab**: Configure HTTP/HTTPS/SOCKS5 proxies with rotation support
- **Captcha Settings Tab**: Integrate with popular captcha solving services
- **Task Management Tab**: Real-time monitoring controls and activity logs

### 🔍 Backend Monitoring Engine
- Periodic stock availability checks at user-defined intervals
- Advanced stock detection using Selenium with undetected-chromedriver
- Proxy rotation to avoid rate limiting and detection
- Multiple stock state detection (in stock, out of stock, limited stock)

### 🛒 Automated Checkout Flow
- Automatic checkout trigger when product comes in stock
- Complete automation of EB Games Canada checkout process
- Shipping and payment information auto-fill
- Account login or guest checkout support
- Intelligent form field detection and filling

### 🔄 Proxy Rotation System
- Support for HTTP, HTTPS, and SOCKS5 proxies
- Sequential or random rotation modes
- Automatic proxy failure handling
- Format: `protocol://user:pass@host:port`

### 🤖 Captcha Solving Integration
- **Supported Services**:
  - 2Captcha
  - Anti-Captcha
  - CapSolver
  - CapMonster
- **Supported Captcha Types**:
  - reCAPTCHA v2
  - reCAPTCHA v3
  - hCaptcha
- Automatic captcha detection and solving during checkout

### 📦 Additional Features
- Configuration save/load to JSON file
- Real-time logging with timestamps and severity levels
- Comprehensive error handling and retry logic
- Clean, modern dark theme GUI using CustomTkinter
- Thread-safe operations keeping GUI responsive
- Sound notifications on stock detection

## 🔧 Installation

### Prerequisites
- Python 3.8 or higher
- Chrome browser installed
- Internet connection

### Setup Steps

1. **Clone or download this repository**
```bash
cd ebgames_bot
```

2. **Install required dependencies**
```bash
pip install -r requirements.txt
```

3. **Verify installation**
```bash
python main.py
```

## 🚀 Usage

### Starting the Application
```bash
python main.py
```

### Configuration

#### 1. Product Monitoring
- **Product URL**: Enter the full EB Games Canada product URL
  - Example: `https://www.ebgames.ca/ProductName`
- **Check Interval**: Set how often to check stock (in seconds)
  - Recommended: 5-10 seconds to avoid rate limiting
- **Auto-checkout**: Enable to automatically checkout when stock is detected
- **Sound Notification**: Enable sound alerts when product is in stock

#### 2. Checkout Details

**EB Games Account** (Optional - can use guest checkout):
- Email: Your EB Games account email
- Password: Your EB Games account password

**Shipping Address**:
- Full Name
- Address Line 1
- Address Line 2 (optional)
- City
- Province (e.g., ON, BC, QC)
- Postal Code (e.g., M5H 2N2)
- Phone Number

**Payment Information**:
- Card Number: 16-digit card number (no spaces)
- Expiry: MM/YY format (e.g., 12/25)
- CVV: 3-digit security code
- Cardholder Name: Name as it appears on card

#### 3. Proxy Settings (Optional)

**Enable Proxy Rotation**: Check to use proxies

**Proxy List** (one per line):
```
http://username:password@proxy1.example.com:8080
https://username:password@proxy2.example.com:3128
socks5://username:password@proxy3.example.com:1080
```

**Rotation Mode**:
- **Sequential**: Use proxies in order
- **Random**: Randomly select from available proxies

#### 4. Captcha Settings (Optional but Recommended)

**Select Captcha Service**:
- 2Captcha (https://2captcha.com)
- Anti-Captcha (https://anti-captcha.com)
- CapSolver (https://capsolver.com)
- CapMonster (https://capmonster.cloud)

**API Key**: Enter your captcha service API key

**Auto-solve**: Enable to automatically solve captchas during checkout

#### 5. Task Management

**Controls**:
- **▶️ Start Monitoring**: Begin monitoring the product
- **⏹️ Stop Monitoring**: Stop the monitoring process
- **Status Indicator**: Shows current bot status (Idle/Monitoring)

**Activity Log**:
- Real-time updates of all bot activities
- Timestamped entries with severity levels
- Clear log button to reset the display

### Saving and Loading Configuration

- **💾 Save Configuration**: Save all current settings to `config.json`
- **📂 Load Configuration**: Load previously saved settings

The configuration file is automatically loaded on startup if it exists.

## 📁 Project Structure

```
ebgames_bot/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── config.json            # Configuration file (auto-generated)
├── README.md              # This file
│
├── gui/
│   ├── __init__.py
│   └── main_window.py     # Main GUI window with tabs
│
├── core/
│   ├── __init__.py
│   ├── monitor.py         # Stock monitoring engine
│   ├── checkout.py        # Automated checkout flow
│   ├── proxy_manager.py   # Proxy rotation management
│   └── captcha_solver.py  # Captcha solving integration
│
└── utils/
    ├── __init__.py
    ├── config.py          # Configuration management
    └── logger.py          # Logging utilities
```

## ⚠️ Important Notes

### Legal and Ethical Considerations
- This bot is for **educational purposes only**
- Always respect website Terms of Service
- Use responsibly and ethically
- Be aware of local laws regarding automated purchasing
- Consider the impact on other customers

### Rate Limiting
- Don't set check intervals too low (< 3 seconds)
- Use proxies if making frequent requests
- EB Games may block or rate-limit aggressive requests

### Captcha Services
- Captcha solving services require paid API credits
- Test your API keys before using in production
- Captcha solving adds 20-60 seconds to checkout time

### Proxy Usage
- Free proxies are often unreliable
- Premium proxies provide better success rates
- Test proxies before using them for monitoring
- Proxies may slow down request times

### Browser Automation
- The checkout process runs in a visible browser window
- Don't interact with the browser while checkout is in progress
- Browser window will close automatically after checkout completes

## 🐛 Troubleshooting

### Application won't start
- Ensure Python 3.8+ is installed
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check that Chrome browser is installed

### Stock detection not working
- Verify the product URL is correct and accessible
- Check internet connection
- Try disabling proxies temporarily
- Increase check interval to avoid rate limiting

### Checkout fails
- Verify all required fields are filled correctly
- Check payment information is valid
- Ensure captcha service API key is correct
- Try running without proxies first

### Captcha solving fails
- Verify API key is correct and has credits
- Check captcha service status
- Try a different captcha service
- Some captchas may be unsolvable by automated services

### Proxy errors
- Verify proxy format is correct
- Test proxies individually
- Remove non-working proxies from list
- Check proxy authentication credentials

## 🔒 Security & Privacy

- **Configuration File**: Contains sensitive data (passwords, API keys, payment info)
  - Keep `config.json` secure and never share it
  - Add `config.json` to `.gitignore` if using version control
- **Payment Information**: Stored in plain text in config file
  - Consider using environment variables for sensitive data
  - Clear payment info from config when not in use
- **Captcha API Keys**: Keep your keys private
  - Monitor your captcha service balance regularly

## 📊 Logs

Application logs are stored in the `logs/` directory:
- `bot.log`: Detailed application logs with timestamps
- Logs include monitoring events, errors, and checkout attempts

## 🤝 Contributing

This is an educational project. Contributions, improvements, and suggestions are welcome:
- Bug fixes
- Feature enhancements
- Documentation improvements
- Code optimization

## 📝 License

This project is provided as-is for educational purposes.

## ⚡ Quick Start Example

1. Start the application: `python main.py`
2. Enter product URL: `https://www.ebgames.ca/PS5/Consoles`
3. Set check interval: `5` seconds
4. Fill in your shipping and payment details
5. (Optional) Add proxies and captcha service
6. Click **💾 Save Configuration**
7. Click **▶️ Start Monitoring**
8. Watch the Activity Log for updates
9. Bot will automatically checkout when product is in stock!

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the Activity Log for error messages
3. Verify all configuration settings
4. Test with a simpler configuration (no proxies/captcha)

---

**Disclaimer**: This software is provided for educational purposes only. The developers are not responsible for any misuse or violations of website Terms of Service. Use at your own risk and always act ethically and responsibly.
