import os
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("FOUNDRY_ENDPOINT")
key = os.getenv("FOUNDRY_KEY")
analyzer_id = os.getenv("AUDIO_ANALYZER_ID")

client = ContentUnderstandingClient(endpoint=endpoint, credential=AzureKeyCredential(key=key))

inputs = [
    {"url": "https://<your-host>/samples/voicemail.wav"}
]

poller = client.begin_analyze(analyzer_id=analyzer_id, inputs=inputs)

result = poller.result();

for content in result.contents:
    print(f"Content type: {content.content_type}")
    print(f"Content ID: {content.content_id}")
    print(f"Content text: {content.text}")
    print(f"Content metadata: {content.metadata}")