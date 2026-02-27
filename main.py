import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} 온라인!')

@bot.command(name='테러')
@commands.has_permissions(administrator=True)
@commands.bot_has_permissions(manage_channels=True)
async def terror(ctx):
    await ctx.send("이름 바꾸기 시작... (천천히 갑니다)")

    success = 0
    failed = 0

    for channel in list(ctx.guild.channels):
        try:
            if isinstance(channel, discord.CategoryChannel):
                await channel.edit(name="털렸쥬")
            else:
                await channel.edit(name="털렸넼ㅋ")
            success += 1
            await asyncio.sleep(0.5)
        except:
            failed += 1

    await ctx.send(f"완료!\n성공: {success}개\n실패: {failed}개")

@terror.error
async def terror_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("너 관리자 아님 ㅋㅋ 못 씀")
    elif isinstance(error, commands.BotMissingPermissions):
        await ctx.send("봇한테 Manage Channels 권한 줘야 해")
    else:
        await ctx.send(f"에러: {error}")

bot.run(os.getenv('TOKEN'))
