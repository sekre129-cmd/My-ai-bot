# My-ai-bot
import streamlit as st
from openai import OpenAI

st.title("Мой личный ИИ Бот")

# Ввод API-ключа в боковой панели (для безопасности)
with st.sidebar:
    openai_api_key = st.text_input("Введите OpenAI API Key", type="password")

if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "Привет! Чем я могу помочь?"}]

# Отображение истории чата
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# Поле ввода
if prompt := st.chat_input():
    if not openai_api_key:
        st.info("Пожалуйста, введите API-ключ в боковой панели.")
        st.stop()

    client = OpenAI(api_key=openai_api_key)
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # Запрос к нейросети
    response = client.chat.completions.create(model="gpt-3.5-turbo", messages=st.session_state.messages)
    msg = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": msg})
    st.chat_message("assistant").write(msg)
