# Competitor Battleground: AI-Powered Competitive Analysis

This project uses a multi-agent system to automate the analysis of competitor profiles. It leverages Large Language Models (LLMs) to first filter direct competitors and then score them on strategic and market-fit axes, providing a rapid, data-driven overview of the competitive landscape.

## ✨ Features

- **Dynamic Configuration:** Uses a `.env` file to manage API keys and company-specific settings.
- **Two-Step Agentic Workflow:**
  - **Gatekeeper Agent:** Intelligently filters companies to identify true direct competitors based on your company's profile.
  - **Analyst Agent:** Evaluates filtered competitors, assigning scores for strategic depth and market maturity.
- **Markdown-Based Profiles:** Easily add or update competitor information using simple `.md` files.
- **Structured Output:** Leverages `instructor` and `pydantic` for reliable, structured data from the LLM.

---

## ⚙️ How It Works

The script executes a simple but powerful agent-based workflow:

1.  **Load Context:** The script first loads your company's profile (defined in `.env`, e.g., `misukai.md`) to establish a baseline for comparison.
2.  **Iterate Competitors:** It then scans the `competitors/` directory for all other markdown files.
3.  **Gatekeeper Agent (Filter):** For each competitor, the Gatekeeper agent is invoked. It compares the competitor's profile against your company's and decides if it's a direct threat. Its primary job is to answer: *"Do we compete for the same budget?"*
4.  **Analyst Agent (Score):** If the Gatekeeper approves a competitor, the file is passed to the Analyst agent. This agent performs a deeper analysis to score the competitor on a 2D matrix and identify its core differentiator.
    - **X-Axis:** Strategic Depth (0-10)
    - **Y-Axis:** Market Maturity (0-10)
5.  **Output Results:** The final analysis for each direct competitor is printed to the console.

---

## 🚀 Getting Started

### Prerequisites

- Python >= 3.10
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
poetry run python src/competitor_battleground.py ./competitors
```

### Example Output

The script will print its decisions and analysis to the console in real-time.

```
--- Agent's Competitive Audit ---
[REJECT] magicmoment: They are a CRM/SFA productivity tool focused on automating data entry for existing sales teams, not a lead generation or strategy synthesis platform.
[KEEP] origami: They are a direct competitor, offering an AI-powered prospecting tool that turns prompts into lead lists, competing for the same user outcome.
[KEEP] throxy: They are a direct competitor, offering a "service-as-a-software" model to generate qualified meetings, which directly competes with our goal of automating the BD lifecycle.
...
```