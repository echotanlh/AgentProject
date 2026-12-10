import os
import re
from OpenAICompatibleClient import OpenAICompatibleClient
from config import AGENT_SYSTEM_PROMPT
from tools import discover_tools, format_tool_descriptions


def main_function(user_prompt: str):
    available_tools = discover_tools()
    system_prompt = AGENT_SYSTEM_PROMPT.replace(
        "{available_tools}",
        format_tool_descriptions(available_tools),
    )

    print("系统提示:\n" + system_prompt + "\n" + "=" * 40)

    # 配置LLM客户端
    # 请根据您使用得服务，将这里替换成对应的凭据和地址
    API_KEY = os.environ.get("DEEPSEEK_API_KEY")
    BASE_URL = "https://api.deepseek.com"
    MODEL_ID = "deepseek-flash"

    llm = OpenAICompatibleClient(
        model=MODEL_ID,
        api_key=API_KEY,
        base_url=BASE_URL
    )

    # 初始化
    # user_prompt = "你好，请帮我拆线呢以下今天杭州的天气，然后根据天气推荐一个合适的旅游景点。"
    prompt_history = [f"用户请求：{user_prompt}"]

    print(f"用户输入：{user_prompt}\n" + "=" * 40)

    # 运行主循环
    for i in range(5):  # 设置最大循环次数
        print(f"--- 循环{i + 1}---\n")

        # 构建prompt
        full_prompt = "\n".join(prompt_history)

        # 调用LLM进行思考
        llm_output = llm.generate(full_prompt, system_prompt=system_prompt)
        # 模型可能会输出多余的Thought和Action, 需要截断
        mathch = re.search(r'(Thought:.*?Action:.*?)(?=\n\s*(?:Thought:|Action:|Observation:)|\Z)', llm_output,
                           re.DOTALL)
        if mathch:
            truncated = mathch.group(1).strip()
            if truncated != llm_output.strip():
                llm_output = truncated
                print("已截断多余的 Thought-Action 对")
        print(f"模型输出:\n{llm_output}\n")
        prompt_history.append(llm_output)

        # 解析并执行行动
        action_match = re.search(r'Action:(.*)', llm_output, re.DOTALL)
        if not action_match:
            observation = "错误：未能解析到Action字段。请确保你的回复严格遵循'Tought:...Action:...'的格式"
            observation_str = f"Observation:{observation}"
            print(f"{observation_str}\n" + "=" * 40)
            prompt_history.append(observation_str)
            continue
        action_str = action_match.group(1).strip()

        if action_str.startswith("Finish"):
            # print("action_str:", action_str)
            final_answer = re.search(r'Finish\[(.*)\]', action_str).group(1)
            print(f"任务完成，最终答案：{final_answer}")
            break

        tool_name = re.search(r'(\w+)\(', action_str).group(1)
        args_str = re.search(r'\((.*)\)', action_str).group(1)
        kwargs = dict(re.findall(r'(\w+)="([^"]*)"', args_str))

        if tool_name in available_tools:
            observation = available_tools[tool_name](**kwargs)
        else:
            observation = f"错误：未定义的工具'{tool_name}'"

        # 记录观察结果
        observation_str = f"Observation:{observation}"
        print(f"{observation_str}\n" + "=" * 40)
        prompt_history.append(observation_str)



# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    user_prompt = "你好，请帮我拆线呢以下今天杭州的天气，然后根据天气推荐击中合适的出行游玩方案。"
    main_function(user_prompt)
