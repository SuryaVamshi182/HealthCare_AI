import os

from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

# 1. Connect to the foundry project ( auth comes from `az login `)
project = AIProjectClient(
    endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential = DefaultAzureCredential(),
)

# 2. Get an OpenAI-compatible client that routes through the project
openai_client = project.get_openai_client()

# 3. Ask the model a question (one stateless "response")
print("About to call Foundry...", flush=True)
response = openai_client.responses.create(
    model=os.environ["FOUNDRY_MODEL_DEPLOYMENT_NAME"],
    input="In two sentences, explain what a hospital care coordinator does?"
)
print("Response text:", repr(response.output_text), flush=True)

print(response.output_text)
