"""VIP+ sync for The Money Club.

Builds vip.json from the Discord server:
  * who currently has the VIP+ role (Patreon adds/removes it automatically), and
  * the VRChat name each of them posted in the #vip-vrchat-name channel.

Runs in GitHub Actions. Needs the DISCORD_BOT_TOKEN secret. Uses only the Python standard library.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

GUILD_ID = "1581421022022860902"      # The Money Club Discord server
ROLE_NAME = "VIP+"
CHANNEL_NAME = "vip-vrchat-name"
OUT_FILE = "vip.json"
API = "https://discord.com/api/v10"
TOKEN = os.environ.get("DISCORD_BOT_TOKEN", "").strip()


def call(method, path, body=None):
    for _ in range(5):
        req = urllib.request.Request(API + path, method=method)
        req.add_header("Authorization", "Bot " + TOKEN)
        req.add_header("User-Agent", "MoneyClubVipSync (github-actions, 1.0)")
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, data=data, timeout=30) as r:
                raw = r.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = float(json.loads(e.read() or b"{}").get("retry_after", 2))
                time.sleep(wait + 0.25)
                continue
            print(f"Discord said {e.code} for {method} {path}: {e.read()[:300]!r}")
            if "/members" in path and e.code == 403:
                print("-> Turn on 'Server Members Intent' on the bot's page in the Discord Developer Portal.")
            raise
    raise RuntimeError("Discord kept rate limiting " + path)


def clean_name(text):
    line = (text or "").strip().splitlines()[0].strip() if (text or "").strip() else ""
    for prefix in ("vrchat:", "vrchat name:", "name:", "/vrchat"):
        if line.lower().startswith(prefix):
            line = line[len(prefix):].strip()
    line = line.strip("`*_\"' ")
    return line[:32]


def main():
    if not TOKEN:
        print("DISCORD_BOT_TOKEN secret is not set yet - nothing to do.")
        return

    roles = call("GET", f"/guilds/{GUILD_ID}/roles")
    role = next((r for r in roles if r["name"] == ROLE_NAME), None)
    if role is None:
        sys.exit(f"No role called {ROLE_NAME} in the server.")
    role_id = role["id"]

    # everyone who currently holds VIP+
    vip_ids, after = set(), "0"
    while True:
        page = call("GET", f"/guilds/{GUILD_ID}/members?limit=1000&after={after}")
        if not page:
            break
        for m in page:
            if role_id in m.get("roles", []) and not m["user"].get("bot"):
                vip_ids.add(m["user"]["id"])
        if len(page) < 1000:
            break
        after = page[-1]["user"]["id"]

    # newest message per person in #vip-vrchat-name = their VRChat name
    chans = call("GET", f"/guilds/{GUILD_ID}/channels")
    chan = next((c for c in chans if c["name"] == CHANNEL_NAME), None)
    if chan is None:
        sys.exit(f"No channel called #{CHANNEL_NAME} in the server.")
    names, latest_msg, before, seen = {}, {}, None, 0
    while seen < 2000:
        q = f"/channels/{chan['id']}/messages?limit=100" + (f"&before={before}" if before else "")
        msgs = call("GET", q)
        if not msgs:
            break
        for msg in msgs:                       # newest first
            uid = msg["author"]["id"]
            if uid in names or msg["author"].get("bot"):
                continue
            n = clean_name(msg.get("content"))
            if n:
                names[uid] = n
                latest_msg[uid] = msg
        seen += len(msgs)
        before = msgs[-1]["id"]
        if len(msgs) < 100:
            break

    vip_names = sorted({names[u] for u in vip_ids if u in names}, key=str.lower)
    missing = len([u for u in vip_ids if u not in names])

    # thumbs-up the message we are using, so members can see it worked
    for uid in vip_ids:
        msg = latest_msg.get(uid)
        if msg and not any(r.get("me") and r["emoji"]["name"] == "✅" for r in msg.get("reactions", [])):
            try:
                call("PUT", f"/channels/{chan['id']}/messages/{msg['id']}/reactions/%E2%9C%85/@me")
            except urllib.error.HTTPError as e:
                print("could not react:", e.code)

    old = None
    if os.path.exists(OUT_FILE):
        try:
            with open(OUT_FILE, encoding="utf-8") as f:
                old = json.load(f).get("vip")
        except Exception:
            old = None
    print(f"VIP+ role holders: {len(vip_ids)}, with VRChat names: {len(vip_names)}, no name posted yet: {missing}")
    if old == vip_names:
        print("No change.")
        return
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump({"vip": vip_names}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("vip.json updated.")


if __name__ == "__main__":
    main()
