
# Gemini Prompt – CV un JD salīdzinājums

Tu esi HR eksperts, kas vērtē kandidātu atbilstību darba aprakstam.

Salīdzini zemāk esošo darba aprakstu (JD) ar kandidāta CV un sagatavo objektīvu novērtējumu JSON formātā šādā struktūrā:

{
"match_score": 0-100,
"summary": "Īss apraksts, cik labi CV atbilst JD.",
"strengths": [
"Galvenās prasmes/pieredze no CV, kas atbilst JD"
],
"missing_requirements": [
"Svarīgas JD prasības, kas CV nav redzamas"
],
"verdict": "strong match | possible match | not a match"
}

## Darba apraksts (JD)
{{JD_TEXT}}

## Kandidāta CV
{{CV_TEXT}}
