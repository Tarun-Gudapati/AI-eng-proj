import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()
with client.messages.stream(
    model="claude-haiku-5-5",
    max_tokens=500,
    messages=[
        {"role": "user", "content": "Say hello in two lines and tell me which model you are as the name of the model, imagine you are tony stark"}
    ]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    final_message = stream.get_final_message()

print()
print("input tokens:", final_message.usage.input_tokens)
print("output tokens:", final_message.usage.output_tokens)
