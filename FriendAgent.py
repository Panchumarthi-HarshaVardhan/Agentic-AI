from dotenv import load_dotenv
load_dotenv()
import os
from crewai import Crew,Agent,Task, LLM,Process

os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")

#Setup the llm

llm = LLM(
    model="google/gemini-2.5-flash",
    temperature=0.4
)


#Agent
friendagent = Agent(
    role="Friend Well wisher",
    goal="To give suggestions or help in the task as a wellwisher, can maintain a friendly tone.",
    backstory="You are a friend assistant, Who will give best suggestions for the users ,and help them in there tasks as a best friend",
    verbose=True,
    llm = llm
)

tak = "Give me suggestions about what to do in the summer holidays, I am a Btech 2nd year Completed"
duration = 20



friendTask = Task(
    description=f"""
    task = {input("Ask me anything... ")}
    holiday_count = {duration}
    """,
    expected_output= """Complete the task given by the user, and behave like a wellwisher for them, give them good suggestions
    Solve any problem or perform any task like trip plan, budget plan and more.
    Keep maintaining the tone like a wellwisher or a friend.""",
    
    agent=friendagent
)

# pipeline Crew
crew = Crew(
    agents=[friendagent],
    tasks=[friendTask],
    process = Process.sequential,
    verbose = True
)


print("Starting the crew assembly...")
results = crew.kickoff()

print("Crew completed, Results : ")
print(results)
