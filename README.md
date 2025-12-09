# BitBot - Bitcoin Price Alert Bot

A simple Telegram bot that posts Bitcoin price updates every minute and celebrates milestone crossings.

## Features

- 📊 **Regular Price Updates** - Posts current BTC price every minute
- 🚀 **Milestone Alerts** - Special alerts when Bitcoin crosses $1,000 milestones (e.g., $100,000, $101,000)
- 🔄 **Smart Cooldown** - Each milestone is only celebrated once per 24 hours to avoid spam

## Message Examples

**Regular Update:**
```
Current Bitcoin Price: $98,989.00
```

**Milestone Alert:**
```
🚀 Milestone Alert

Bitcoin crossed $100,000!
```

## Setup

### 1. Create a Telegram Bot

1. Message [@BotFather](https://t.me/BotFather) on Telegram
2. Send `/newbot` and follow the prompts
3. Copy your bot token

### 2. Add Bot to Channel

1. Create a Telegram channel (or use existing one)
2. Add your bot as an **Administrator** to the channel
3. Give it permission to **Post Messages**
4. Get your channel ID:
   - For public channels: Use `@channelname`
   - For private channels: Forward a message to [@userinfobot](https://t.me/userinfobot) to get the ID

### 3. Configure Environment Variables

```bash
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHANNEL_ID=@your_channel_or_-100xxxxxxxxxx
```

## Deploy on Railway

### One-Click Deploy

1. Fork this repository
2. Go to [Railway](https://railway.app)
3. Click **New Project** → **Deploy from GitHub repo**
4. Select this repository
5. Add environment variables:
   - `TELEGRAM_BOT_TOKEN`
   - `TELEGRAM_CHANNEL_ID`
6. Deploy!

### Manual Setup

Railway will automatically detect the Python project and use the `Procfile`.

## Local Development

```bash
# Clone the repo
git clone https://github.com/DecentralizedJM/bitbot.git
cd bitbot

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your credentials

# Run the bot
python bot.py
```

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `TELEGRAM_BOT_TOKEN` | Bot token from @BotFather | `123456:ABC-DEF...` |
| `TELEGRAM_CHANNEL_ID` | Channel username or ID | `@mychannel` or `-1001234567890` |

## License

MIT
