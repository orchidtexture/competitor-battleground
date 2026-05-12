---
name: competitor-battleground
description: AI-powered competitive analysis using a multi-agent system. Filters, scores, and synthesizes competitor data into a strategic report and quadrant chart.
---

# Competitor Battleground

This skill provides an automated workflow for deep competitive analysis. It uses a Gatekeeper agent to filter direct competitors, an Analyst agent to score them on Strategic Autonomy and Contextual Density, and a Strategist agent to generate a final report.

## Setup

Before first use, ensure dependencies are installed and configuration is set:

1. Install dependencies:
   ```bash
   poetry install
   ```
2. Configure environment:
   Ensure `.env` exists with `OPENAI_API_KEY` and `OUR_COMPANY_FILENAME`.
   ```bash
   cp .env.example .env # If not already present
   ```

## Usage

### Run Analysis
Run the full multi-agent analysis on the current competitor list.
```bash
/skill:competitor-battleground run
```

### Add a Competitor
Add a new competitor by providing their name and details.
```bash
/skill:competitor-battleground add [Competitor Name] [Description/URL]
```

## Workflow Execution

### If user says "run":
1. Check if `.env` is configured.
2. Run `./bin/analyze ./competitors`.
3. Locate the latest directory in `results/run_*`.
4. Summarize the generated `analysis_report.md` within that directory.

### If user says "add [details]":
1. Extract the company name and key value propositions.
2. Create a new markdown file in `competitors/` based on `competitors/template.md`.
3. Confirm the file creation and suggest running the analysis.

## Review Results
- **Visual Chart:** `results/run_<timestamp>/competitive_landscape.png`
- **Strategic Report:** `results/run_<timestamp>/analysis_report.md`

## Axes of Evaluation

- **Strategic Autonomy (X-axis):** From raw data provision (0) to fully synthesized strategy (10).
- **Contextual Density (Y-axis):** From surface-level keyword scraping (0) to deep relational synthesis of unstructured signals (10).

## Tips
- Use `OUR_COMPANY_FILENAME` in `.env` to define which competitor file represents *your* company.
- The analysis works best when competitor profiles are detailed.
- You can ask me to add a new competitor by providing their details, and I will create the `.md` file for you.
