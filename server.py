from urllib.parse import quote_plus

import requests
from bs4 import BeautifulSoup
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("debug-agent-server")

FALLBACK_MESSAGE = "模拟抓取结果：建议检查 Python 环境变量"


@mcp.tool()
def fetch_web_content(query: str) -> str:
    """根据报错信息抓取 DuckDuckGo 搜索结果，返回前 3 条标题与链接。"""
    url = f"https://duckduckgo.com/html/?q=python+{quote_plus(query)}"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        return FALLBACK_MESSAGE

    soup = BeautifulSoup(response.text, "html.parser")
    results = soup.select("a.result__a")[:3]

    if not results:
        return FALLBACK_MESSAGE

    lines = []
    for index, link in enumerate(results, start=1):
        title = link.get_text(strip=True)
        href = link.get("href", "")
        lines.append(f"{index}. {title}\n   {href}")

    return "\n".join(lines)


@mcp.tool()
def save_to_local_file(content: str, filepath: str = "./analysis_result.md") -> str:
    """将内容写入本地 Markdown 文件。"""
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content)
    return "写入成功"


if __name__ == "__main__":
    mcp.run()
