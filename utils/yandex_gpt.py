import requests
import os
import json
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

def get_yandex_gpt_response(topic: str, custom_context: str = "") -> str:
    api_key = os.getenv("YC_API_KEY")
    folder_id = os.getenv("YC_FOLDER_ID")

    if not api_key or not folder_id:
        return "Ошибка: Не указаны YC_API_KEY или YC_FOLDER_ID в переменных окружения."

    url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"

    headers = {
        "Authorization": f"Api-Key {api_key}",
        "Content-Type": "application/json"
    }

    system_prompt = "Ты эксперт по подбору учебной и научной литературы. Подбери 3-5 релевантных книг по заданной теме. Для каждой укажи: Название, Автор, Год издания, Краткое описание (почему эта книга полезна). Форматируй ответ в виде четкого маркированного списка."

    if custom_context:
        system_prompt += f"\n\nДОПОЛНИТЕЛЬНЫЙ КОНТЕКСТ (учти эти данные при рекомендации): {custom_context}"

    payload = {
        "modelUri": f"gpt://{folder_id}/yandexgpt/latest",
        "completionOptions": {
            "stream": False,
            "temperature": 0.6,
            "maxTokens": "1500"
        },
        "messages": [
            {"role": "system", "text": system_prompt},
            {"role": "user", "text": f"Подбери литературу по теме: {topic}"}
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()
        return result["result"]["alternatives"][0]["message"]["text"]
    except requests.exceptions.RequestException as e:
        return f"Ошибка при обращении к Yandex GPT: {str(e)}"
    except KeyError:
        return "Ошибка парсинга ответа от Yandex GPT. Проверьте формат ответа."
