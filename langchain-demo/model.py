from langchain_openai import ChatOpenAI

qwen_model = ChatOpenAI(
    model="Qwen/Qwen3-30B-A3B-Instruct-2507",
    temperature=0.1,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)

openai_model = ChatOpenAI(
    model="openai/gpt-oss-20b",
    temperature=0.1,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)