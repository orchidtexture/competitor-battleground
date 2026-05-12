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
Run the full multi-agent analysis. You can specify a configuration file from the `config/` directory.
```bash
/skill:competitor-battleground run [optional_config_name]
```

### Add a Competitor
Add a new competitor by providing their name and details.
```bash
/skill:competitor-battleground add [Competitor Name] [Description/URL]
```

### Configure Evaluation Axes
Customize the X and Y axes used for scoring and plotting.
```bash
/skill:competitor-battleground configure
```

## Workflow Execution

### If user says "configure":
1.  **Landscape Analysis (Assisted Mode):**
    - Read the current competitor files in `competitors/`.
    - Analyze the market to identify key differentiating factors.
    - Present **3 distinct evaluation frameworks** (options for X/Y axes).
    - For each option, provide:
        - Axis Names & Scoring Scale.
        - Strategic Rationale (Why this framework is useful).
        - Quadrant Labels.
2.  **User Selection:** Ask the user to choose an option or provide their own manual input.
3.  **Generate YAML:** Based on the selection, create a new configuration file in `config/` (e.g., `config/market_fit_axes.yaml`).
4.  **Confirmation:** Show the user the generated config and explain how to use it with the `--axes-config` flag.

### If user says "run [optional_config_name]":
1.  **Check Configuration:**
    - If `optional_config_name` is provided, look for it in `config/`.
    - If not provided, list all `.yaml` files in `config/`.
    - If there is more than one, ask the user to select which framework to use.
    - If only one exists (or user selects), use that. Default to `config/axes.yaml` if unsure.
2.  **Environment Check:** Ensure `.env` is configured.
3.  **Execute:** Run `./bin/analyze ./competitors --axes-config config/[selected_config].yaml`.
4.  **Results:** Locate the latest directory in `results/run_*` and summarize the generated `analysis_report.md`.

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
