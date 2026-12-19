
import os
from pathlib import Path
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="""
    Erstelle ein spannendes deutsches YouTube-Shorts-Skript
    mit ungefähr 60 Sekunden Länge.

    Thema: Eine überraschende wissenschaftliche Tatsache.
    Beginne mit einem starken Hook.
    Verwende einfache, spannende Sprache.
    Beende das Video mit einer Frage an die Zuschauer.
    Gib nur das fertige Skript aus.
    """
)

script = response.text

if not script:
    raise RuntimeError("Gemini hat kein Skript zurückgegeben.")

Path("generated").mkdir(exist_ok=True)
Path("generated/script.txt").write_text(script, encoding="utf-8")

print("Videoskript erfolgreich erstellt!")
print(script)
