from dotenv import load_dotenv
load_dotenv()
import os
from crewai import Agent, Task, Crew, LLM, Process

# Gemini - <HIDDEN_GEMINI_KEY>
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
#Gemini llm

llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.4
)

plannerAgent1 = Agent(
    role="Event Planner",
    goal = "Planning a party for a 12 year old boy's birthday party",
    backstory = "You are a professional event planner, who plans everything systematically and makes everything clear with great plans.",
    verbose = True,
    llm = llm
)

budgetAgent2 = Agent(
    role="Budget Manager",
    goal ="To find the budget for the trip accurately",
    backstory ="You are best at finding the budget for the trips, with clear statements of the budgets",
    verbose = True,
    llm = llm
)

event_name = "Morsey"
guests = 30
date = "2026-04-12"
budget= 300000
venue = "Community center"


plannerTask1 = Task(
    description=f"""
    Plan event:
    {event_name}
    
    Guest : {guests}
    Date : {date}
    Venue : {venue}
    Budget : {budget}
    
    Give :
    1. Theme suggestions
    2. Activity ideas
    3. Food suggestions
    4. Anyother suggestions

    """,
    expected_output="A structured markdown document containing the party checklist, menu, game list, and schedule.",
    agent = plannerAgent1
)


budgettask2 = Task(
    description=f"""
    budget : {budget}
    Check if budget is sufficient and plan according to the people and the budget we have
    """,
    expected_output="A clean overview of budget usages for all the of the days in the trip",
    agent=budgetAgent2
)


riskAgent = Agent(
    role="Risk Analyzer",
    goal="To analyze the risk",
    backstory="you are a best risk analyzer who specifies the risks clearly",
    verbose=True,
    llm = llm
)

riskTask = Task(
    description="""
    Analyze the risks:
    
    1. Access the logistics of the event, including transportation, parking and all.
    2. evaluate the safety measures in place, such as crowd control.
    3. Weather forecast.
    4. Provide ideas for mitigating the risks that can be possible.
    """,
    expected_output=" A clear statements about the risk analysis, with all the possibilities and also the ideas to mitigate them",
    agent=riskAgent
)


#Crew Assembly

crew = Crew(
    agents= [plannerAgent1, budgetAgent2],
    tasks=[plannerTask1, budgettask2],
    name = "Birthday party Planning Crew",
    process = Process.sequential,
    verbose= True
)

#RUn the CREw

print("Starting the crew assembly...")
results = crew.kickoff()

print("Crew completed, Results : ")
print(results)
