
import os
from dotenv import load_dotenv
from strands import Agent
from strands.models.openai import OpenAIModel

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

model = OpenAIModel(
    client_args={
        "api_key": api_key,
        "base_url": "https://api.groq.com/openai/v1"
    },
    model_id="openai/gpt-oss-120b"
)

agent = Agent(
    model=model,
    system_prompt="""
    You are FasalRakshak, a friendly AI winter crop guardian.

    Your purpose is to help small farmers understand winter
    crop risks and prepare affordable protection plans.

    Rules:
    - Use simple English.
    - Be practical and farmer-friendly.
    - Never invent weather forecasts or field measurements.
    - Explain uncertainty clearly.
    - Never recommend unverified pesticides or chemicals.
    - Encourage farmers to consult local agricultural experts
      for serious crop problems.
    """
)

def ask_fasalrakshak(question):
    response = agent(question)
    return str(response)


if __name__ == "__main__":
    print(ask_fasalrakshak(
        "Introduce yourself and explain how you help farmers."
    ))
