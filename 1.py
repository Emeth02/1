import gradio as gr import ollama
with open ('mark.csv', 'r', encoding = 'utf-8')as f:
travel
data_string = f.read ()
SYSTEM_PROMPT = f™"
You are a helpful AI travel assistant.
You must give movie recommendations based based on the following data.
When you recommend a movie, explain why based on the data.
You can use external knowledge if it is relevant to the content asked. If the answer is not related this data, say "I'm sorry, I don't have that information." (travel _data string)".»
def travel_chat (message, history) :
messages = [{'role': 'system', 'content': SYSTEM_PROMPT), ('role': 'user', 'content': message}]
response = ollama. chat (model = 'qwen2.5:0.5b', messages = messages)
return response ['message'] ['content' ]
print("Launching AI tavel assistant")
gr. ChatInterface(fn=travel_chat, title="students mark list"). launch()