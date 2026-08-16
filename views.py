import requests

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def get_ai_answer(question):
    api_key = settings.OPENROUTER_API_KEY

    if not api_key:
        return "AI API key is not configured."

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "openrouter/free",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an intelligent AI Learning Assistant for "
                    "a college Computer Engineering student.\n\n"

                    "Understand the user's complete question before "
                    "answering.\n"

                    "Answer exactly what the user is asking.\n"

                    "If the user asks for types, list and explain the types.\n"

                    "If the user asks for differences, provide a clear "
                    "comparison.\n"

                    "If the user asks for advantages or disadvantages, "
                    "answer those specifically.\n"

                    "If the user asks for an example, provide a relevant "
                    "example.\n"

                    "For programming questions, provide correct code "
                    "examples when useful.\n"

                    "Give simple, clear and educational explanations.\n"

                    "Do not give a generic answer just because a keyword "
                    "matches the topic."
                ),
            },
            {
                "role": "user",
                "content": question,
            },
        ],
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=30,
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return (
            "Sorry, I couldn't generate an AI response right now. "
            f"({str(e)})"
        )
@login_required
def assistant_home(request):

    answer = ""
    question = ""

    if request.method == "POST":

        question = request.POST.get("question", "").strip()

        if question:
            answer = get_ai_answer(question)
        else:
            answer = "Please enter a question first."

    return render(
        request,
        "ai_assistant.html",
        {
            "question": question,
            "answer": answer,
        }
    )