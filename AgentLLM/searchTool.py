from typing import Any

from ddgs import DDGS

"""
results = DDGS().text("英伟达最新的GPU型号是什么", max_results=5)
for r in results:
    print(r)
"""


def search(query:str, max_results=5) -> list[dict[str, Any]] | None:
    """
    基于ddgs的实战网页搜索引擎工具
    :param query:
    :return:
    """
    print(f"正在使用ddgs搜索: {query}")
    try:
        results = DDGS().text(query, max_results=max_results)
        if len(results) :
            return results
    except Exception as e:
        print(f"搜索发生错误: {e}")
        return None

if __name__ == "__main__":
    results = search("英伟达最新显卡型号")
    if results is not None: [print(r) for r in results]