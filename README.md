# Discord AutoMod Bot

Moderation for Discord servers, built on discord.py. It deletes messages that break your rules, tells the author why, and logs every action to a mod channel.

[![tests](https://github.com/Markoksa/discord-automod-bot/actions/workflows/tests.yml/badge.svg)](https://github.com/Markoksa/discord-automod-bot/actions/workflows/tests.yml) ![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0d1117?style=flat-square&logo=python&logoColor=7fd9bd) ![Docker](https://img.shields.io/badge/docker-ready-0d1117?style=flat-square&logo=docker&logoColor=7fd9bd) ![MIT license](https://img.shields.io/badge/license-MIT-0d1117?style=flat-square)

## Rules

- Banned words, whole-word match
- Discord invite links
- Links outside an allowed-domain list, subdomains allowed, lookalike domains blocked
- Mention spam
- Excessive caps
- Message flooding, sliding window per user
- Members with Manage Messages are exempt by default. To test with an admin or owner account, set `"exempt_moderators": false` in `config.json` or run with `AUTOMOD_ENFORCE_ON_MODERATORS=1`. Turn it back on for real use.

## Setup

1. Create an application in the Discord Developer Portal, add a bot, and enable **Message Content Intent**.
2. Invite it with the **Manage Messages** permission.
3. Install and run it:

```bash
pip install -r requirements.txt
cp config.example.json config.json
DISCORD_TOKEN=your-token LOG_CHANNEL_ID=123456789 python -m automod.bot
```

`config.json` holds the rules: banned words, allowed domains, mention and flood limits, and whether moderators are exempt.

## Docker

```bash
docker build -t automod-bot .
docker run -e DISCORD_TOKEN=your-token automod-bot
```

Mount your own config with `-v $(pwd)/config.json:/app/config.json`.

## Design

`automod/rules.py` holds every rule with no Discord dependency, so the rules can be tested without a gateway. `automod/bot.py` is a thin discord.py layer.

## Tests

```bash
pytest
```

5 tests cover the rules: word matching, invite and lookalike-domain detection, mention limits, caps and flood windows. The Discord connection itself needs a real token, so try it once in your own server.

## License

MIT
