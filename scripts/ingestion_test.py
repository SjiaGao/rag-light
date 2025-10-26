import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings  # 推荐用新版
import chromadb
from chromadb.utils import embedding_functions


def ingest_pdf(pdf_path):
    # 1. 加载并切分文档
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    texts = text_splitter.split_documents(documents)

    # 2. 确保目录存在
    # 获取项目根目录
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    persist_dir = os.path.join(project_root, "data")
    os.makedirs(persist_dir, exist_ok=True)

    # 3. 使用 Chroma 的原生持久化客户端
    client = chromadb.PersistentClient(path=persist_dir)

    # 4. 清理可能的旧集合（可选）
    collection_name = "rag_docs"
    try:
        client.delete_collection(collection_name)
    except:
        pass  # 不存在就跳过

    # 5. 创建新集合（注意：Ollama 模型需通过 LangChain 调用，这里只存文本）
    # 我们仍用 LangChain 的 Chroma 来处理嵌入
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    db = Chroma(
        client=client,
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory=persist_dir
    )

    # 6. 添加文档
    db.add_documents(texts)

    # 7. 显式持久化（虽然 PersistentClient 通常自动保存） 不需要显示保存
    # db.persist()

    print(f"✅ 成功存入 {len(texts)} 个文本块到 {os.path.abspath(persist_dir)}")

ingest_pdf("/Users/aduiduidui/Downloads/ceshi.pdf")