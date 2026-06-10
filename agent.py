# Before running the sample
# pip install azure-ai-projects>=2.0.0
    
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
    
my_endpoint = "https://nathan-drake-2099-resource.services.ai.azure.com/api/projects/Nathan-Drake-2099"
    
project_client = AIProjectClient(
     endpoint=my_endpoint,
     credential=DefaultAzureCredential(),
)
    
my_agent = "computing-historian"
my_version = "1"
    
openai_client = project_client.get_openai_client()
    
# Reference the agent to get responses in a loop until the user types quit
print('Enter a prompt for the agent, or type "quit" to exit.')

while True:
    user_prompt = input('> ').strip()
    if user_prompt.lower() == 'quit':
        print('Exiting.')
        break

    response = openai_client.responses.create(
        input=[{"role": "user", "content": user_prompt}],
        extra_body={"agent_reference": {"name": my_agent, "version": my_version, "type": "agent_reference"}},
    )

    print(f"Response output: {response.output_text}")
    print('')
