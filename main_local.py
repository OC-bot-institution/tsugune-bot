import discord
import os
from dotenv import load_dotenv

from discord.ext import commands
import asyncio


from generateUSTX import synthesize

load_dotenv()
api_key = os.getenv("YOISAME")


# インテントの生成
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!",intents=intents)


# 現在接続しているボイスクライアント
voice_client = None

console_task = None
# discordと接続した時に呼ばれる
@bot.event
async def on_ready():
    global console_task
    await bot.tree.sync()
    if console_task is None or console_task.done():
        console_task = asyncio.create_task(console_loop())

    print(f"ログインしました: {bot.user}")


async def vc_command(command, message):
    global voice_client
    # VCに参加
    if command == "join":
        try:
            channel_id = int(message.strip())
            #channel_id = 1534055479049981976
            channel = bot.get_channel(channel_id)

            if channel is None:
                channel = await bot.fetch_channel(channel_id)

            if not isinstance(channel, discord.VoiceChannel):
                print("ボイスチャンネルではありません")
                return

            if voice_client and voice_client.is_connected():
                await voice_client.move_to(channel)
            else:
                voice_client = await channel.connect()

        except ValueError:
            print("使用方法: join <チャンネルID>")

        except discord.DiscordException as e:
            print("VC接続エラー:", e)

        return

    # 音声ファイルを再生
    if command == "speak":
        try:
            if voice_client is None or not voice_client.is_connected():
                print("VCに接続していません")
                return

            file_path = "sounds/aaa.mp3"

            print(f"音声を生成中: {message}")

            # 音声合成を別スレッドで実行
            await asyncio.to_thread(synthesize, message, file_path)

            file_path = "sounds/aaa_Track1.wav"

            if not os.path.isfile(file_path):
                print("音声ファイルが見つかりません:", file_path)
                return

            # すでに再生中なら停止
            if voice_client.is_playing():
                voice_client.stop()

            # 音声ファイルを再生
            source = discord.FFmpegPCMAudio(file_path)

            print("再生開始")
            voice_client.play(
                source,
                after=lambda error: print(
                    f"再生終了: {error}" if error else "再生終了"
                )
            )

        except Exception as e:
            print("再生エラー:", repr(e))

        return

    if command == "sound":
        try:
            if voice_client is None or not voice_client.is_connected():
                print("VCに接続していません")
                return

            file_path = message

            if not os.path.isfile(file_path):
                print("音声ファイルが見つかりません:", file_path)
                return

            # すでに再生中なら停止
            if voice_client.is_playing():
                voice_client.stop()

            # 音声ファイルを再生
            source = discord.FFmpegPCMAudio(file_path)

            print("再生開始")
            voice_client.play(
                source,
                after=lambda error: print(
                    f"再生終了: {error}" if error else "再生終了"
                )
            )

        except Exception as e:
            print("再生エラー:", repr(e))

        return
    
    if command == "test":
        try:
            if voice_client is None or not voice_client.is_connected():
                print("VCに接続していません")
                return

            file_path = "sounds/aaa.mp3"

            print(f"音声を生成中: {message}")

            # 音声合成を別スレッドで実行
            await asyncio.to_thread(synthesize, message, file_path)

            file_path = "aaa_Track1.wav"

            if not os.path.isfile(file_path):
                print("音声ファイルが見つかりません:", file_path)
                return

            # すでに再生中なら停止
            if voice_client.is_playing():
                voice_client.stop()

            # 音声ファイルを再生
            source = discord.FFmpegPCMAudio(file_path)

            print("再生開始")
            # voice_client.play(
            #     source,
            #     after=lambda error: print(
            #         f"再生終了: {error}" if error else "再生終了"
            #     )
            # )

        except Exception as e:
            print("再生エラー:", repr(e))

        return
    
    # 再生停止
    if command == "stop":
        if voice_client and voice_client.is_playing():
            voice_client.stop()
            print("再生を停止しました")
        else:
            print("現在再生していません")

        return

    # VCから退出
    if command == "leave":
        if voice_client and voice_client.is_connected():
            await voice_client.disconnect()
            voice_client = None
            print("VCから退出しました")
        else:
            print("VCに接続していません")

        return


async def send_message_command(text):
    try:
        channel_id, message = text.split(maxsplit=1)
        channel_id = int(channel_id)

        channel = bot.get_channel(channel_id)

        if channel is None:
            print("チャンネルが見つかりません")
            return

        await channel.send(message)
        print(f"メッセージを送信しました: {message}")

    except ValueError:
        # チャンネルIDとメッセージが分割できない場合は無視
        return

    except Exception as e:
        print("エラー:", e)




async def console_loop():
    global voice_client
    await bot.wait_until_ready()

    while True:
        text = await asyncio.to_thread(input, ">>> ")
        try:
            command, message = text.split(maxsplit=1)
        except ValueError:
            command = text
            message = ""
        command = command.lower()
        if command in ["join","speak","leave","test","sound"]:
            await vc_command(command,message)
        elif command == "send":
            await send_message_command(message)

# クライアントの実行
bot.run(api_key)