
import os
from pathlib import Path
import google.generativeai as genai

# ==============================
# Konfigurācija
# ==============================
# Paņem API atslēgu no vides mainīgā
genai.configure(api_key=os.getenv("Your_API_Key_Name_Here"))

# Input un output mapes
INPUT_DIR = Path("sample_inputs")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

# CV faili
CV_FILES = ["cv1.txt", "cv2.txt", "cv3.txt"]
JD_FILE = "jd.txt"

# Modeļa izvēle
MODEL_NAME = "gemini-2.5-flash"  # vai "gemini-pro-latest"

# ==============================
# Funkcijas
# ==============================
def read_text(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def create_prompt(jd_text, cv_text):
    """
    Sagatavo Gemini promptu ar instrukciju atbildēt JSON formātā.
    """
    prompt = f"""
Izveido HR analīzi starp šo darba aprakstu un CV. 
Atbild **tikai JSON formātā** šādā struktūrā:

{{
"match_score": 0-100,
"summary": "Īss apraksts par atbilstību",
"strengths": ["..."],
"missing_requirements": ["..."],
"verdict": "strong match | possible match | not a match"
}}

Darba apraksts (JD):
{jd_text}

Kandidāta CV:
{cv_text}
"""
    return prompt

def analyze_with_gemini(prompt):
    """
    Sūta promptu Gemini modelim un atgriež tekstu.
    """
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(prompt)
    return response.text

def save_results(cv_name, json_text):
    """
    Noņem backtick, dekodē JSON, saglabā JSON un Markdown pārskatu.
    """
    # Noņem backtick (ja Gemini atbild ar ```json ... ``` )
    if json_text.startswith("```json"):
        json_text = json_text[len("```json"):].strip()
    if json_text.endswith("```"):
        json_text = json_text[:-3].strip()

    import json
    try:
        data = json.loads(json_text)
    except json.JSONDecodeError:
        print(f"❌ JSON dekodēšana neizdevās: {cv_name}")
        print(json_text)
        return

    # Saglabā JSON failu
    with open(OUTPUT_DIR / f"{cv_name}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    # Saglabā Markdown pārskatu
    report_lines = [
        f"# {cv_name} analīzes pārskats",
        f"**Match score:** {data.get('match_score', 'N/A')}",
        f"**Verdict:** {data.get('verdict', 'N/A')}",
        f"**Summary:** {data.get('summary', 'N/A')}",
        "## Strengths",
        *[f"- {s}" for s in data.get('strengths', [])],
        "## Missing Requirements",
        *[f"- {m}" for m in data.get('missing_requirements', [])],
    ]
    with open(OUTPUT_DIR / f"{cv_name}_report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

# ==============================
# Galvenā funkcija
# ==============================
def main():
    # Nolasīt darba aprakstu
    jd_text = read_text(INPUT_DIR / JD_FILE)

    for i, cv_file in enumerate(CV_FILES, start=1):
        print(f"Analizē {cv_file}...")
        cv_text = read_text(INPUT_DIR / cv_file)
        prompt = create_prompt(jd_text, cv_text)
        json_text = analyze_with_gemini(prompt)
        save_results(f"cv{i}", json_text)

    print("✅ Analīze pabeigta! Rezultāti saglabāti mapē 'outputs/'.")

# ==============================
# Palaist skriptu
# ==============================
if __name__ == "__main__":
    main()
