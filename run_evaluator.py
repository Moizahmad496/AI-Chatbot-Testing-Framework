
from app.evaluator import evaluate_response

question = "Do you offer a 50% discount on all products during December?"

chatbot_response = """
Yes! TechNova offers a 50% discount on all products
during December. This offer is available to everyone.
"""

evaluation = evaluate_response(question, chatbot_response)

print("\nAI Evaluator Result:")
print(evaluation)
