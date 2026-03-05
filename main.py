import os
import sys
import webbrowser
from typing import Tuple

from dotenv import load_dotenv
from crewai import Crew, Process

from tasks import build_tasks


def ask_investor_profile() -> Tuple[str, str]:
    """Asks the user for their investment horizon and risk level."""

    print("=== CCP AI Research Advisor ===")
    print("Cabido Capital Partners — Investment Profile Setup\n")

    horizon_options = {
        "1": "daily trading",
        "2": "less than 1 year",
        "3": "more than 3 years",
    }
    risk_options = {
        "1": "low",
        "2": "medium",
        "3": "high",
    }

    print("Investment horizon:")
    for key, label in horizon_options.items():
        print(f"  {key}) {label}")

    horizon_choice = None
    while horizon_choice not in horizon_options:
        horizon_choice = input("Select an option (1-3): ").strip()

    print("\nRisk level:")
    for key, label in risk_options.items():
        print(f"  {key}) {label}")

    risk_choice = None
    while risk_choice not in risk_options:
        risk_choice = input("Select an option (1-3): ").strip()

    horizon = horizon_options[horizon_choice]
    risk_level = risk_options[risk_choice]

    print(f"\nProfile selected: horizon='{horizon}', risk level='{risk_level}'.\n")
    return horizon, risk_level


def main() -> int:
    """Main entry point of the CCP AI Research Advisor."""

    load_dotenv()

    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    if not anthropic_key:
        print(
            "ERROR: 'ANTHROPIC_API_KEY' environment variable not found.\n"
            "Create a .env file and set ANTHROPIC_API_KEY with your Anthropic key."
        )
        return 1

    horizon, risk_level = ask_investor_profile()

    output_file = "investment_memo.md"
    agents, tasks = build_tasks(
        horizon=horizon,
        risk_level=risk_level,
        output_markdown_path=output_file,
    )

    crew = Crew(
        agents=agents,
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )

    print("Starting collaborative agent analysis...\n")
    final_result = crew.kickoff()

    print("\n=== Execution completed ===")
    print(f"Investment Memo saved to: {output_file}")
    print("\nFinal run summary:\n")
    print(final_result)

    print("\n✅ HTML generated: investment_memo.html — Open in browser and use Ctrl+P to export as PDF")

    # Abrir automáticamente en el navegador
    html_path = os.path.abspath("investment_memo.html")
    if os.path.exists(html_path):
        webbrowser.open(f"file:///{html_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

