#RAG外挂服务逻辑
import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
#绝对路径动态拼接
DB_DIR = "./data/vector_store"
DOC_PATH = os.path.join(BASE_DIR, "data", "data_structures.md")

# 初始化本地开源中文嵌入模型（首次运行会自动下载，约几百MB，请耐心等待）
embeddings = HuggingFaceEmbeddings(model_name="shibing624/text2vec-base-chinese")


def init_knowledge_base():
    """初始化知识库：读取、切片并向量化存入 Chroma"""

    if os.path.exists(DB_DIR) and os.listdir(DB_DIR):
        print("✅ 检测到本地向量数据库，跳过初始化。")
        return Chroma(persist_directory=DB_DIR, embedding_function=embeddings)

    print("⏳ 首次运行：正在读取本地文档并构建向量数据库...")

    # 这里改用动态计算出来的 DOC_PATH
    loader = TextLoader(DOC_PATH, encoding="utf-8")
    docs = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    splits = text_splitter.split_documents(docs)

    # 这里改用动态计算出来的 DB_DIR
    vectorstore = Chroma.from_documents(documents=splits, embedding=embeddings, persist_directory=DB_DIR)
    print("✅ 知识库构建完成！")
    return vectorstore


# 全局初始化
vectorstore = init_knowledge_base()
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})  # 每次检索最相关的 2 个片段


def search_knowledge(query: str) -> str:
    """提供给智能体调用的检索接口"""
    docs = retriever.invoke(query)
    # 将检索到的片段拼接成一整段文本返回
    context = "\n\n".join([doc.page_content for doc in docs])
    return context