"""Moderation rules. Pure Python, independent of discord.py so it is fully testable."""
from __future__ import annotations

import re
import time
from collections import defaultdict, deque
from dataclasses import dataclass, field

URL_RE = re.compile(r"https?://\S+", re.I)
INVITE_RE = re.compile(r"(discord\.gg|discord(?:app)?\.com/invite)/\w+", re.I)


@dataclass
class Config:
    banned_words: list[str] = field(default_factory=list)
    allowed_domains: list[str] = field(default_factory=list)
    block_invites: bool = True
    max_mentions: int = 5
    spam_messages: int = 5
    spam_window: float = 10.0
    max_caps_ratio: float = 0.7
    caps_min_length: int = 12
    exempt_moderators: bool = True


class AutoMod:
    def __init__(self, config: Config):
        self.cfg = config
        self._history: dict[int, deque] = defaultdict(deque)

    def check(self, user_id: int, content: str, mention_count: int = 0, now: float | None = None) -> str | None:
        """Return a violation reason, or None if the message is fine."""
        now = time.monotonic() if now is None else now
        low = content.lower()

        for w in self.cfg.banned_words:
            if re.search(rf"\b{re.escape(w.lower())}\b", low):
                return "banned word"
        if self.cfg.block_invites and INVITE_RE.search(content):
            return "invite link"
        for url in URL_RE.findall(content):
            host = re.sub(r"^https?://", "", url, flags=re.I).split("/")[0].lower()
            if not any(host == d or host.endswith("." + d) for d in self.cfg.allowed_domains):
                return "link not allowed"
        if mention_count > self.cfg.max_mentions:
            return "mention spam"
        letters = [c for c in content if c.isalpha()]
        if len(letters) >= self.cfg.caps_min_length and sum(c.isupper() for c in letters) / len(letters) > self.cfg.max_caps_ratio:
            return "excessive caps"

        hist = self._history[user_id]
        hist.append(now)
        while hist and now - hist[0] > self.cfg.spam_window:
            hist.popleft()
        if len(hist) > self.cfg.spam_messages:
            return "message spam"
        return None
