# AgentProject

## 工具管理

所有工具的实现放在 `tools/` 目录中，每个工具模块可以定义一个或多个工具函数。添加工具时：

1. 在 `tools/` 下新建 Python 模块。
2. 使用 `@tool("工具用途说明")` 标记函数，并为参数添加类型注解。
3. 返回字符串作为工具执行结果。

例如：

```python
from .core import tool


@tool("查询指定城市的空气质量。")
def get_air_quality(city: str) -> str:
    return f"{city}的空气质量信息"
```

应用启动时会自动发现并注册 `tools/` 下标记了 `@tool` 的函数。函数名、签名和用途说明会自动加入模型提示词，因此新增工具不需要修改注册表、主循环或系统提示词。工具名称必须唯一；重名会明确报错。

移除工具时，删除对应工具函数或模块即可。`getWeather.py` 和 `getArraction.py` 仅保留为旧导入路径的兼容包装，新的工具实现应放在 `tools/` 中。

## 配置与运行

- `DEEPSEEK_API_KEY`：语言模型 API 密钥。
- `TAVILY_API_KEY`：景点搜索工具使用的 Tavily API 密钥。

运行 `main.py` 启动示例对话。
