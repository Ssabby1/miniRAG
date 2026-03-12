from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

def ask_llm(message: str):
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gemini-2.5-flash"),
        messages=[
            {"role": "user", "content": message}
        ]
    )
    return response.choices[0].message.content

def ask_llm_with_context(context: str, question: str):
    prompt = f"""
你是一个文档问答助手。
你必须优先根据提供的文档内容回答问题。
如果文档中没有相关信息，就明确回答：文档中没有相关信息。

文档内容：
{context}

用户问题：
{question}
"""

    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gemini-2.5-flash"),
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

def ask_llm_with_chunks(chunks: list[str], question: str):
    context = "\n\n".join(chunks)

    prompt = f"""
你是一个文档问答助手。
你必须根据提供的文档片段回答问题。
如果文档片段中没有相关信息，就明确回答：文档中没有相关信息。

文档片段：
{context}

用户问题：
{question}
"""

    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gemini-2.5-flash"),
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content