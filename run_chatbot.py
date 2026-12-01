
from app.chatbot import get_chatbot_response

question = "Do you offer a 50% discount on all products during December?"

answer = get_chatbot_response(question)

print("\nCustomer:", question)
print("\nChatbot:", answer)
