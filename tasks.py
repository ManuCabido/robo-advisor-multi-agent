from crewai import Task
from datetime import date
from agents import build_agents

def build_tasks(
    horizon: str,
    risk_level: str,
    output_markdown_path: str = "investment_memo.md",
):
    today = date.today().strftime("%B %d, %Y")
    current_year = date.today().year
    last_year = current_year - 1

    macro_agent, sector_agent, selector_agent, document_designer_agent = build_agents()

    # 1) Macro Task
    macro_task = Task(
        description=(
            f"Today is {today}. You must use ONLY data from {last_year}-{current_year}. "
            "Start by searching and verifying for any market you analyse: "
            "(1) current central bank policy rate, "
            "(2) current FX rate vs USD, "
            "(3) current 10-year government bond yield, "
            "(4) latest central bank meeting decision and date. "
            "Use these as anchors for all subsequent analysis. "
            "Analyze the current and future global macro environment "
            f"for an investor with a '{horizon}' time horizon and '{risk_level}' risk level. "
            "Search for the latest macroeconomic data, FDI flows, GDP forecasts, "
            "central bank decisions, and capital allocation trends published in the "
            f"last 3 months (since January {current_year}). "
            "Identify exactly 3 markets or regions with asymmetric investment potential "
            "(large upside, limited downside). "
            "For each market describe: macro narrative, key drivers, and why it may offer "
            "a compelling risk/return asymmetry. "
            "IMPORTANT: cite the source and date for every key data point you use. "
            "Discard any data older than 6 months. "
            "All output must be written strictly in English."
        ),
        expected_output=(
            "A Markdown list with exactly 3 markets or regions, for example:\n\n"
            "1. Market/Region A — brief macro rationale and key drivers (with data sources and dates)\n"
            "2. Market/Region B — brief macro rationale and key drivers (with data sources and dates)\n"
            "3. Market/Region C — brief macro rationale and key drivers (with data sources and dates)\n\n"
            "Written entirely in English."
        ),
        agent=macro_agent,
    )

    # 2) Human input task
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

    # 3) Sector Task
    sector_task = Task(
        description=(
            f"Today is {today}. You must use ONLY data from {last_year}-{current_year}. "
            "BEFORE writing any section, search and verify for the chosen market: "
            "(1) current central bank policy rate from official source, "
            "(2) current FX rate vs USD, "
            "(3) current foreign exchange reserves, "
            "(4) current 10-year government bond yield. "
            "NEVER use a number from memory. If not found via search, write [DATA NOT FOUND]. "
            "Based on the 'Chosen market' from the previous task, conduct a full "
            "sectoral and thematic deep-dive using the LATEST available data. "
            f"Search for recent earnings reports, analyst upgrades, regulatory changes, "
            f"and capital flow data published after January 1, {current_year}. "
            "Identify:\n"
            "- Key sub-sectors with recent momentum.\n"
            "- Structural and cyclical growth drivers backed by current data.\n"
            "- Main near-term catalysts (next 3-6 months).\n"
            "- Types of companies that benefit most and their risk profile.\n\n"
            "IMPORTANT: every statistic must include its source and publication date. "
            "Reject any data point older than 6 months. "
            "All output must be written strictly in English."
        ),
        expected_output=(
            "A structured report covering:\n"
            "- Description of the chosen market with current data.\n"
            "- Sub-sector and thematic map with recent performance metrics.\n"
            "- Key near-term catalysts and main risks.\n"
            "- Relevant company types and investment vehicles.\n\n"
            "All data points must include source name and date. Written entirely in English."
        ),
        agent=sector_agent,
    )

    # 4) Investment Memo
    memo_task = Task(
        description=(
            "BEFORE writing any section, you MUST use the search tool to verify "
            "the following for the chosen market: "
            "(1) current central bank interest rate from official source, "
            "(2) current main index P/E ratio from official exchange or Bloomberg, "
            "(3) latest FX rate vs USD, "
            "(4) any major policy or trade announcements in the last 60 days. "
            "NEVER write a specific number, date, or statistic from memory. "
            "If you cannot find a data point via search, write [DATA NOT FOUND] instead of guessing. "
            "Verify that ALL data points refer EXCLUSIVELY to the chosen market. "
            "NEVER include statistics, rates, or figures from other countries in the analysis. "
            "IMPORTANT: distinguish between the date a source was published and the date "
            "the event actually occurred. Always report the event date, not the publication date. "
            f"Today is {today}. All data used must be from {last_year}-{current_year}. "
            f"Any catalyst or event dated before January 1, {last_year} must be removed. "
            "Do NOT include past events as future catalysts. "
            "Only include forward-looking catalysts from today onwards. "
            "Using all available information from the previous tasks (macro and sectoral) "
            f"and the user's profile (time horizon='{horizon}', risk level='{risk_level}'), "
            "write a COMPLETE Investment Memo in Markdown format. "
            "Before writing, search for the LATEST available data on: "
            "current valuations (P/E, EV/EBITDA), recent earnings, analyst price targets, "
            "and any news from the last 60 days. "
            "The memo MUST contain, in this exact order:\n\n"
            "1) Asymmetry Thesis — with current valuation metrics and recent catalysts.\n"
            "2) Top 3 Stocks — with latest price, P/E, recent earnings, and 12M price target.\n"
            "3) Top 3 ETFs/Funds — with AUM, YTD performance, and expense ratio.\n"
            "4) Risks and invalidation conditions — with current probability assessment.\n"
            "5) What to Monitor — specific metrics, dates of upcoming events (earnings, "
            "central bank meetings, macro data releases).\n\n"
            "IMPORTANT: every key figure must include its source and date. "
            "Flag any data point older than 3 months as [STALE]. "
            "All output must be written strictly in English."
        ),
        expected_output=(
            "A Markdown document with second-level headers (##):\n\n"
            "## Asymmetry Thesis\n"
            "## Top 3 Stocks\n"
            "## Top 3 ETFs/Funds\n"
            "## Risks and Invalidation Conditions\n"
            "## What to Monitor\n\n"
            f"All data points dated and sourced. Save to '{output_markdown_path}'. "
            "Written entirely in English."
        ),
        agent=selector_agent,
        output_file=output_markdown_path,
    )


    # 5) HTML Document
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



