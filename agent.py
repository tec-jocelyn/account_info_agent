# agent.py
from llm import chat, SYSTEM_PROMPT
import tools


def run_agent(user_message: str):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]

    response = chat(messages)
    msg = response["choices"][0]["message"]

    # 1️⃣ 不需要工具，直接回答
    if not msg.get("tool_calls"):
        return msg["content"]

    # 2️⃣ 需要调用工具
    tool_call = msg["tool_calls"][0]
    tool_name = tool_call["function"]["name"]
    args = tool_call["function"]["arguments"]

    # 调用真实 Open API
    if tool_name == "get_ad_account_balance":
        result = tools.get_ad_account_balance(**eval(args))

    elif tool_name == "get_ad_account_base_info":
        result = tools.get_ad_account_base_info(**eval(args))

    else:
        return "暂不支持该查询类型"

    # 3️⃣ 把工具结果交回 LLM 组织人话
    messages.append(msg)
    messages.append({
        "role": "tool",
        "tool_call_id": tool_call["id"],
        "content": str(result)
    })

    final_resp = chat(messages)
    return final_resp["choices"][0]["message"]["content"]
