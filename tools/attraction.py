import os

from tavily import TavilyClient

from .core import tool


@tool("根据城市和天气搜索推荐的旅游景点。")
def get_attraction(city: str, weather: str) -> str:
    """使用 Tavily 搜索适合当前天气的景点。"""
    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        return "未找到Tavily API密钥，请检查环境变量配置。"

    query = f"{city} 在{weather}天气下最值得去的景点推荐及理由"
    try:
        response = TavilyClient(api_key=api_key).search(
            query,
            search_depth="basic",
            include_answer=True,
        )
        if response.get("answer"):
            return response["answer"]

        formatted_results = [
            f"- {result.get('title')}: {result.get('content')}"
            for result in response.get("results", [])
        ]
        if not formatted_results:
            return "抱歉，没有找到相关的旅游景点推荐"
        return "根据搜索，为您找到以下信息：\n" + "\n".join(formatted_results)
    except Exception as error:
        return f"搜索景点信息失败: {error}"
