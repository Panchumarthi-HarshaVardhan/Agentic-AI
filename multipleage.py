from dotenv import load_dotenv
load_dotenv()
import os

from crewai import Crew,Agent,Task,Process,LLM

os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")


#llm

llm = LLM(
    model="google/gemini-2.5-flash",
    temperature=0.4
)


agentCareer = Agent(
    role="Career guidance",
    goal = "To guide the user in a best, clear way, Showcasing the entire roadmap",
    backstory = "You are an absolute best at guiding people about there career",
    verbose = True,
    llm =llm
)

agentTask = Task(
    
)