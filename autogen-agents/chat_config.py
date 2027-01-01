from openai import OpenAI
import os
from dotenv import load_dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()
def create_chat_client():
    chat_client= OpenAI(
        base_url=os.getenv("BASE_URL"),
        api_key=os.getenv("API_KEY")
    )
    return chat_client;

def chat_response(prompt):
    chat_client= create_chat_client()

    response= chat_client.chat.completions.create(
       model=os.getenv("MODEL"),
       messages=[
           {
               "role":"user",
               "content":prompt
           }
       ]
    )

    answer= response.choices[0].message.content.strip()

    return answer

def create_agentframework_client():
    return OpenAIChatCompletionClient(
        model= os.getenv("MODEL"),
        base_url=os.getenv("BASE_URL"),
        api_key=os.getenv("API_KEY"),
        model_info={
            "vision":True,
            "function_calling":True,
            "json_output": False,
            "family": "unknown",
            "structured_output": False
        }
    )
