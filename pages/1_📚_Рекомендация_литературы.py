import streamlit as st
import sys
import os

# Добавляем корневую папку в путь для импорта utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.yandex_gpt import get_yandex_gpt_response
from utils.data_manager import save_recommendation, get_knowledge_context

st.set_page_config(page_title="Рекомендация", page_icon="📚")
st.title("📚 Подбор литературы по теме")

topic = st.text_input("Введите тему для подбора литературы:", placeholder="Например: Машинное обучение, Квантовая физика, История Древнего Рима")

if st.button("Подобрать литературу", type="primary"):
    if not topic.strip():
        st.warning("Пожалуйста, введите тему.")
    else:
        with st.spinner("ИИ анализирует запрос и подбирает литературу..."):
            custom_context = get_knowledge_context(topic)
            result = get_yandex_gpt_response(topic, custom_context)

            if "Ошибка" in result:
                st.error(result)
            else:
                st.success("Рекомендации успешно сформированы!")
                st.markdown(result)

                # Сохраняем в историю
                save_recommendation(topic, result)
                st.success("💾 Результат сохранен в истории и аналитике.")
