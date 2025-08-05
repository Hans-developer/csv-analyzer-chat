import streamlit as st 
import pandas as pd 
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_groq import ChatGroq

st.set_page_config("CSV analyzer Chat")
st.title(":green[CSV analyzer Chat] 🗃️")

tabs = st.tabs(["**:orange[Modo de uso]**", "**:orange[Desarrollado por]**", "**:orange[apoyame]** ✌️"])

with tabs[0]:
    st.write("1. Carga el archivo CSV")
    st.write("2. Selecciona la pregunta a realizar")
    st.write("3. puedes preguntar por cantidades o pide los datos para que devuelva una tabla")
    st.write("4. Haz clic en el botón para enviar tu pregunta para obtener los resultados")


with tabs[1]:
    st.write("Desarrollado por: Hans Saldias - Desarrollador")
    st.write("Ayudar es la idea!")

with tabs[2]:
    st.write("Si te gustó el proyecto, puedes ayudarme con una pequeña donación :")
    st.write("Dale like a la estrellita ..Gracias 🙌")


model = ChatGroq(
    model="llama3-70b-8192",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    api_key=st.secrets["groq"]["API_KEY"],
)

if "message" not in st.session_state:
    st.session_state.message = []

def reloadChat():
    st.session_state.message = []

file = st.file_uploader("**:orange[Sube un archivo CSV]**", type=['csv'], on_change=reloadChat)
if file is not None:
    df = pd.read_csv(file)
    agent = create_pandas_dataframe_agent(model, df, allow_dangerous_code=True)
if prompt := st.chat_input("Pregunta"):
    st.session_state.message = []
    prompt_final = f"Eres un experto de datos, todas tus respuestas son en idioma español con la siguiente pregunta . {prompt} y cuando pida mas de un registro damelo en tablas o listas de markdown"
    with st.chat_message('user'):
        st.markdown(prompt)
        st.session_state.message.append({'role':'user', 'content':prompt_final})
    with st.spinner("validando datos..."):
        response = agent.run(st.session_state.message)
    with st.chat_message('assistant'):
        st.markdown(response)
    
    st.session_state.message.append({'role':'assistant', 'content':response})