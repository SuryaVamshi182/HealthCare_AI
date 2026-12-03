''' Multi-turn conversation with care companion agent '''
import os

from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

project = AIProjectClient(
    endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential = DefaultAzureCredential(),
)

# The OpenAI client is pre-bound to the agent: every response uses its
# instructions and model automatically.
open_ai_client = project.get_openai_client(agent_name = "CareCompanion-Agent")

# A conversation = server-side message history for THIS exchange
conversation = open_ai_client.conversations.create()
print("CareCompanion is on the line. Type 'quit' to hang up")

while True:
    user_text = input("You: ").strip()

    if user_text.lower() in ("quit", "exit"):
        print("CareCompanion: Take care. Goodbye!")
        break

    response = open_ai_client.responses.create(
        conversation=conversation.id,
        input=user_text,
    )
    print(f"CareCompanion: {response.output_text}")
    

    

