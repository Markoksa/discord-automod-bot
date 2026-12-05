from automod.rules import AutoMod, Config


def mod(**kw):
    return AutoMod(Config(**kw))


def test_banned_word_whole_word_only():
    m = mod(banned_words=["scam"])
    assert m.check(1, "this is a SCAM!") == "banned word"
    assert m.check(1, "scampi for dinner") is None


def test_invites_and_links():
    m = mod(allowed_domains=["github.com"])
    assert m.check(1, "join discord.gg/abc123") == "invite link"
    assert m.check(1, "see https://github.com/x/y") is None
    assert m.check(1, "see https://docs.github.com/a") is None
    assert m.check(1, "see https://evil.com/github.com") == "link not allowed"
    assert m.check(1, "see https://notgithub.com") == "link not allowed"


def test_mentions_and_caps():
    m = mod(max_mentions=2)
    assert m.check(1, "hi", mention_count=3) == "mention spam"
    assert m.check(1, "STOP SHOUTING AT EVERYONE HERE") == "excessive caps"
    assert m.check(1, "OK") is None


def test_spam_window_and_per_user():
    m = mod(spam_messages=3, spam_window=10)
    assert all(m.check(1, f"m{i}", now=i) is None for i in range(3))
    assert m.check(1, "m4", now=3.5) == "message spam"
    assert m.check(2, "hello", now=3.5) is None          # other user unaffected
    assert m.check(1, "later", now=100) is None          # window expired


def test_moderator_exemption_flag_defaults_on():
    assert Config().exempt_moderators is True
    assert Config(exempt_moderators=False).exempt_moderators is False
