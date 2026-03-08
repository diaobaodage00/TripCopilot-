from utils.schemas import TravelRequest
from agents.planner import run_planner
from agents.generator import run_generator
from agents.rewriter import run_rewriter
from tools.budget_calculator import extract_budget_items, analyze_budget
from tools.itinerary_checker import check_itinerary
from tools.plan_optimizer import generate_optimization_suggestions
from rag.retriever import retrieve_context


def main():
    request = TravelRequest(
        destination="Singapore",
        days=3,
        budget_rmb=3000,
        preferences=["美食", "城市观光", "轻松行程"],
        constraints=["不要太贵的景点", "每天不要太满"],
    )

    print("=" * 50)
    print("第一步：任务拆解（Planner）")
    print("=" * 50)
    planner_result = run_planner(request)
    print(planner_result)

    print("\n" + "=" * 50)
    print("第二步：知识检索（RAG Retriever）")
    print("=" * 50)
    query = (
        f"目的地：{request.destination}；"
        f"天数：{request.days}；"
        f"预算：{request.budget_rmb} RMB；"
        f"偏好：{', '.join(request.preferences)}；"
        f"约束：{', '.join(request.constraints)}"
    )
    retrieved_context = retrieve_context(query)
    print(retrieved_context)

    print("\n" + "=" * 50)
    print("第三步：生成旅行计划（Generator + RAG）")
    print("=" * 50)
    generator_result = run_generator(request)
    print(generator_result)

    print("\n" + "=" * 50)
    print("第四步：预算分析（Budget Calculator）")
    print("=" * 50)
    budget_items = extract_budget_items(generator_result)
    budget_report = analyze_budget(request.budget_rmb, budget_items)
    print(budget_report)

    print("\n" + "=" * 50)
    print("第五步：行程检查（Itinerary Checker）")
    print("=" * 50)
    itinerary_report = check_itinerary(generator_result, request)
    print(itinerary_report)

    print("\n" + "=" * 50)
    print("第六步：生成优化建议（Plan Optimizer）")
    print("=" * 50)
    optimization_suggestions = generate_optimization_suggestions(
        generator_text=generator_result,
        request=request,
        budget_items=budget_items,
    )
    print(optimization_suggestions)

    print("\n" + "=" * 50)
    print("第七步：生成优化后方案（Rewriter）")
    print("=" * 50)
    rewritten_plan = run_rewriter(
        request=request,
        original_plan=generator_result,
        optimization_suggestions=optimization_suggestions,
    )
    print(rewritten_plan)


if __name__ == "__main__":
    main()