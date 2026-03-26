# Bash Command Console Agent (Python)

Konzolova aplikace, ktera prevadi prirozeny jazyk na bash commandy pomoci OpenAI Agents API, zamaskuje citlive informace pred zobrazenim, a commandy nasledne bezpecne spusti.

## Funkce

- Interaktivni konzole (`help`, `exit`, `quit`)
- Agentni navrh shell commandu (model `gpt-5.4`)
- Strukturovany vystup agenta:
  - `bash_command` (string nebo pole)
  - `explanation`
  - `risk_level` (`low|medium|high`)
  - `requires_confirmation`
- Redakce citlivych dat v commandu pred zobrazenim
- Risk klasifikace a potvrzeni pro high-risk commandy
- Spousteni commandu pres `subprocess` s timeoutem
- Logovani promptu, navrhu, masked commandu a vysledku

## Struktura projektu

```text
app.py
requirements.txt
.env.example
README.md
src/
  config.py
  agent.py
  models.py
  command_executor.py
  masking.py
  risk.py
  console_ui.py
  logger_setup.py
```

## Pozadavky

- Python 3.13+
- API klic pro OpenAI

## Instalace

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Doplnte `OPENAI_API_KEY` do `.env`.

## Spusteni

```bash
python app.py
```

Priklady promptu:

- `vypis soubory v aktualnim adresari`
- `najdi vsechny pdf soubory`
- `zobraz vyuziti disku`

## Bezpecnostni poznamky

- Pred zobrazenim commandu probiha redakce citlivych udaju (hesla, tokeny, API keys, Bearer, connection string hesla).
- High-risk commandy nejsou spusteny bez explicitniho potvrzeni uzivatelem.
- Timeout commandu je rizeny promennou `COMMAND_TIMEOUT_SECONDS`.

## Logy

Aplikace zapisuje logy do `logs/app.log`.
