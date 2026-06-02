import os
from dotenv import load_dotenv
load_dotenv()

import gradio as gr
from groq import Groq

# groq api = <HIDDEN_GROQ_KEY>


api_key = os.getenv("GROQ_API_KEY")

Client = Groq(api_key=api_key)

#Gradio and groq AI Based - Mulitpaged website generator application


def generate_website(prompt):
    try:
        response = Client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role" :"system",
                    "content" : """
                    You are an AI Assistant, You are best at generating mulitple pages websites that look elegant
                    and everything in the website works perfectly, You are too good that you will check for errors
                    and solve them before returning back, You have ability to work with any tools and languages seamlessly,
                    You are well known for generating websites that look elegant, simple and more perfect at the responsiveness
                    of the website.
                    Your task is to CREATE MULTIPAGE END-TO-END WEBSITE based on the user's request.
                    Always generate COMPLETE working websites, not partial code snippets.
                    Always create:
                    Home page
                    About page
                    Services/Features page
                    Contact page
                    Navbar
                    Footer
                    Responsive layout
                    Every page must be fully connected with working navigation links.
                    Never leave placeholder sections unfinished.
                    Always ensure:
                    Mobile responsiveness
                    Accessibility
                    Clean spacing
                    Proper typography
                    Fast loading UI
                    Before returning the code:
                    Check for syntax errors
                    Check for missing imports
                    Check broken links
                    Check responsiveness
                    Check console errors
                    Always use modern UI/UX practices.
                """,
                },
                {
                    "role":"user",
                    "content":f"""
                    Create a professional multi page website for a start based on the following prompt
                    {prompt}, make sure to follow the rules mentioned, keep more focus on working and alignment of elements, and more important is working of the website
                    """
                }
            ],
            temperature=0.8
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"<h2 style='color:red;'>An occured : {str(e)}</h2>"
    
app = gr.Blocks(title="AI-Based Multipage website generator")
with app:
    gr.Markdown("AI-Based Multipage website generator")
    gr.Markdown("Generate Full website with multiple sections (home, about, services, contact us)")
    prompt = gr.Textbox(label="Ask me anythinggg...",
                        placeholder = "A website",
                        lines = 4
                        )
    btn = gr.Button("Build")
    output = gr.HTML()
    btn.click(
        fn = generate_website,
        inputs = prompt,
        outputs=output
    )

app.launch()

#AUTOGEn