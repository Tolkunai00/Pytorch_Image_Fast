import streamlit as st
import requests

st.title("MNIST Project")
api_url = 'http://127.0.0.1:8000/predict'
st.header('Загрузить изоброжение с цифрой')
file = st.file_uploader("Выберите изображение", type=["png","jpg","jpeg"])

if file is not None:
    st.image(file, caption="Загруженное изображение", width=150)
    if st.button("Проверка"):
        try:
            files = {"file": file}
            response = requests.post(api_url, files=files, timeout=10)
            if response.status_code == 200:
                result = response.json()
                st.success("Результат:")
                st.json(result)
            else:
                st.error(f"Ошибка: {response.status_code}")
        except requests.exceptions.RequestException:
            st.error("Не удалось подключиться к API")