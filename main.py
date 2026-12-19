import os
import time
import discord
from discord.ext import commands

bot = commands.Bot(
    command_prefix="plu!",
    intents=discord.Intents.all(),
)
with open(
    file=os.path.join(
        os.path.dirname(p=__file__),
        "messages.txt",
    ),
    mode="r",
) as f:
    messages: list[str] = [*f.read().split(sep="\n")]


@bot.event
async def on_ready():
    print(f"Logged in as{bot.user.id}")
    await bot.tree.sync()


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    messages.append(
        f"{message.author.id}@{message.channel.id}/{time.time()}:{message.content!r}"
    )


@bot.hybrid_command()
async def echo(ctx: commands.Context, message: str):
    await ctx.send(content=message)
    await ctx.message.delete()


@bot.hybrid_command()
async def shutdown(
    ctx: commands.Context,
):
    await ctx.send(content="Shutting down...")
    await bot.close()


@bot.hybrid_command()
async def history(
    ctx: commands.Context,
    limit: int = 10,
):
    history_messages: str = "\n".join(messages[-limit:])
    await ctx.send(
        content=f"Here are the last{limit:,} messages!",
        file=discord.File(
            fp=history_messages,
            filename="history.txt",
        ),
    )


if __name__ == "__main__":
    bot.run(token=input("Enter your bot token: "))
