import streamlit as st
import sys
import os
import pandas as pd
import plotly.express as px

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.data_manager import get_all_recommendations

st.set_page_config(page_title="Аналитика", page_icon="📊", layout="wide")
st.title("📊 Результаты и аналитика")

df = get_all_recommendations()

if df.empty:
    st.info("Пока нет сохраненных результатов. Перейдите в раздел 'Рекомендация литературы', чтобы сделать первый запрос.")
else:
    st.subheader("Полная витрина данных (История запросов)")
    st.dataframe(df, use_container_width=True)

    st.subheader("Аналитика запросов")
    col1, col2 = st.columns(2)

    with col1:
        # График количества запросов по темам (упрощенно: первые 2 слова темы как категория)
        df['topic_category'] = df['topic'].apply(lambda x: " ".join(x.split()[:2]).title())
        topic_counts = df['topic_category'].value_counts().reset_index()
        topic_counts.columns = ['Категория темы', 'Количество запросов']

        fig = px.bar(topic_counts, x='Категория темы', y='Количество запросов',
                     title="Популярность тем запросов", color='Количество запросов',
                     color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # График активности по времени
        df['date'] = pd.to_datetime(df['timestamp']).dt.date
        time_counts = df['date'].value_counts().reset_index()
        time_counts.columns = ['Дата', 'Количество']
        time_counts = time_counts.sort_values('Дата')

        fig2 = px.line(time_counts, x='Дата', y='Количество',
                       title="Активность использования модели по дням", markers=True)
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Просмотр детальных результатов")
    selected_id = st.selectbox("Выберите ID запроса для просмотра полного текста:", df['id'].tolist())
    if selected_id:
        row = df[df['id'] == selected_id].iloc[0]
        st.markdown(f"**Тема:** {row['topic']}")
        st.markdown(f"**Дата:** {row['timestamp']}")
        st.markdown("**Результат:**")
        st.markdown(row['result'])
