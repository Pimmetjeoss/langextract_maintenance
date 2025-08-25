import langextract as lx
import textwrap
from dotenv import load_dotenv
import os

# Laad environment variables
load_dotenv()

print("LangExtract Test Script")
print("-" * 50)

# Controleer of API key geladen is
api_key = os.getenv('LANGEXTRACT_API_KEY')
if api_key:
    print(f"✓ API Key gevonden (begint met: {api_key[:10]}...)")
else:
    print("✗ API Key niet gevonden! Check je .env bestand")
    exit(1)

# Definieer extractie taak
prompt = textwrap.dedent("""\
    Extraheer personen, locaties, en belangrijke acties uit de tekst.
    Gebruik exacte tekst. Voeg context toe via attributen.""")

# Voorbeelden voor het model
examples = [
    lx.data.ExampleData(
        text="Peter fietste naar Amsterdam voor zijn sollicitatiegesprek.",
        extractions=[
            lx.data.Extraction(
                extraction_class="persoon",
                extraction_text="Peter",
                attributes={"actie": "fietsen", "doel": "sollicitatie"}
            ),
            lx.data.Extraction(
                extraction_class="locatie",
                extraction_text="Amsterdam",
                attributes={"type": "stad", "functie": "bestemming"}
            ),
            lx.data.Extraction(
                extraction_class="actie",
                extraction_text="sollicitatiegesprek",
                attributes={"type": "zakelijk", "status": "gepland"}
            ),
        ]
    )
]

# Test tekst
test_tekst = """
Sarah reed vanmorgen naar Rotterdam voor een belangrijke presentatie. 
Onderweg stopte ze bij een tankstation in Utrecht om koffie te halen.
Ze was nerveus maar goed voorbereid.
"""

print("\nInput tekst:")
print(test_tekst)
print("\nExtractie wordt uitgevoerd...")

# Voer extractie uit
try:
    result = lx.extract(
        text_or_documents=test_tekst,
        prompt_description=prompt,
        examples=examples,
        model_id="gemini-2.5-flash",
    )
    
    print(f"\n✓ Extractie succesvol! Gevonden: {len(result.extractions)} items")
    print("\nResultaten:")
    print("-" * 50)
    
    for i, extraction in enumerate(result.extractions, 1):
        print(f"\n{i}. {extraction.extraction_class.upper()}")
        print(f"   Tekst: '{extraction.extraction_text}'")
        print(f"   Attributen: {extraction.attributes}")
    
    # Sla resultaten op
    output_file = "test_resultaten.jsonl"
    lx.io.save_annotated_documents([result], output_name=output_file, output_dir=".")
    print(f"\n✓ Resultaten opgeslagen in: {output_file}")
    
    # Maak visualisatie
    html_file = "test_visualisatie.html"
    html_content = lx.visualize(output_file)
    with open(html_file, "w", encoding='utf-8') as f:
        if hasattr(html_content, 'data'):
            f.write(html_content.data)
        else:
            f.write(html_content)
    
    print(f"✓ Visualisatie opgeslagen in: {html_file}")
    print(f"\nOpen {html_file} in je browser om de resultaten te zien!")
    
except Exception as e:
    print(f"\n✗ Fout opgetreden: {str(e)}")
    print("\nMogelijke oplossingen:")
    print("1. Controleer of je API key correct is")
    print("2. Controleer je internetverbinding")
    print("3. Probeer het later opnieuw (rate limiting)")