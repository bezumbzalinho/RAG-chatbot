from ollama import embed, chat

# embeddings = embed (model ="custom_qwen3", input=["Here is an example sentence.", "Here's second one!"])

# print(len(embeddings["embeddings"]))

response = chat(model ="custom_qwen3", messages=[
    {
        'role': 'user',
        'content': 'Why did the chicken cross the road?'
    }
])

print(response.message.content)