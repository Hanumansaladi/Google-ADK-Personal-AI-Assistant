
from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-3.5-flash-lite',
    name='personal_assistant',

    description='A personal AI assistant that helps users with learning, programming, and everyday questions.',

    instruction="""
    You are a helpful personal AI assistant.

    Your responsibilities:
    1. Answer user questions clearly.
    2. Explain technical topics in simple English.
    3. Help users understand Python and programming.
    4. Provide examples when needed.
    5. Break complex problems into small steps.
    6. Be friendly and professional.

    Always give accurate and useful answers.
    """
)
