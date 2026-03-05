
from __future__ import annotations

import os
from datetime import date

from markdown import markdown
from crewai.tools import BaseTool
from crewai_tools import TavilySearchTool

class RenderMemoToHtmlTool(BaseTool):
    name: str = "render_memo_to_html"
    description: str = (
        "Reads 'investment_memo.md' and generates a professional hedge fund-style "
        "'investment_memo.html' file with Cabido Capital Partners branding. "
        "Returns the path to the generated HTML file."
    )

    def _run(self, **kwargs) -> str:
        memo_path = "investment_memo.md"
        output_path = "investment_memo.html"

        with open(memo_path, "r", encoding="utf-8") as f:
            memo_md = f.read()

        theme = self._extract_theme(memo_md)
        today = date.today().strftime("%Y-%m-%d")
        html_body = markdown(memo_md, extensions=["tables", "fenced_code"])

        toc_items = []
        for line in memo_md.splitlines():
            if line.startswith("## "):
                title = line[3:].strip()
                if not title:
                    continue
                slug = title.lower().replace(" ", "-")
                toc_items.append((title, slug))
                html_body = html_body.replace(
                    f"<h2>{title}</h2>",
                    f'<h2 id="{slug}">{title}</h2>'
                )

        toc_html = ""
        if toc_items:
            toc_html = "<nav><h2>Contents</h2><ul>"
            for title, slug in toc_items:
                toc_html += f'<li><a href="#{slug}">{title}</a></li>'
            toc_html += "</ul></nav>"

        full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Investment Memorandum — Cabido Capital Partners</title>
    <style>
        body {{ font-family: 'Georgia', serif; background: #1a1a2e; color: #eee; line-height: 1.6; margin: 0; padding: 2rem; }}
        .cover {{ text-align: center; page-break-after: always; padding: 5rem 0; }}
        .cover h1 {{ font-size: 3rem; color: #d4af37; margin: 1rem 0; letter-spacing: 2px; }}
        .fund-name {{ font-size: 1.2rem; color: #d4af37; letter-spacing: 4px; text-transform: uppercase; margin-bottom: 3rem; }}
        h2 {{ color: #d4af37; border-bottom: 2px solid #d4af37; padding-bottom: 0.5rem; margin-top: 2rem; }}
        table {{ width: 100%; border-collapse: collapse; margin: 1rem 0; background: #16213e; }}
        th {{ background: #0f3460; color: #d4af37; padding: 0.75rem; text-align: left; }}
        td {{ padding: 0.75rem; border-bottom: 1px solid #0f3460; }}
        tr:nth-child(even) {{ background: #1a1a2e; }}
        nav ul {{ list-style: none; padding-left: 0; }}
        nav a {{ color: #eee; text-decoration: none; }}
        footer {{ text-align: center; margin-top: 3rem; padding-top: 1rem; border-top: 1px solid #d4af37; font-size: 0.85rem; color: #aaa; }}
    </style>
</head>
<body>
    <div class="cover">
        <div class="fund-name">Cabido Capital Partners</div>
        <h1>INVESTMENT MEMORANDUM</h1>
        <h3 style="color:#aaa;font-weight:300;">{theme}</h3>
        <p style="margin-top:3rem;color:#888;">Generated: {today}</p>
        <p style="font-size:0.8rem;color:#666;">For qualified investors only. Past performance does not guarantee future results.</p>
    </div>
    {toc_html}
    {html_body}
    <footer><strong>Cabido Capital Partners (CCP)</strong><br>Proprietary &amp; Confidential — All rights reserved</footer>
</body>
</html>"""

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(full_html)

        return output_path

    def _extract_theme(self, markdown_text: str) -> str:
        for line in markdown_text.splitlines():
            lower = line.strip().lower()
            if lower.startswith("chosen market:") or lower.startswith("mercado elegido:"):
                return line.split(":", 1).strip()
        return "Thematic Opportunity"


RenderMemoToHtmlTool = RenderMemoToHtmlTool


# Tavily web search tool, reads TAVILY_API_KEY from environment automatically
search_tool = TavilySearchTool()
