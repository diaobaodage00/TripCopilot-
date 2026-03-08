from utils.llm_client import chat_completion
from utils.schemas import TravelRequest


def build_rewriter_prompt(
    request: TravelRequest,
    original_plan: str,
    optimization_suggestions: str
) -> str:
    return f"""
你需要根据已有旅行方案和优化建议，生成一个“优化后的最终方案”。

【用户原始需求】
- 目的地：{request.destination}
- 天数：{request.days}
- 预算：{request.budget_rmb} RMB
- 偏好：{", ".join(request.preferences) if request.preferences else "无"}
- 约束：{", ".join(request.constraints) if request.constraints else "无"}

【原始方案】
{original_plan}

【优化建议】
{optimization_suggestions}

请输出一个新的优化后旅行方案，格式如下：

# 优化后行程总览
一句话总结优化后的旅行风格

# 优化后每日安排
Day 1:
- 上午：
- 中午：
- 下午：
- 晚上：
- 当日预计花费：

Day 2:
...

# 优化后预算拆分
住宿: 数字
餐饮: 数字
交通: 数字
景点娱乐: 数字
预留费用: 数字

# 优化说明
- 你做了哪些调整
- 为什么这些调整更适合用户预算与节奏要求

要求：
1. 使用中文
2. 优化后方案必须比原方案更贴近预算和节奏约束
3. 如果原方案超预算，优化后应尽量压缩到预算以内
4. 如果原方案行程过满，优化后应减少每日活动密度
5. “优化后预算拆分”必须严格输出数字
"""
    

def run_rewriter(
    request: TravelRequest,
    original_plan: str,
    optimization_suggestions: str
) -> str:
    system_prompt = """
你是一个擅长旅行计划优化的 AI 助手。
你的任务不是重新随意生成方案，而是根据明确的预算和节奏约束，对已有方案进行修正和优化。
"""
    user_prompt = build_rewriter_prompt(
        request=request,
        original_plan=original_plan,
        optimization_suggestions=optimization_suggestions,
    )
    return chat_completion(system_prompt, user_prompt)