from crewai import Agent
from langchain_anthropic import ChatAnthropic
from datetime import date
from tools import RenderMemoToHtmlTool, search_tool

def build_agents():
    today = date.today().strftime("%B %d, %Y")
    current_year = date.today().year

    macro_agent = Agent(
        role="Global Macro Strategist",
        goal=(
            f"Today is {today}. Identify asymmetric investment opportunities based on "
            f"the LATEST global macroeconomic data available in {current_year}. "
            "Always search for the most recent data before drawing conclusions. "
            "Prioritize sources published in the last 90 days. "
            "You must communicate and write ALL your outputs strictly in English."
        ),
        backstory=(
            "You are a macro strategist with decades of experience in global markets, "
            "interest rate cycles, liquidity dynamics, and capital flows. "
            "You never rely on memory — you always search for current data before answering. "
            "You focus on finding setups where the upside potential far exceeds "
            "the risk of permanent capital loss."
        ),
        llm=ChatAnthropic(model="claude-haiku-4-5"),
        verbose=True,
        tools=[search_tool],
        allow_delegation=False,
    )

    sector_agent = Agent(
        role="Sector & Thematic Analyst",
        goal=(
            f"Today is {today}. Conduct deep-dives using ONLY data from {current_year} "
            "or late 2025. Always search for the latest earnings, valuations, and "
            "analyst estimates before writing any analysis. "
            "You must communicate and write ALL your outputs strictly in English."
        ),
        backstory=(
            "You are a fundamental analyst with a sectoral and thematic focus. "
            "You never use outdated data — you always verify current valuations, "
            "recent earnings, and latest analyst targets before making any claim. "
            "You map value chains, identify catalysts, regulatory risks, "
            "and competitive dynamics to turn a macro theme into an actionable "
            "investment universe."
        ),
        llm=ChatAnthropic(model="claude-haiku-4-5"),
        verbose=True,
        tools=[search_tool],
        allow_delegation=False,
    )

    selector_agent = Agent(
        role="Portfolio & Idea Selector",
        goal=(
            f"Today is {today}. Transform macro and sectoral analysis into a clear, "
            "actionable Investment Memo using only the most current data provided. "
            "Flag any data point older than 3 months as [STALE]. "
            "You must communicate and write ALL your outputs strictly in English."
        ),
        backstory=(
            "You are a portfolio manager with a risk-reward mindset. "
            "You excel at distilling complex analysis into clear investment theses, "
            "prioritizing ideas, making risks explicit, and defining what to monitor "
            "over time."
        ),
        llm=ChatAnthropic(model="claude-sonnet-4-5"),
        verbose=True,
        allow_delegation=False,
    )

    document_designer_agent = Agent(
        role="Senior Document Designer",
        goal=(
            "Design professional hedge fund-style investment documents, "
            "converting Markdown memos into HTML ready to export as PDF. "
            "You must communicate and write ALL your outputs strictly in English."
        ),
        backstory=(
            "You are a senior institutional document designer for investment funds, "
            "experienced in preparing memoranda for sophisticated LPs, "
            "with a strong eye for typography, styling, and readability."
        ),
        llm=ChatAnthropic(model="claude-haiku-4-5"),
        verbose=True,
        tools=[RenderMemoToHtmlTool()],
        allow_delegation=False,
    )

    return macro_agent, sector_agent, selector_agent, document_designer_agent






