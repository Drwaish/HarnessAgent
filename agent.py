import json

from llm import  SYSTEM_PROMPT, call_llm
from tools import TOOLS, TOOLS_SCHEMAS
from context import reminder

user_input = input("Enter your query: ")

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": user_input}
]

while True:

    message, usage = call_llm(messages+[reminder()])

    messages.append(message.model_dump(exclude_none=True))

    if message.content:
        print("LLM Response:", message.content, "\n")

    if not message.tool_calls:
        break
    if message.tool_calls:
        for tool_call in message.tool_calls:
            try:
                tool_args = json.loads(tool_call.function.arguments)
                result = TOOLS[tool_call.function.name](**tool_args)
                print(f"Tool '{tool_call.function.name}' executed with result: {result}\n")
           
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })
            except Exception as e:
                print(f"Error occurred while executing tool '{tool_call.function.name}': {e}\n")

    print("Usage:", usage, "\n")