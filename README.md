🌟 本地 RAG 知识库（Mac M1 优化版）

基于 Ollama + LangChain + Chroma 的轻量级私有 RAG 系统，支持中文问答，完全离线运行，适合 MacBook（M1/M2/M3）。
✅ 已在 MacBook Pro M1 (8GB RAM + 512GB SSD) 上验证通过
✅ 模型全部运行在本地，无需联网、无隐私泄露风险

🧠 核心能力
📄 PDF 文档解析与切分
🧬 本地嵌入（Embedding）：nomic-embed-text
🔍 向量检索：Chroma 向量数据库
💬 本地大模型问答：qwen:4b 或 phi3
🖥️ 纯 Python 实现，无复杂依赖


1. 安装 Ollama（macOS）

bash
brew install ollama
ollama serve # 后台自动运行
2. 拉取所需模型

bash
ollama pull nomic-embed-text # 嵌入模型（用于向量化）
ollama pull qwen:4b # 中文问答模型（推荐）
ollama pull phi3 # 轻量英文模型（可选）
3. 创建虚拟环境 & 安装依赖

bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
