import os
from openai import OpenAI
from dotenv import load_dotenv
from typing import List,Dict

# 加载 .env 文件中的环境变量
load_dotenv()

class HelloAgentsLLM:
    """
    一个用于调用任何兼容openai接口的LLM服务的客户端,并默认使用流式响应
    """
    def __init__(self, model: str = None, api_key: str = None, base_url: str = None, timeOut: int = None):
        """初始化客户端，优先使用传入的参数，若未传入则从环境变量中获取
        :param model:
        :param api_key:
        :param base_url:
        :param timeOut:
        """
        self.model = model or os.getenv("DEEPSEEK_MODEL_ID")
        api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        base_url = base_url or os.getenv("DEEPSEEK_BASE_URL")
        timeout = timeOut or int(os.getenv("DEEPSEEK_TIMEOUT", 60))  # 默认超时时间为60秒

        if not all([self.model, api_key, base_url]):
            raise ValueError("模型ID、API密钥和服务地址必须被提供")

        self.client = OpenAI(api_key=api_key, base_url=base_url, timeout=timeout)

    def think(self, messages: List[Dict[str,str]], temperature: float = 0) -> str:
        """调用大预言模型进行思考，并返回其响应"""
        print("正在调用{self.model}模型...")
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                stream=True
            )
            # c处理流式响应
            print("大预言模型响应成功。")
            collected_content=[]
            for chunk in response:
                if not chunk.choices:
                    continue
                content = chunk.choices[0].delta.content or ""
                print(content, end="", flush=True)
                collected_content.append(content)
            print("\n")  # 在流式结束后换行
            return "".join(collected_content)
        except Exception as e:
            print(f"调用LLM API时发生错误: {e}")
            return None

if __name__ == "__main__":
    # 测试代码
    llm = HelloAgentsLLM()
    messages = [
        {"role": "system", "content": "你是一个python编程专家，擅长算法和数据结构"},
        {"role": "user", "content": "写一个快速排序算法"}
    ]
    response = llm.think(messages)
    print("模型最终输出:", response)