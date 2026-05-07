import streamlit as st
from groq import Groq

# Configuração da página para um visual "clean" e profissional
st.set_page_config(page_title="Elegant Chat", page_icon="✨", layout="centered")

# Estilização Customizada (CSS) para o toque "Chique"
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
    }
    .stChatMessage {
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("✨ Llama 3.3 Elegant Chat")
st.caption("Uma interface moderna alimentada pelo Groq")

# Inicializa o cliente Groq (Certifique-se de ter a API Key no ambiente ou substitua aqui)
# É recomendável usar st.secrets para segurança
client = Groq(api_key="...")

# --- LÓGICA DE MEMÓRIA DA SESSÃO ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Exibe as mensagens antigas da sessão na tela
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- CAMPO DE ENTRADA DO USUÁRIO ---
if prompt := st.chat_input("Como posso ajudar hoje?"):
    # Adiciona a mensagem do usuário ao histórico da sessão
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)

    # --- RESPOSTA DO MODELO ---
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # Chamada para o modelo Llama-3.3-70b
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
            ],
            temperature=0.7, # Um pouco mais estável para chat
            max_completion_tokens=1024,
            top_p=1,
            stream=True,
        )

        for chunk in completion:
            content = chunk.choices[0].delta.content or ""
            full_response += content
            message_placeholder.markdown(full_response + "▌")
        
        message_placeholder.markdown(full_response)
    
    # Adiciona a resposta do assistente ao histórico da sessão
    st.session_state.messages.append({"role": "assistant", "content": full_response})