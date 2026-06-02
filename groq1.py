import os
from dotenv import load_dotenv
load_dotenv()
from groq import Groq
#<HIDDEN_GROQ_KEY>

class AIGroq:
    
    def __init__(self, api_key, model_name = "llama-3.3-70b-versatile"):
        self.client = Groq(api_key = api_key)
        self.model_name = model_name
        
    def generate_Response(self, prompt):
        response = self.client.chat.completions.create(
            model = self.model_name,
            messages = [{"role":"user", "content":prompt}],
            max_tokens = 1024,
            temperature = 0.7
        )
        return response.choices[0].message.content.strip()
    
    def execute_task(self, task_details):
        task_prompt = f"""
        You are an autonomous AI Agent
        Task
        {task_details}
        Solve this step by step
        """
        return self.generate_Response(task_prompt)
    
    def learn_exp(self, experience_details):
        learn_prompt = f""" 
        You are an AI Agent, analyze the following experience and provide insights to improve
        Experience 
        {experience_details}
        Reflect on this experience and provide insights for improvements 
        """
        return self.generate_Response(learn_prompt)
    
if __name__ == "__main__":
        
    while True:
        API_Key = os.getenv("GROQ_API_KEY")
        agent = AIGroq(API_Key)
    #prompt = input("Ask me anything... ")
    #response = agent.generate_Response(prompt)
    #print("There you go  :  ", response)
    
    #prompt1 = "Provide top 3 bikes companies with details"
    #response1 = agent.execute_task(prompt1)
    #print("AI response : ", response1)
        prompt2 = input("Ask me anything/// ")
        
        if prompt2 == 'exit':
            print("Take care")
            break
        
        response2 = agent.learn_exp(prompt2)
        print(response2)
