from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="""
    Erstelle ein spannendes deutsches YouTube-Shorts-Skript
    mit ungefähr 60 Sekunden Länge.

    Thema: Eine überraschende wissenschaftliche Tatsache.
    Beginne mit einem starken Hook.
    Verwende einfache, spannende Sprache.
    Beende das Video mit einer Frage an die Zuschauer.
    Gib nur das fertige Skript aus.
    """
)

print(interaction.output_text)
