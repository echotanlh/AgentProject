import requests

from .core import tool


@tool("查询指定城市的实时天气。")
def get_weather(city: str) -> str:
    """通过 wttr.in 查询城市天气。"""
    url = f"https://wttr.in/{city}?format=j1"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        current_condition = data["current_condition"][0]
        weather_desc = current_condition["weatherDesc"][0]["value"]
        temp = current_condition["temp_C"]
        return f"当前{city}的天气是{weather_desc}，温度为{temp}°C。"
    except requests.RequestException as error:
        return f"获取天气信息失败: {error}"
    except (KeyError, IndexError) as error:
        return f"解析天气信息失败: {error}"
