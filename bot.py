
import os
import asyncio
from pathlib import Path
from google import genai
import edge_tts

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="""
    Erstelle ein spannendes deutsches Wissensvideo.
    Länge: ungefähr 60 Sekunden.
    Thema: Eine überraschende wissenschaftliche Tatsache.
    Beginne mit einem starken Hook.
    Schreibe natürlich und fesselnd.
    Gib nur den gesprochenen Text aus.
    """
)

script = response.text

if not script:
    raise RuntimeError("Kein Skript erhalten")

Path("generated").mkdir(exist_ok=True)
Path("generated/script.txt").write_text(script, encoding="utf-8")

async def create_voice():
    voice = edge_tts.Communicate(
        script,
        voice="de-DE-ConradNeural",
        rate="+5%"
    )
    await voice.save("generated/voice.mp3")

asyncio.run(create_voice())

print("Skript und deutsche KI-Stimme erstellt!")
