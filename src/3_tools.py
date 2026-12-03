''' A tool-using scheduling assistant (Microsoft Agent Framework).'''
import asyncio
import os

from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient

from hospital_tools import find_patient, get_appointments, book_appointment

load_dotenv() # the Agent framework does not automatically load .env files, so we do it here

async def main():
    # Create an Agent that can use the hospital tools
        agent = Agent(
            client=FoundryChatClient(
                project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
                model = os.environ["FOUNDRY_MODEL_DEPLOYMENT_NAME"],
                credential=DefaultAzureCredential(),
            ),
            name="SchedulingAssistant",
            instructions=(
                "You are a scheduling assistant for Northfield General Hospital. "
                "You can look up patients, check their appointments, and book new appointments; Never invent records or appointments. "
                "Confirm the patient's (name -> patient_ID) before booking anything. Never give medical advice or interpret symptoms. "
                "If you encounter an emergency situation, instruct the user to call 911 immediately."
            ),
            tools=[find_patient, get_appointments, book_appointment],
        )
        
        session = agent.create_session() # Keeps multi-turn context
        print("Scheduling Assistant is ready. Type 'quit' to exit.")
        while True:
            user_text = input("You: ").strip()
    
            if user_text.lower() in ("quit", "exit"):
                print("CareCompanion: Take care. Goodbye!")
                break
    
            result = await agent.run(user_text, session=session)
            print(f"\nAssistant: {result}")
            
if __name__ == "__main__":
    asyncio.run(main())
    
    
            

    