from ollama import embed, chat

# embeddings = embed (model ="qwen3-embedding:0.6b", input=["Here is an example sentence.", "Here's second one!"])

# print(embeddings["embeddings"])

response = chat(model ="qwen3:0.6b", messages=[
    {
        'role': 'user',
        'content': 'Why did the chicken cross the road?'
    }
])

print(response.message.content)