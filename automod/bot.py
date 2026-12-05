"""discord.py wiring. Requires DISCORD_TOKEN and the Message Content intent enabled in the developer portal."""
import json
import os

import discord

from .rules import AutoMod, Config


def load_config(path: str = "config.json") -> Config:
    config = Config(**json.load(open(path))) if os.path.exists(path) else Config()
    if os.environ.get("AUTOMOD_ENFORCE_ON_MODERATORS") == "1":
        config.exempt_moderators = False
    return config


class ModBot(discord.Client):
    def __init__(self, automod: AutoMod, log_channel_id: int | None = None):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(intents=intents)
        self.automod = automod
        self.log_channel_id = log_channel_id

    async def on_ready(self):
        print(f"Logged in as {self.user}")

    async def on_message(self, message: discord.Message):
        if message.author.bot or message.guild is None:
            return
        if self.automod.cfg.exempt_moderators and message.author.guild_permissions.manage_messages:
            return
        reason = self.automod.check(message.author.id, message.content, len(message.mentions))
        if not reason:
            return
        try:
            await message.delete()
            await message.channel.send(f"{message.author.mention} message removed: {reason}.", delete_after=8)
        except discord.Forbidden:
            print("Missing 'Manage Messages' permission")
            return
        if self.log_channel_id and (ch := self.get_channel(self.log_channel_id)):
            await ch.send(f"Removed message from {message.author} in {message.channel.mention}: {reason}")


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Set DISCORD_TOKEN")
    log_id = os.environ.get("LOG_CHANNEL_ID")
    ModBot(AutoMod(load_config()), int(log_id) if log_id else None).run(token)
