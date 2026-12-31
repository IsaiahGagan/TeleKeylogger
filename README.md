# TeleKeylogger
This is a telegram keylogger I came up with that is simple yet bypasses windows defender. This is just a cybersecurity tool so please only use at your own discretion and also on your own devices. Please check local laws before use, as someone who uses your devices that have this running on them and is unaware may be a breach of privacy and the law.


============================================================
TELEGRAM SETUP GUIDE - KEYLOGGER V2
============================================================

1. Get Telegram Bot Token:
   - Open Telegram
   - Search for @BotFather
   - Send: /newbot
   - Choose a name for your bot
   - Choose a username (must end with "bot")
   - Copy the token you receive

   Example: 1234567890:ABCdefGHIjklMNOpqrsTUVwxyz

2. Get Your Chat ID:
   - Search for @userinfobot
   - Send /start
   - Copy your ID

   Example: 123456789

3. Edit the keylogger_v2_telegram.py file:
   - Find these lines:
     TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
     TELEGRAM_CHAT_ID = "YOUR_CHAT_ID_HERE"
   - Replace with your token and chat ID

4. Run the builder again: python build_v2.py

5. Run SystemHelperV2.exe as Administrator

============================================================