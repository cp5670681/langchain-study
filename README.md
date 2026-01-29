# LangChain & LangGraph 学习项目

这是一个系统学习 LangChain 和 LangGraph 的示例项目，包含了从基础到进阶的实战教程。

## 📚 项目结构

```
langchain-study/
├── langchain-demo/        # LangChain 基础教程
│   ├── 0_overview.ipynb              # LangChain 概览
│   ├── 1_hello_world.ipynb           # 基础调用
│   ├── 2_streaming.ipynb             # 流式输出
│   ├── 3_structured_output.ipynb     # 结构化输出
│   ├── 4_short_term_memory.ipynb     # 短期记忆
│   ├── 5_dynamic_system_prompt.ipynb # 动态系统提示词
│   ├── 6_dynamic_model.ipynb         # 动态模型切换
│   ├── 7_human_in_the_loop.ipynb     # 人机协作
│   └── model.py                      # 模型配置工具
│
├── langgraph-demo/        # LangGraph 工作流教程
│   ├── 0_overview.ipynb              # LangGraph 概览
│   ├── 1_node.ipynb                  # 节点基础
│   ├── 2_edge.ipynb                  # 边和连接
│   ├── 3_conditional_edge.ipynb      # 条件分支
│   ├── 4_memory.ipynb                # 状态持久化
│   ├── 5_interrupt.ipynb             # 人工中断
│   └── 6_llm.ipynb                   # LLM 集成
│
├── pyproject.toml         # 项目依赖配置
├── uv.lock                # 依赖锁定文件
└── .env                   # 环境变量配置（不会提交到 Git）
```

## 🚀 快速开始

### 1. 环境要求

- Python >= 3.13
- 推荐使用 [uv](https://github.com/astral-sh/uv) 作为包管理器

### 2. 安装依赖

使用 uv（推荐）：

```bash
# 安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 同步依赖
uv sync
```

或使用 pip：

```bash
pip install -e .
```

### 3. 配置环境变量

创建 `.env` 文件并配置你的 API 密钥：

```bash
# OpenAI / OpenRouter / 其他兼容接口
OPENAI_API_KEY=your_api_key_here
OPENAI_API_BASE=https://api.openai.com/v1

# DeepSeek
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_API_BASE=https://api.deepseek.com

# Google Gemini
GOOGLE_API_KEY=your_api_key_here
GOOGLE_API_BASE=https://generativelanguage.googleapis.com
```

### 4. 运行 Jupyter Notebook

```bash
# 激活虚拟环境（如果使用 uv）
source .venv/bin/activate

# 启动 Jupyter Notebook
jupyter notebook
```

然后在浏览器中打开相应的 notebook 文件即可。
