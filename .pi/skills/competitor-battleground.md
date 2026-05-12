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

## Workflow

### 1. Add/Update Competitor Profiles
Add markdown files for each competitor to the `competitors/` directory. Use `competitors/template.md` as a guide.

### 2. Run Analysis
Run the analysis script. By default, it looks in the `competitors/` directory and saves results to `results/`.

```bash
./bin/analyze ./competitors
```

### 3. Review Results
- **Visual Chart:** `results/competitive_landscape.png`
- **Strategic Report:** `results/analysis_report.md`

## Axes of Evaluation

- **Strategic Autonomy (X-axis):** From raw data provision (0) to fully synthesized strategy (10).
- **Contextual Density (Y-axis):** From surface-level keyword scraping (0) to deep relational synthesis of unstructured signals (10).

## Tips
- Use `OUR_COMPANY_FILENAME` in `.env` to define which competitor file represents *your* company.
- The analysis works best when competitor profiles are detailed.
- You can ask me to add a new competitor by providing their details, and I will create the `.md` file for you.
