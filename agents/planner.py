from utils.llm_client import chat_completion
from utils.schemas import TravelRequest


def build_planner_prompt(request: TravelRequest) -> str:
    return f"""
请将下面的旅行需求整理为一个清晰的任务规划。

旅行需求：
- 目的地：{request.destination}
- 天数：{request.days}
- 预算：{request.budget_rmb} RMB
- 偏好：{", ".join(request.preferences) if request.preferences else "无"}
- 约束：{", ".join(request.constraints) if request.constraints else "无"}

请输出以下内容：
1. 旅行目标总结
2. 关键偏好总结
3. 关键约束总结
4. 规划这个旅行时需要完成的子任务列表

要求：
- 使用中文
- 输出清晰
- 不要编造不存在的实时价格
"""


def run_planner(request: TravelRequest) -> str:
    system_prompt = """
你是一个专业的旅行规划助手，擅长将用户需求拆解为结构化规划任务。
你的目标是先规划，再生成方案。
"""
    user_prompt = build_planner_prompt(request)
    return chat_completion(system_prompt, user_prompt)