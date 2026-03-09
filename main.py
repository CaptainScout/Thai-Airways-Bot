import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os


load_dotenv()
token = os.getenv("DISCORD_TOKEN")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

colour = 0xF5C542

@bot.event
async def on_ready():
    print(f"We Are Online")

import asyncio

@bot.command()
@commands.has_role("Founder")
async def PROMO(ctx, member: discord.Member, old_rank, new_rank):

    channel1 = bot.get_channel(1475101298637410372)
    log = bot.get_channel(1478268327615926372)

    ranks = {
        "JFO": "Junior First Officer (JFO)",
        "FO": "First Officer (FO)",
        "SFO": "Senior First Officer (SFO)",
        "CPT": "Captain (CPT)",
        "SCPT": "Senior Captain (SCPT)",
        "OBS": "Observer (OBS)"
    }

    old = ranks.get(old_rank.upper(), "Observer (OBS)")
    new = ranks.get(new_rank.upper(), "Observer (OBS)")

    if channel1 is None or log is None:
        await ctx.send("❌ Channel not found.")
        return

    await log.send(
        f"ATTENTION <@749914634059776020>\n"
        f"{ctx.author.mention} has promoted {member.mention} from {old} to {new}"
    )

    await channel1.send(
f""" 📢🎖️ PROMOTION ANNOUNCEMENT 🎖️📢

We are pleased to announce that **{member.mention}**   has been promoted from **{old}** to **{new}**  in Thai Airways Virtual 🇹🇭✈️

This promotion reflects dedication, professionalism, and commitment to our standards 👨‍✈️📈

👏 Congratulations and keep flying with excellence!

🛫 Fly Safe 💺 | Fly Smart 🧠 | Fly Thai 🇹🇭✈️

Regards,
<@749914634059776020>
🗂️ Operations Manager
"""
    )

    await ctx.message.delete()


@PROMO.error
async def PROMO_error(ctx, error):
    await ctx.send("heyy")
    if isinstance(error, commands.MissingRole):
        msg = await ctx.send(f"{ctx.author.mention} you don't have permission.")
        await ctx.message.delete()
        await asyncio.sleep(5)
        await msg.delete()

@bot.command()
@commands.has_role("Founder")
async def CER(ctx, lnk : str):
    await ctx.send(lnk)



@bot.command()
async def hello(ctx):

    embed = discord.Embed(
        title="🇹🇭 Thai Airways Virtual",
        description=f"Hello {ctx.author.mention}! Welcome aboard Thai Airways Virtual ✈️",
        color=0xF5C542
    )

    # VA Logo (small image on the side)
    embed.set_thumbnail(url=ctx.author.avatar.url)

    # Main VA banner / aircraft image
    embed.set_image(url="https://cdn.discordapp.com/attachments/1475101299438522453/1479467937583730708/embed_banner.png?ex=69ac2563&is=69aad3e3&hm=5a059cd8797174fff21d928fa4feabf5fa9c40d534eace382083e28c9b1059cb&")

    embed.add_field(
        name="🛫 Start Your Journey",
        value="Explore our airline, log flights, and enjoy flying with our community!",
        inline=False
    )

    embed.set_footer(
        text="Fly Safe • Fly Smart • Fly Thai 🇹🇭✈️"
    )

    await ctx.send(embed=embed)


@bot.command()
@commands.has_role("Founder")
async def clear(ctx, amount : int):
    await ctx.channel.purge(limit=amount+1)
    msg = await ctx.send(f"Deleted {amount} messages")
    await asyncio.sleep(5)
    await msg.delete()

bot.run(token, log_handler=handler, log_level=logging.DEBUG)