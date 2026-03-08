from pathlib import Path
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


DATA_DIR = Path("data")
INDEX_DIR = "faiss_index"


def load_documents():
    documents = []
    for file_path in DATA_DIR.glob("*.txt"):
        loader = TextLoader(str(file_path), encoding="utf-8")
        docs = loader.load()
        documents.extend(docs)
    return documents


def main():
    print("开始加载文本文件...")
    documents = load_documents()
    print(f"共加载 {len(documents)} 个文档。")

    print("开始切分文本...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )
    split_docs = splitter.split_documents(documents)
    print(f"共得到 {len(split_docs)} 个文本块。")

    print("开始加载 embedding 模型...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )

    print("开始建立 FAISS 索引...")
    vectorstore = FAISS.from_documents(split_docs, embeddings)

    print("保存索引到本地...")
    vectorstore.save_local(INDEX_DIR)

    print("索引构建完成。")


if __name__ == "__main__":
    main()