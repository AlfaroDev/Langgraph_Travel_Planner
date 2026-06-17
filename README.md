# LangGraph Travel Planner (MVP)

A small AI agent that plans a day-by-day travel itinerary using a local LLM
(via [Ollama](https://ollama.com)), enriched with free, keyless public data
(Wikipedia summaries + Open-Meteo weather forecasts), and orchestrated with
[LangGraph](https://www.langchain.com/langgraph).

The standout feature is **replanning**: if the generated itinerary doesn't
meet the requested constraints (e.g. wrong number of days), the agent
automatically revises it — up to a configurable retry limit — instead of
just accepting a broken output.

---

## How it works

```
START -> collect_input -> enrich_plan -> plan_trip -> validate_plan
                                                            |
                                    (conditional: should_replan)
                                        /                       \
                                  "replan"                    "end"
                                      |                          |
                                    replan                      END
                                      |
                               (back to validate_plan)
```

- **collect_input** — validates the user's raw input and fills in sensible defaults
- **enrich_plan** — fetches a Wikipedia summary and an Open-Meteo weather forecast for the destination
- **plan_trip** — asks the local LLM to generate the initial itinerary
- **validate_plan** — checks the itinerary's structure and decides whether to end or replan
- **replan** — revises the itinerary using the previous plan + the specific failure reason

---

## Requirements

- Python **3.11 or 3.12** (newer versions like 3.14 may fail to install
  `numpy` from a prebuilt wheel — see Troubleshooting below)
- [Ollama](https://ollama.com) installed and running locally
- No API keys required — everything runs locally or against free, public APIs

---

## Setup

**1. Install Ollama and pull a model**

```
ollama pull llama3
```

Ollama runs as a background service after installation and listens on
`localhost:11434`. If a model feels too slow on your machine, swap `llama3`
for a smaller model like `phi3` or `mistral` (you'll need to update the
`OLLAMA_MODEL` constant in both `nodes/plan_trip.py` and `nodes/replan.py`).

**2. Create and activate a virtual environment**

Windows (PowerShell):
```
py -3.12 -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```
pip install -r requirements.txt
```

---

## Running it

```
python main.py
```

You'll be prompted for:

```
Destination: Tokyo
Number of days: 3
Preferences (comma-separated, optional): food, temples
Budget — low / medium / high (optional): medium
```

The agent will fetch destination context, generate the itinerary, validate
it, and print the final plan — automatically replanning if validation fails.

---

## Project structure

```
langgraph-travel-planner/
├── main.py                  # CLI entry point
├── graph.py                 # LangGraph definition: nodes, edges, replan loop
├── state.py                 # TravelState schema shared across all nodes
│
├── nodes/
│   ├── collect_input.py     # Validates and normalizes user input
│   ├── enrich_plan.py       # Fetches Wikipedia + weather context
│   ├── plan_trip.py         # LLM call: generates the initial itinerary
│   ├── validate_plan.py     # Structural check, decides replan vs. end
│   └── replan.py            # LLM call: revises a failed itinerary
│
├── tools/
│   ├── wikipedia_tool.py    # Free Wikipedia REST API (no key)
│   └── weather_tool.py      # Free Open-Meteo API (no key)
│
├── prompts/
│   ├── plan_prompt.txt      # Prompt template for initial planning
│   └── replan_prompt.txt    # Prompt template for revising a failed plan
│
└── requirements.txt
```

---

## Troubleshooting

**`numpy` fails to build / `metadata-generation-failed`**
Usually means you're on a Python version too new for prebuilt wheels (e.g.
3.14). Reinstall using Python 3.11 or 3.12 instead — see Setup above.

**PowerShell: "execution of scripts is disabled on this system"**
Run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`
once, or activate the venv from Command Prompt instead of PowerShell.

**`Connection refused` when running `main.py`**
Ollama isn't running. Start it with `ollama serve` in a separate terminal,
or just reopen the Ollama desktop app.

**Itinerary keeps replanning and still fails**
The local model may be too small to reliably follow the day-count
instruction. Try a larger model (e.g. `llama3` instead of `phi3`), or relax
the check in `nodes/validate_plan.py`.

---

## Possible extensions

- Stricter validation: check budget keywords, preference coverage, or weather-awareness in the generated plan
- A Streamlit or Gradio UI instead of the CLI
- Persist past itineraries to compare runs
- Swap Wikipedia for a more detailed travel-specific free source (e.g. OpenTripMap)