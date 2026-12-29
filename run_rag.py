from sys import argv
from prepare_content import search_by_query
from ollama import chat

query = "Is Portugal a member of the United Nations?"
if len(argv) > 1:
    query = argv[1]
else:
    print("No query provided. Using default query: '{}'".format(query))

context = search_by_query(query)

prompt = f"<|content_start>{context} \
<|content_end> {query}"

# print(f"Prompt: {prompt}")

response = chat(model='rag-qwen3-0.6b', messages=[
  {
    'role': 'user',
    'content': prompt,
  },
])

print(response.message.content)