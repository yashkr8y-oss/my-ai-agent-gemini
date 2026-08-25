from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-5.6-luna",
    input="Hello! Tell me in one sentence what an AI agent is."
)

print(response.output_text)