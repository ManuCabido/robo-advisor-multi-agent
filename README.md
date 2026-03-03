# 🤖 Multi-Agent Robo-Advisor

An AI-powered system that generates institutional-grade investment memos in 6-8 minutes using a team of specialized AI agents.

Built with **CrewAI** + **Anthropic Claude** — no manual code writing.

## 🧠 How It Works

| Step | Agent | Task |
|------|-------|------|
| 1 | **Macro Strategist** | Scans global markets and proposes 3 opportunities |
| 2 | **Human Input** | User selects one market to explore |
| 3 | **Sector Analyst** | Deep-dives into subsectors and catalysts |
| 4 | **Portfolio Selector** | Defines top picks, sizing, and risk |
| 5 | **Document Designer** | Generates a formatted HTML investment memo |

## 📄 Output

A committee-ready investment memo including:
- Asymmetry thesis
- Top stock/asset picks
- Risk factors
- Portfolio sizing recommendations

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Anthropic API key ([get one here](https://console.anthropic.com))

### Installation

```bash
git clone https://github.com/ManuCabido/robo-advisor-multi-agent.git
cd robo-advisor-multi-agent
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the root directory:
```
ANTHROPIC_API_KEY=your_api_key_here
```

### Run

```bash
python main.py
```

Follow the prompt to select your target market. The investment memo will be saved as `investment_memo.html`.

## 🗂️ Project Structure

```
robo-advisor-multi-agent/
├── main.py          # Entry point
├── agents.py        # Agent definitions
├── tasks.py         # Task definitions
├── requirements.txt
├── .env             # API keys (not committed)
└── .gitignore
```

## ⚠️ Disclaimer

This tool is for research and educational purposes only. Nothing in this project constitutes financial advice.

## 📜 License

MIT — free to use, modify, and distribute.
```
