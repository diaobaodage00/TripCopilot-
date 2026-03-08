from rag.retriever import retrieve_context

query = "我想去新加坡玩3天，预算有限，喜欢美食和城市观光，希望行程轻松一点。"
result = retrieve_context(query)

print("检索结果：")
print(result)