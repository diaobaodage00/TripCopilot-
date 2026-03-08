import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_llm_client() -> tuple[OpenAI, str]:
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL")
    model = os.getenv("OPENAI_MODEL")

    if not api_key:
        raise ValueError("缺少 OPENAI_API_KEY，请检查 .env 文件。")

    if not base_url:
        raise ValueError("缺少 OPENAI_BASE_URL，请检查 .env 文件。")

    if not model:
        raise ValueError("缺少 OPENAI_MODEL，请检查 .env 文件。")

    client = OpenAI(api_key=api_key, base_url=base_url)
    return client, model


def chat_completion(system_prompt: str, user_prompt: str) -> str:
    client, model = get_llm_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content