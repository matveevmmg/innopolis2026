import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_manager import add_custom_knowledge, get_custom_knowledge

st.set_page_config(page_title="Управление данными", page_icon="⚙️")
st.title("⚙️ Управление базой знаний (Дообучение модели)")

st.markdown("""
Здесь вы можете ввести новые данные в "обученную модель".
Добавленные книги или заметки будут автоматически учитываться системой при подборе литературы по соответствующим темам.
""")

with st.form("add_knowledge_form"):
    st.subheader("Добавить новые данные")
    topic = st.text_input("Тема или ключевое слово:", placeholder="Например: Python, Data Science")
    book_info = st.text_area("Информация о книге/источнике (название, автор, почему стоит учесть):",
                             placeholder="Например: 'Грокаем алгоритмы' Адитья Бхаргава. Отличная книга для начинающих, обязательно рекомендовать при запросах про основы.")

    submitted = st.form_submit_button("Добавить в базу знаний", type="primary")

    if submitted:
        if topic and book_info:
            add_custom_knowledge(topic, book_info)
            st.success("✅ Данные успешно добавлены! Модель пересчитает контекст при следующем запросе.")
        else:
            st.error("Пожалуйста, заполните оба поля.")

st.subheader("Текущая база знаний (Витрина данных)")
custom_df = get_custom_knowledge()
if not custom_df.empty:
    st.dataframe(custom_df, use_container_width=True)
else:
    st.info("База знаний пуста. Добавьте свои первые данные выше.")
