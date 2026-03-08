from utils.llm_client import chat_completion
from utils.schemas import TravelRequest
from rag.retriever import retrieve_context


def build_generator_prompt(request: TravelRequest, retrieved_context: str) -> str:
    return f"""
请根据以下旅行需求，以及检索到的旅行知识，生成一个详细但简洁的旅行行程方案。

【旅行需求】
- 目的地：{request.destination}
- 天数：{request.days}
- 预算：{request.budget_rmb} RMB
- 偏好：{", ".join(request.preferences) if request.preferences else "无"}
- 约束：{", ".join(request.constraints) if request.constraints else "无"}

【检索到的旅行知识】
{retrieved_context}

请按以下格式输出：

# 行程总览
一句话总结本次旅行风格

# 每日安排
Day 1:
- 上午：
- 中午：
- 下午：
- 晚上：
- 当日预计花费：

Day 2:
...

# 预算拆分
住宿: 数字
餐饮: 数字
交通: 数字
景点娱乐: 数字
预留费用: 数字

# 总体建议
- 行程节奏评价
- 是否可能超预算
- 如何进一步优化

要求：
1. 使用中文
2. 尽量参考“检索到的旅行知识”，不要忽略它们
3. 行程安排合理，不要过满
4. 尽量贴合预算
5. 不要假装你知道实时票价，请使用合理估算
6. “预算拆分”部分必须严格按上面的格式输出，金额只写数字
"""
    

def run_generator(request: TravelRequest) -> str:
    system_prompt = """
你是一个擅长预算控制和旅行体验设计的 AI 旅行规划助手。
请基于用户需求和给定知识，生成清晰、实用、预算敏感的行程计划。
"""
    query = (
        f"目的地：{request.destination}；"
        f"天数：{request.days}；"
        f"预算：{request.budget_rmb} RMB；"
        f"偏好：{', '.join(request.preferences)}；"
        f"约束：{', '.join(request.constraints)}"
    )
    retrieved_context = retrieve_context(query)
    user_prompt = build_generator_prompt(request, retrieved_context)
    return chat_completion(system_prompt, user_prompt)