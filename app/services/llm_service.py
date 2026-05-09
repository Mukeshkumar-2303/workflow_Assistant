import os
from dotenv import load_dotenv
from openai import OpenAI
from groq import Groq

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def get_llm_client(provider="groq"):

    if provider == "openai":
        return OpenAI(api_key=OPENAI_API_KEY)

    return Groq(api_key=GROQ_API_KEY)