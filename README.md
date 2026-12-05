# Discord AutoMod Bot

Moderation bot for Discord servers built with discord.py. Removes messages that break the rules and logs each action to a mod channel.

## Rules
- Banned words (whole-word match)
- Invite links
- Links outside an allowed-domain list (subdomains supported, lookalike domains blocked)
- Mention spam
- Excessive caps
- Message flooding (per user, sliding window)
- Members with the Manage Messages permission are exempt by default. To test the bot with an admin or owner account, set `"exempt_moderators": false` in config.json, or run with `AUTOMOD_ENFORCE_ON_MODERATORS=1`. Turn it back on for real use.

## Setup
1. Create an application at the Discord Developer Portal, add a bot, and enable **Message Content Intent**.
2. Invite it with the **Manage Messages** permission.
3. ```bash
   pip install -r requirements.txt
   cp config.example.json config.json
   DISCORD_TOKEN=your-token LOG_CHANNEL_ID=123456789 python -m automod.bot
   ```

## Docker
```bash
docker build -t automod-bot .
docker run -e DISCORD_TOKEN=your-token automod-bot
```
Mount your own config with `-v $(pwd)/config.json:/app/config.json`.

## Design
`automod/rules.py` holds all rule logic with no Discord dependency, so it is unit tested. `automod/bot.py` is a thin discord.py layer.

## Tests
```bash
pytest
```
The rules are fully tested. Live test: with a real bot token in a private test server, the bot connected and read messages with the intents above. The Discord connection itself needs a real bot token, so test it once on your own server.
