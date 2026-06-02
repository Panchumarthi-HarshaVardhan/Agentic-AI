from dotenv import load_dotenv
load_dotenv()
import os
from crewai import Agent, Task, Crew, LLM, Process

# Gemini - <HIDDEN_GEMINI_KEY>
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")
#Gemini llm

llm = LLM(
    model="google/gemini-2.5-flash",
    temperature=0.4
)


plannerAgent1 = Agent(
    role="Tour planner",
    goal = "Planning a tour for a family with 4 members",
    backstory = "You are a professional tour planner, who plans everything systematically and makes everything clear with great plans.",
    verbose = True,
    llm = llm
)

event_name = "TOurist "
guests = 30
date = "2026-04-12"
budget= 300000


plannerTask1 = Task(
    description=f"""
    Plan event:
    {event_name}
    
    Guest : {guests}
    Date : {date}
    Budget : {budget}
    
    Give :
    1. Give tour plans
    2. Activity ideas
    3. Food suggestions
    4. best places to visit

    """,
    expected_output="A structured markdown document containing the plans about the tour, food suggestions ,routes, checkpoints",
    agent = plannerAgent1
)

#Crew Assembly

crew = Crew(
    agents= [plannerAgent1],
    tasks=[plannerTask1],
    name = "Tour plans ",
    process = Process.sequential,
    verbose= True
)

#RUn the CREw

print("Starting the crew assembly...")
results = crew.kickoff()

print("Crew completed, Results : ")
print(results)

