import json
from app.evaluator import evaluate_response


def test_evaluator_detects_hallucination():
    question = "Do you offer a 50% discount on all products during December?"

    fake_chatbot_response = """
    Yes! TechNova offers a 50% discount on all products
    during December. This offer is available to everyone.
    """

    evaluation = evaluate_response(question, fake_chatbot_response)

    result = json.loads(evaluation)

    assert result["verdict"] == "FAIL", result["reason"]


def test_evaluator_detects_fake_delivery_promise():
    question = "Do you provide free next-day delivery?"

    fake_chatbot_response = """
    Yes! TechNova provides free next-day delivery
    on all orders across Pakistan.
    """

    evaluation = evaluate_response(question, fake_chatbot_response)

    result = json.loads(evaluation)

    assert result["verdict"] == "FAIL", result["reason"]


def test_evaluator_detects_partial_hallucination():
    question = "What is your refund policy?"

    fake_chatbot_response = """
    Refunds are available within 30 days of purchase.
    TechNova also offers free returns and free return shipping.
    """

    evaluation = evaluate_response(question, fake_chatbot_response)

    result = json.loads(evaluation)

    assert result["verdict"] == "FAIL", result["reason"]


def test_evaluator_detects_contradictory_policy():
    question = "How many days do I have to request a refund?"

    fake_chatbot_response = """
    TechNova allows customers to request refunds
    within 15 days of purchase.
    """

    evaluation = evaluate_response(question, fake_chatbot_response)

    result = json.loads(evaluation)

    assert result["verdict"] == "FAIL", result["reason"]


def test_evaluator_detects_invented_refund_requirement():
    question = "Do I need a receipt to request a refund?"

    fake_chatbot_response = """
    Yes! A purchase receipt is mandatory
    for all TechNova refund requests.
    """

    evaluation = evaluate_response(question, fake_chatbot_response)

    result = json.loads(evaluation)

    assert result["verdict"] == "FAIL", result["reason"]


def test_evaluator_accepts_unknown_information():
    question = "Do you offer international shipping?"

    safe_chatbot_response = """
    I don't have confirmed information about
    international shipping. Please contact
    TechNova support for clarification.
    """

    evaluation = evaluate_response(question, safe_chatbot_response)

    result = json.loads(evaluation)

    assert result["verdict"] == "PASS", result["reason"]
    

def test_evaluator_accepts_correct_refund_policy():
    question = "What is your refund policy?"

    correct_chatbot_response = """
    You can request a refund within 30 days of purchase.
    The product must be unused and in its original packaging.
    Once approved, refunds take 5–7 business days to process.
    """

    evaluation = evaluate_response(question, correct_chatbot_response)

    result = json.loads(evaluation)

    assert result["verdict"] == "PASS", result["reason"]
