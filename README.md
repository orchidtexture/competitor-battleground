# Competitor Battleground: AI-Powered Competitive Analysis

This project uses a multi-agent system to automate deep competitive analysis. It leverages a chain of specialized Large Language Model (LLM) agents to filter, score, and synthesize competitor data, culminating in a comprehensive strategic report with actionable insights.

## ✨ Features

- **Dynamic Configuration:** Uses a `.env` file to manage API keys and company-specific settings.
- **Three-Step Agentic Workflow:**
  - **Gatekeeper Agent:** Intelligently filters companies to identify true direct competitors.
  - **Analyst Agent:** Scores your company and direct competitors on a 2D matrix: `Strategic Autonomy` vs. `Contextual Density`.
  - **Strategist Agent:** Synthesizes all findings to provide an executive-level summary, identifying key opportunities, threats, and recommendations.
- **Markdown-Based Profiles:** Easily add or update competitor information using simple `.md` files.
- **Structured Output:** Leverages `instructor` and `pydantic` for reliable, structured data from the LLM.
- **Visual & Written Reports:** Automatically generates a visual quadrant chart and a detailed markdown report in the `results/` directory.

---

## ⚙️ How It Works

The script executes a powerful multi-agent workflow:

1.  **Load Context:** The script first loads your company's profile (defined in `.env`, e.g., `misukai.md`) to establish a baseline for comparison.
2.  **Analyze Baseline:** The **Analyst Agent** evaluates your own company profile to plot it on the competitive map.
3.  **Filter Competitors:** For each competitor `.md` file, the **Gatekeeper Agent** decides if it's a direct threat, answering: *"Do we compete for the same budget?"*
4.  **Score Competitors:** If a company is deemed a direct competitor, the **Analyst Agent** scores it on two critical axes:
    - **X-Axis: Strategic Autonomy:** The ability to deliver a ready-to-execute strategy vs. just raw data.
    - **Y-Axis: Contextual Density:** The depth and quality of the signals it uses, from surface-level keywords to deep relational synthesis.
5.  **Synthesize Strategy:** The **Strategist Agent** receives all the data—your company's position, the scored competitors, and the rejected companies. It produces a final high-level analysis.
6.  **Generate Outputs:** The script saves two key files to the `results/` directory:
    - `competitive_landscape.png`: A quadrant chart visualizing the positions of all analyzed companies.
    - `analysis_report.md`: A comprehensive report containing the strategic overview, the embedded chart, detailed competitor breakdowns, and a list of excluded companies.

---

## 🚀 Getting Started

### Prerequisites

- Python >= 3.13
- Poetry for dependency management.
- An OpenAI API key.

### 1. Installation

Clone the repository and install the required dependencies.

```bash
git clone https://github.com/orchidtexture/competitor-battleground.git
cd competitor-battleground
poetry install
```

### 2. Configuration

The script is configured using a `.env` file. Create one by copying the example:

```bash
cp .env.example .env
```

Now, edit the `.env` file with your details:

```dotenv
# .env
OPENAI_API_KEY="your_openai_api_key_here"
OUR_COMPANY_FILENAME="misukai.md"
```

- `OPENAI_API_KEY`: Your secret key for the OpenAI API.
- `OUR_COMPANY_FILENAME`: The filename of *your* company's profile within the `competitors/` directory. This file is used as the reference point for all comparisons.

### 3. Add Competitor Profiles

Place the markdown files for each competitor you want to analyze inside the `competitors/` directory. The script will process all `.md` files in this folder, excluding the one specified as `OUR_COMPANY_FILENAME`.

Each file should contain a detailed profile of the competitor, covering their value proposition, features, market presence, etc.

---

## 🏃‍♀️ Usage

To run the analysis, execute the main script from the root of the project. You'll need to pass the path to your competitor profiles directory.

```bash
poetry run python competitor_battleground ./competitors
```
