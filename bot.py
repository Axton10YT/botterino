import discord
import asyncio
from datetime import datetime, timezone
import math

# ─── CONFIG ───────────────────────────────────────────────────────────────────

TOKEN = "YOUR_BOT_TOKEN"
TARGET_DATE = datetime(2026, 6, 5, 0, 0, 0, tzinfo=timezone.utc)

# Add your friends' Discord user IDs here
FRIEND_IDS = [
    123456789012345678,
    987654321098765432,
]

# ──────────────────────────────────────────────────────────────────────────────

def get_countdown_str():
    now = datetime.now(timezone.utc)
    delta = TARGET_DATE - now
    if delta.total_seconds() <= 0:
        return None  # it's time
    days = delta.days
    hours, rem = divmod(delta.seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    return f"{days:02d}:{hours:02d}:{minutes:02d}:{seconds:02d}"

def get_message(countdown: str) -> str:
    now = datetime.now(timezone.utc)
    delta = TARGET_DATE - now
    days_left = delta.days
    hours_left = delta.total_seconds() / 3600

    if hours_left > 192:  # 8+ days (shouldn't happen but just in case)
        return f"**{countdown}**"

    elif hours_left > 144:  # 6-8 days
        return f"**{countdown}**\n\n*it's coming.*"

    elif hours_left > 96:  # 4-6 days
        return f"**{countdown}**\n\n*you should start paying attention.*"

    elif hours_left > 72:  # 3-4 days
        return f"**{countdown}**\n\n*check your window.*"

    elif hours_left > 48:  # 2-3 days
        return (
            f"**{countdown}**\n\n"
            "*check your window.\n"
            "no seriously.\n"
            "right now.*"
        )

    elif hours_left > 24:  # 1-2 days
        return (
            f"**{countdown}**\n\n"
            "*we don't have much time.\n"
            "stop what you're doing.\n"
            "don't go outside tonight.*"
        )

    elif hours_left > 12:  # 12-24 hours
        return (
            f"**{countdown}**\n\n"
            "*it's almost here.\n\n"
            "whatever you do,\n"
            "do not go outside.*"
        )

    elif hours_left > 6:  # 6-12 hours
        return (
            f"**{countdown}**\n\n"
            "*i tried to warn you.\n\n"
            "i'm sorry.\n"
            "i really am.*"
        )

    elif hours_left > 1:  # 1-6 hours
        return (
            f"**{countdown}**\n\n"
            "*it's here.\n\n"
            "lock your doors.\n"
            "don't answer if someone knocks.*"
        )

    else:
        return (
            f"**{countdown}**\n\n"
            "*it's today.\n\n"
            "you know what you did.*"
        )


async def main():
    countdown = get_countdown_str()
    if countdown is None:
        print("Countdown has ended.")
        return

    message = get_message(countdown)

    intents = discord.Intents.default()
    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        print(f"Logged in as {client.user}")
        failed = []

        for user_id in FRIEND_IDS:
            try:
                user = await client.fetch_user(user_id)
                await user.send(message)
                print(f"DMed {user.name}")
                await asyncio.sleep(1)  # don't get rate limited
            except Exception as e:
                print(f"Failed to DM {user_id}: {e}")
                failed.append(user_id)

        if failed:
            print(f"Failed IDs: {failed}")

        await client.close()

    await client.start(TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
