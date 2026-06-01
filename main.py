import os
import asyncio
from telethon import TelegramClient, events
from telethon.sessions import StringSession

# Railway Variables මඟින් දත්ත ලබා ගැනීම
API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
SESSION_STRING = os.environ.get("SESSION_STRING")

TARGET_BOT = 'BNBMININGPROROBOT'

# StringSession එක ආධාරයෙන් Client එක සකස් කිරීම
client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

# 1. පැයකට වරක් "✦ Hourly Rewards" යවන කාර්යය
async def send_hourly_reward():
    while True:
        try:
            # පණිවිඩය යැවීම
            await client.send_message(TARGET_BOT, '✦ Hourly Rewards')
            print("✦ Hourly Rewards පණිවිඩය යවන ලදී.")
        except Exception as e:
            print(f"පණිවිඩය යැවීමේදී දෝෂයක්: {e}")
        
        # පැයක් (තත්පර 3600 ක්) රැඳී සිටීම
        await asyncio.sleep(3600)

# 2. අලුත් පණිවිඩ ආ විට බොත්තම Click කරන කාර්යය
@client.on(events.NewMessage(chats=TARGET_BOT))
async def handle_new_message(event):
    # පණිවිඩයේ බොත්තම් (buttons) ඇත්දැයි පරීක්ෂා කිරීම
    if event.message.buttons:
        # සියලුම බොත්තම් පරීක්ෂා කිරීම
        for row in event.message.buttons:
            for button in row:
                # බොත්තමේ නමේ "Claim Bonus" තිබේදැයි බැලීම (Emoji මඟහැරීමට මෙය පහසුයි)
                if 'Claim Bonus' in button.text:
                    print("Claim Bonus බොත්තම හමු විය! ක්ලික් කරමින්...")
                    # Bot block වීම වැළැක්වීමට තත්පර 2ක් රැඳී සිට click කරමු
                    await asyncio.sleep(2)
                    await button.click()
                    print("බොත්තම සාර්ථකව ක්ලික් කරන ලදී!")
                    return # ක්ලික් කළ පසු ඉන් පිටවීම

# ප්‍රධාන කාර්යයන් එකට ක්‍රියාත්මක කිරීම
async def main():
    await client.start()
    print("Userbot එක සාර්ථකව Railway මත ක්‍රියාත්මක වේ...")
    
    # පණිවිඩ යැවීමේ loop එක Background Task එකක් ලෙස ධාවනය කිරීම
    client.loop.create_task(send_hourly_reward())
    
    # Event listener එක දිගටම ක්‍රියාත්මක කර තැබීම
    await client.run_until_disconnected()

# කේතය ආරම්භ කිරීම
if __name__ == '__main__':
    client.loop.run_until_complete(main())
