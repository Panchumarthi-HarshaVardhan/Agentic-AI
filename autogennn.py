import os
from dotenv import load_dotenv
load_dotenv()

# pip install autogen
import autogen

config_list = [
    {
        "model" : "llama-3.2-70b-versatile",
        "api_key":os.getenv("GROQ_API_KEY"),
        "base_url":"https://api.groq.com/openai/v1"
    }
]
#assistant_agent


assistant = autogen.AssistantAgent(
    name = "Assistant",
    llm_config = {"config_list":config_list}
)


user_proxy = autogen.UserProxyAgent(
    name="UserProxyAgent",
    code_execution_config = {"use_docker":False}
)

task = "Write a program function to caluculate the factorial of a number"

result = assistant.run(task, user_proxy)

user_proxy.initiate_chat(assistant, task)