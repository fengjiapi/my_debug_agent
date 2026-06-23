import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server_params = StdioServerParameters(
        command="python",
        args=["server.py"]
    )

    print("🔗 正在连接智能体服务器...")
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # 列出可用工具
            tools = await session.list_tools()
            print("✅ 可用工具:", [t.name for t in tools.tools])

            # 测试工具 1：抓取网页
            print("\n🌐 测试抓取功能：查询 'IndexError list index out of range'...")
            result_fetch = await session.call_tool(
                "fetch_web_content",
                arguments={"query": "IndexError list index out of range"}
            )
            print("📥 抓取结果（前200字符）:\n", result_fetch.content[0].text[:200] + "...\n")

            # 测试工具 2：保存到本地文件
            print("💾 测试保存文件功能...")
            result_save = await session.call_tool(
                "save_to_local_file",
                arguments={
                    "content": "# 测试报告\n这是智能体自动抓取并生成的分析结果。",
                    "filepath": "./analysis_result.md"
                }
            )
            print("📄 文件操作结果:", result_save.content[0].text)

            print("\n✨ 测试完成！请检查项目文件夹下是否生成了 analysis_result.md 文件。")

if __name__ == "__main__":
    asyncio.run(main())