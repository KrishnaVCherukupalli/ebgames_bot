# 🚀 Quick Start Guide - EB Games Canada Bot

## 📋 Prerequisites Check

Before starting, ensure you have:
- [ ] Python 3.8+ installed (`python --version`)
- [ ] Chrome browser installed
- [ ] Internet connection
- [ ] EB Games Canada product URL ready
- [ ] (Optional) Captcha service API key
- [ ] (Optional) Proxy list

## 🔧 Installation (5 minutes)

### Step 1: Install Dependencies
```bash
cd ebgames_bot
pip install -r requirements.txt
```

### Step 2: Test Installation
```bash
python main.py
```
You should see the GUI window open.

## 🎯 Basic Usage (First Time)

### Scenario 1: Simple Monitoring (No Checkout)

1. **Launch the application**
   ```bash
   python main.py
   ```

2. **Product Monitor Tab**
   - Product URL: `https://www.ebgames.ca/YourProduct`
   - Check Interval: `5` (seconds)
   - Uncheck "Auto-checkout when in stock" (for testing)

3. **Task Management Tab**
   - Click "▶️ Start Monitoring"
   - Watch the Activity Log for updates
   - Click "⏹️ Stop Monitoring" when done

### Scenario 2: Full Auto-Checkout Setup

#### Step 1: Product Monitoring
- Product URL: Full EB Games product URL
- Check Interval: `5-10` seconds recommended
- ✅ Auto-checkout when in stock
- ✅ Play sound on stock detection

#### Step 2: Checkout Details

**EB Games Account** (or leave empty for guest):
- Email: `your@email.com`
- Password: `yourpassword`

**Shipping Address**:
- Full Name: `John Doe`
- Address Line 1: `123 Main Street`
- City: `Toronto`
- Province: `ON`
- Postal Code: `M5H 2N2`
- Phone: `416-555-0123`

**Payment Information**:
- Card Number: `4111111111111111` (use your real card)
- Expiry: `12/25`
- CVV: `123`
- Cardholder Name: `John Doe`

#### Step 3: Save Configuration
- Click "💾 Save Configuration"
- Your settings are now saved to `config.json`

#### Step 4: Start Monitoring
- Go to "Task Management" tab
- Click "▶️ Start Monitoring"
- The bot will check stock every 5-10 seconds
- When in stock, it will automatically checkout!

## 🔒 Advanced Setup

### Adding Proxy Support

1. **Proxy Settings Tab**
   - ✅ Enable Proxy Rotation
   - Add proxies (one per line):
     ```
     http://user:pass@proxy1.com:8080
     http://user:pass@proxy2.com:3128
     socks5://user:pass@proxy3.com:1080
     ```
   - Rotation Mode: `Random` (recommended)

### Adding Captcha Solving

1. **Sign up for a captcha service**:
   - 2Captcha: https://2captcha.com (Recommended for beginners)
   - Get your API key from the dashboard

2. **Captcha Settings Tab**:
   - Service: `2Captcha`
   - API Key: `your_api_key_here`
   - ✅ Automatically solve captchas during checkout

## 📊 Understanding the Activity Log

```
[2024-01-15 10:30:00] [INFO] Monitor engine started
[2024-01-15 10:30:00] [INFO] Stock check #1
[2024-01-15 10:30:03] [INFO] Product is out of stock
[2024-01-15 10:30:08] [INFO] Stock check #2
[2024-01-15 10:30:11] [SUCCESS] ✓ PRODUCT IS IN STOCK!
[2024-01-15 10:30:11] [INFO] Starting auto-checkout process...
[2024-01-15 10:30:15] [INFO] === Starting Automated Checkout ===
[2024-01-15 10:30:20] [INFO] Adding product to cart...
[2024-01-15 10:30:22] [INFO] ✓ Product added to cart
```

## ⚡ Testing Your Setup

### Test 1: Stock Detection
1. Use a product URL you know is in stock
2. Set check interval to 10 seconds
3. Disable auto-checkout
4. Start monitoring
5. Check if the log shows "Product is in stock"

### Test 2: Configuration Save/Load
1. Fill in some test data
2. Click "Save Configuration"
3. Close the application
4. Restart the application
5. Verify all fields are populated

### Test 3: Proxy Connection (if using proxies)
1. Enable proxy rotation
2. Add one proxy
3. Start monitoring
4. Check if requests go through the proxy
5. Check Activity Log for proxy-related messages

## 🐛 Common Issues

### Issue: "Could not find 'Add to Cart' button"
**Solution**: The product page structure may have changed. Check if the product is actually in stock on the website.

### Issue: "Captcha solving timeout"
**Solution**: 
- Verify your API key has credits
- Try a different captcha service
- Check your internet connection

### Issue: "Proxy connection failed"
**Solution**:
- Test proxies individually
- Verify proxy format: `protocol://user:pass@host:port`
- Try without proxies first

### Issue: Checkout fails
**Solution**:
- Verify all required fields are filled
- Check payment information is correct
- Try manual checkout once to verify account works

## 💡 Best Practices

### For Monitoring:
- ✅ Use 5-10 second intervals (not too aggressive)
- ✅ Enable sound notifications
- ✅ Keep Activity Log visible
- ❌ Don't use intervals < 3 seconds (may get rate limited)

### For Proxies:
- ✅ Use premium/paid proxies for better reliability
- ✅ Test proxies before adding them
- ✅ Use random rotation for better distribution
- ❌ Don't use too many proxies (3-5 is usually enough)

### For Security:
- ✅ Keep `config.json` secure (contains passwords)
- ✅ Use `.env` file for sensitive data
- ✅ Regularly update your captcha API balance
- ❌ Don't share your config file

## 🎓 Tutorial: Your First Successful Checkout

1. **Preparation (5 minutes)**
   - Install dependencies
   - Find a product URL
   - Prepare shipping/payment info

2. **Configuration (5 minutes)**
   - Fill all checkout details
   - Set check interval to 5 seconds
   - Enable auto-checkout
   - Save configuration

3. **Testing (2 minutes)**
   - Start with a product you know is in stock
   - Start monitoring
   - Verify stock detection works

4. **Live Monitoring (Variable)**
   - Switch to your actual target product
   - Start monitoring
   - Wait for stock detection
   - Automated checkout begins!

5. **Verification (1 minute)**
   - Check Activity Log for "CHECKOUT COMPLETED SUCCESSFULLY!"
   - Verify order on EB Games website
   - Check email confirmation

## 📞 Need Help?

1. Check the main README.md for detailed documentation
2. Review the Troubleshooting section
3. Check Activity Log for specific error messages
4. Start with simplest configuration first (no proxies, no captcha)
5. Gradually add features once basic monitoring works

## 🚨 Important Reminders

- This bot is for **educational purposes only**
- Always respect EB Games Terms of Service
- Don't abuse the monitoring feature (reasonable intervals only)
- Test thoroughly before using for real purchases
- Keep your payment information secure
- Monitor your captcha service balance

---

**Ready to start?** Run `python main.py` and begin with Scenario 1 above! 🎮
