
import os
from langchain_google_genai import ChatGoogleGenerativeAI


def build_llm(chat_args):
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0,
        convert_system_message_to_human=True
    )
