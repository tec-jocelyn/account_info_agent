# llm.py
import openai
from config import OPENAI_API_KEY, OPENAI_MODEL

openai.api_key = OPENAI_API_KEY


SYSTEM_PROMPT = """
你是一个广告账户查询 Agent。
规则：
1. 不允许编造任何账户数据
2. 需要真实数据时，必须调用工具
3. 如果信息不明确，要向用户澄清
"""


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_ad_account_balance",
            "description": "查询广告账户余额",
            "parameters": {
                "type": "object",
                "properties": {
                    "account_id": {"type": "string"}
                },
                "required": ["account_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_ad_account_base_info",
            "description": "查询广告账户基础信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "account_id": {"type": "string"}
                },
                "required": ["account_id"]
            }
        }
    }
]


def chat(messages):
    return openai.ChatCompletion.create(
        model=OPENAI_MODEL,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto"
    )
