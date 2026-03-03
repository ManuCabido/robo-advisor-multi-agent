from crewai import Task

from agents import build_agents


def build_tasks(
    horizon: str,
    risk_level: str,
    output_markdown_path: str = "investment_memo.md",
):
    """
    Builds the full workflow tasks based on the user's horizon and risk level.

    Workflow:
    1) Macro Agent proposes 3 markets/regions.
    2) Human input task: user selects 1 market.
    3) Sector Agent deep-dives into the chosen market.
    4) Selector Agent generates the full Investment Memo in Markdown.
    5) Document Designer converts the memo into a professional HTML document.
    """

    macro_agent, sector_agent, selector_agent, document_designer_agent = build_agents()

    # 1) Macro Task: propose 3 markets/regions
    macro_task = Task(
        description=(
            "Analyze the current and future global macro environment "
            f"for an investor with a '{horizon}' time horizon and '{risk_level}' risk level. "
            "Identify exactly 3 markets or regions with asymmetric investment potential "
            "(large upside, limited downside). "
            "For each market describe: macro narrative, key drivers, and why it may offer "
            "a compelling risk/return asymmetry. "
            "All output must be written strictly in English."
        ),
        expected_output=(
            "A Markdown list with exactly 3 markets or regions, for example:\n\n"
            "1. Market/Region A — brief macro rationale and key drivers\n"
            "2. Market/Region B — brief macro rationale and key drivers\n"
            "3. Market/Region C — brief macro rationale and key drivers\n\n"
            "Written entirely in English."
        ),
        agent=macro_agent,
    )

    # 2) Human input task: user selects preferred market
    market_choice_task = Task(
        description=(
            "Review the list of 3 markets/regions identified in the previous task. "
            "Present a clear summary of each option and explicitly ask the user "
            "which of the 3 they prefer to analyse in depth. "
            "Use the human input functionality to pause execution until the user responds. "
            "Once you receive the answer, confirm the chosen market. "
            "All output must be written strictly in English."
        ),
        expected_output=(
            "A short sentence in the format: 'Chosen market: <market/region name>'. "
            "Include only one final market/region. Written in English."
        ),
        agent=macro_agent,
        human_input=True,
    )

    # 3) Sector Task: deep-dive into the chosen market
    sector_task = Task(
        description=(
            "Based on the 'Chosen market' from the previous task, conduct a full "
            "sectoral and thematic deep-dive. Identify:\n"
            "- Key sub-sectors (e.g. healthcare, nuclear energy, AI, emerging markets, etc.).\n"
            "- Structural and cyclical growth drivers.\n"
            "- Main catalysts (regulatory, technological, capital flow).\n"
            "- Types of companies that benefit most and their risk profile.\n\n"
            "Always adapt the analysis to the user's time horizon and risk level, "
            "highlighting where the asymmetry lies (upside vs downside). "
            "All output must be written strictly in English."
        ),
        expected_output=(
            "A structured report (not the final memo) covering:\n"
            "- Description of the chosen market.\n"
            "- Sub-sector and thematic map.\n"
            "- Key catalysts and main risks.\n"
            "- Relevant company types and investment vehicles.\n\n"
            "Written entirely in English."
        ),
        agent=sector_agent,
    )

    # 4) Investment Memo in Markdown
    memo_task = Task(
        description=(
            "Using all available information from the previous tasks (macro and sectoral) "
            f"and the user's profile (time horizon='{horizon}', risk level='{risk_level}'), "
            "write a COMPLETE Investment Memo in Markdown format. "
            "The memo MUST contain, in this exact order, the following sections "
            "with clear second-level headers (##):\n\n"
            "1) Asymmetry Thesis (why this is an opportunity with large upside and limited downside).\n"
            "2) Top 3 Stocks with detailed rationale (catalysts, metrics, why now).\n"
            "3) Top 3 ETFs/Funds with exposure to the theme.\n"
            "4) Risks and invalidation conditions.\n"
            "5) What to Monitor (metrics, events, leading indicators).\n\n"
            "Write for a sophisticated investor without unnecessary jargon. "
            "Be concrete, prioritize ideas with the best risk/return asymmetry, "
            "and justify why now. "
            "All output must be written strictly in English."
        ),
        expected_output=(
            "A Markdown document containing exactly the following sections "
            "with second-level headers (##):\n\n"
            "## Asymmetry Thesis\n"
            "...\n\n"
            "## Top 3 Stocks\n"
            "...\n\n"
            "## Top 3 ETFs/Funds\n"
            "...\n\n"
            "## Risks and Invalidation Conditions\n"
            "...\n\n"
            "## What to Monitor\n"
            "...\n\n"
            f"Save the memo to the file '{output_markdown_path}'. "
            "Written entirely in English."
        ),
        agent=selector_agent,
        output_file=output_markdown_path,
    )

    # 5) Final task: professional HTML hedge fund document
    html_task = Task(
        description=(
            "Read the file 'investment_memo.md' already generated and use the tool "
            "'render_memo_to_html' to produce a professional hedge fund-style HTML document "
            "called 'investment_memo.html'. "
            "The HTML must include: cover page with logo (or CCP SVG placeholder), "
            "title 'INVESTMENT MEMORANDUM', subtitle with the market/theme extracted "
            "from the memo, generation date, disclaimer for qualified investors, "
            "table of contents with internal links, and memo sections with defined styles "
            "(background #1a1a2e, text #eee, gold headers #d4af37, styled tables "
            "and badges for key figures). "
            "Footer must read: 'Cabido Capital Partners (CCP) — Proprietary & Confidential'. "
            "All output must be written strictly in English."
        ),
        expected_output=(
            "The path to the generated HTML file, exactly: 'investment_memo.html'."
        ),
        agent=document_designer_agent,
    )

    agents = [macro_agent, sector_agent, selector_agent, document_designer_agent]
    tasks = [macro_task, market_choice_task, sector_task, memo_task, html_task]

    return agents, tasks



