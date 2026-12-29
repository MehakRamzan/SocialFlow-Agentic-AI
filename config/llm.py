import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

load_dotenv()


def get_llm():

    provider = os.getenv("LLM_PROVIDER", "ollama").lower()
    temperature = float(os.getenv("TEMPERATURE", "0.7"))

    if provider == "modal":

        token_id = os.getenv("MODAL_PROXY_TOKEN_ID")
        token_secret = os.getenv("MODAL_PROXY_TOKEN_SECRET")
        base_url = os.getenv("MODAL_BASE_URL")
        model = os.getenv("MODAL_MODEL")

        if not all([token_id, token_secret, base_url, model]):
            raise ValueError("Missing Modal configuration in .env")

        return ChatOpenAI(
            model=model,
            base_url=base_url,
            api_key=f"{token_id}.{token_secret}",
            temperature=temperature,
            timeout=180,
            max_retries=0
        )


    elif provider == "groq":

        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_MODEL")
        base_url = os.getenv("GROQ_BASE_URL")

        if not all([api_key, model, base_url]):
            raise ValueError("Missing Groq configuration in .env")

        return ChatOpenAI(
            model=model,
            api_key=api_key,
            base_url=base_url,
            temperature=temperature,
            timeout=90,
            max_retries=1
        )
    
    elif provider == "ollama":

        return ChatOllama(
            model=os.getenv("OLLAMA_MODEL", "llama3.2:3b"),
            base_url=os.getenv(
                "OLLAMA_BASE_URL",
                "http://localhost:11434"
            ),
            temperature=temperature
        )

    else:
        raise ValueError(f"Unsupported provider: {provider}")