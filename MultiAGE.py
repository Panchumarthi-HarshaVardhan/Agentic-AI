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

researchAgent1 = Agent(
    role="Researcher",
    goal = "Researching the info throughly",
    backstory = "You are a professional Researcher, who thoroughly research the concepts of the file, paper, or their text",
    verbose = True,
    llm = llm
)

analsAgent2 = Agent(
    role="Analyst",
    goal ="To analyst the paper, or the research content accurately",
    backstory ="You are best at analysis of the content from the research or the content given by the user",
    verbose = True,
    llm = llm
)


writerAgent = Agent(
    role="Writer",
    goal="To Write the content",
    backstory="you are a best writing the content, in a way that no copyright issues will be there",
    verbose=True,
    llm = llm
)

reviewerAgent = Agent(
    role = "Reviewer",
    goal = "To review the content written by the writer",
    backstory = " You are a master at reviewing the content written by the writer",
    verbose = True,
    llm = llm
)

concept_name = "AutoGen"
date = "2026-04-12"

researchTask1 = Task(
    description=f"""
    Concept:
    {concept_name}
    Date : {date}
    
    Research about the {concept_name} thoroughly,
    """,
    expected_output="A structured markdown document containing the details about the research content, what is observed.",
    agent = researchAgent1
)

analstask2 = Task(
    description=f"""
    concept : {concept_name}
    Check if concept suits the concept researched by the researcher, analyse the content researched
    """,
    expected_output="A clean analysis of the content that is researched",
    agent=analsAgent2
)

writerTask = Task(
    description=f"""
    concept : {concept_name}
    write the content about the concept, and write the content based on the analysis and the research done.
    Content to Write in the paper :
    1. Introduction
    2. Background
    3. Existing Technologies
    4. Architecture
    5. Methodologies
    6. Algorithms
    7. Applications
    8. Advantages
    9. Limitations
    10. Future Scope
    """,
    expected_output="Content written cleanly based on the concepr, research, analysis",
    agent=writerAgent
)

reviewerTask = Task(
    description=f"""
    concept : {concept_name}
    Review the content written by the writeragent.
    """,
    expected_output="A neat review on the content written by the writer, give any suggestions to improve",
    agent=researchAgent1
)

#Crew Assembly
crew = Crew(
    agents= [researchAgent1, analsAgent2, writerAgent, reviewerAgent],
    tasks=[researchTask1, analstask2, writerTask, reviewerTask],
    name = "Content creation On a Concept",
    process = Process.sequential,
    verbose= True
)
#RUn the CREw
print("Starting the crew assembly...")
results = crew.kickoff()

print("Crew completed, Results : ")
print(results)

