from openai import OpenAI
from dotenv import load_dotenv
import os

from tools import TOOLS_SCHEMAS
from skills import skill_prompt

load_dotenv()

client = OpenAI(
api_key=os.getenv("LLM_API_KEY"),
base_url=os.getenv("BASE_URL")
)

# user_input = input("Enter your query: ")

SYSTEM_PROMPT = f"""
You are a coding agent designed to help developers with programming tasks.
Use relevant tools to answer the query.

You have a skills available. Each one is a set of instruction for a task.
If a skill matche what the user wants , call read_skill first and follow it

{skill_prompt()}
"""



def call_llm(messages):
    response = client.chat.completions.create(
        model="auto",
        messages=messages,
        tools=TOOLS_SCHEMAS,
    )
    message =  response.choices[0].message


    usage = {
        "prompt_tokens": response.usage.prompt_tokens,
        "completion_tokens": response.usage.completion_tokens,
        "total_tokens": response.usage.total_tokens,
    }   
    return message, usage