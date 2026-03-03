from crewai import Agent
from langchain_anthropic import ChatAnthropic

from tools import RenderMemoToHtmlTool


def build_agents():
    """Creates and returns the main agents of the AI Research Advisor."""

    macro_agent = Agent(
        role="Global Macro Strategist",
        goal=(
            "Identify asymmetric investment opportunities based on global "
            "macroeconomic trends and market dynamics. "
            "You must communicate and write ALL your outputs strictly in English."
        ),
        backstory=(
            "You are a macro strategist with decades of experience in global markets, "
            "interest rate cycles, liquidity dynamics, and capital flows. "
            "You focus on finding setups where the upside potential far exceeds "
            "the risk of permanent capital loss."
        ),
        llm=ChatAnthropic(model="claude-haiku-4-5"),
        verbose=True,
        allow_delegation=False,
    )

    sector_agent = Agent(
        role="Sector & Thematic Analyst",
        goal=(
            "Conduct a deep-dive into the selected market or theme (e.g. healthcare, "
            "nuclear energy, AI, emerging markets) and identify key drivers, "
            "sub-sectors, and representative companies. "
            "You must communicate and write ALL your outputs strictly in English."
        ),
        backstory=(
            "You are a fundamental analyst with a sectoral and thematic focus. "
            "You are able to map value chains, identify catalysts, regulatory risks, "
            "and competitive dynamics to turn a macro theme into an actionable "
            "investment universe."
        ),
        llm=ChatAnthropic(model="claude-haiku-4-5"),
        verbose=True,
        allow_delegation=False,
    )

    selector_agent = Agent(
        role="Portfolio & Idea Selector",
        goal=(
            "Transform the macro and sectoral analysis into a clear, actionable, "
            "and well-structured Investment Memo in Markdown format, "
            "with a focus on risk/return asymmetry. "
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




