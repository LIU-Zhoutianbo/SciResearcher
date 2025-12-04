# SciResearcher

多智能体科研助手系统，支持PDF解析、图像理解和向量检索。

## 快速开始

1. 安装依赖:
```bash
pip install -r requirements.txt
```

2. 配置环境变量:
```bash
cp .env.example .env
# 编辑 .env 填入你的API密钥
```

3. 运行Gradio界面:
```bash
python app.py
```

或运行FastAPI后端:
```bash
python server.py
```

或运行命令行版本:
```bash
python main.py
```

## 架构

- **services/**: 核心服务层（PDF解析、视觉理解、向量存储）
- **agents/**: 5个智能体（Planner、Retriever、Caption、Reasoner、Reviewer）
- **tools/**: LangChain工具函数
- **data/**: 数据存储目录

## 功能

- PDF文档解析（MinerU）
- 图像理解（Qwen-VL）
- 文本向量化（Qwen-Embed）
- 向量检索（ChromaDB）
- 多智能体协作（LangGraph）
