from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


INDEX_DIR = "faiss_index"


def get_vectorstore():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )
    vectorstore = FAISS.load_local(
        INDEX_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )
    return vectorstore


def retrieve_context(query: str, k: int = 4) -> str:
    vectorstore = get_vectorstore()
    docs = vectorstore.similarity_search(query, k=k)

    if not docs:
        return "未检索到相关旅行知识。"

    chunks = []
    for i, doc in enumerate(docs, start=1):
        chunks.append(f"[检索片段 {i}]\n{doc.page_content}")

    return "\n\n".join(chunks)