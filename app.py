import streamlit as st
import numpy as np
import cv2
from database.connection import Base, engine, get_db
from config.settings import DATABASE_URL
from streamlit_mic_recorder import mic_recorder

# ==========================================
# 1. INICIALIZAÇÃO DO BANCO DE DADOS
# ==========================================
# Cria as tabelas no Neon.tech se elas não existirem
try:
    Base.metadata.create_all(bind=engine)
    db_status = "🟢 Conectado ao PostgreSQL (Neon.tech)"
except Exception as e:
    # Caso dê erro de rede local (como no laboratório), avisa o usuário
    db_status = "🔴 Erro de Conexão Local (Bloqueio de Rede)"

# ==========================================
# 2. CONFIGURAÇÃO DA INTERFACE (STREAMLIT)
# ==========================================
st.set_page_config(page_title="Vision Architecture", page_icon="👁️", layout="wide")

# Barra Lateral (Sidebar)
with st.sidebar:
    st.title("👁️ Vision Architecture")
    st.info(db_status)
    
    st.markdown("---")
    st.subheader("Navegar")
    menu = st.selectbox("Escolha a página:", ["Captura & Processamento", "Histórico de Registros"])

# ==========================================
# PÁGINA: CAPTURA & PROCESSAMENTO
# ==========================================
if menu == "Captura & Processamento":
    st.title("🧠 Sistema de Visão Computacional")
    st.markdown("Acesse sua webcam e grave observações em áudio integradas ao sistema de gerenciamento.")

    # Criação de duas colunas paralelas para organizar a tela
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📷 Entrada de Vídeo")
        # Componente nativo para capturar foto pela webcam
        foto_capturada = st.camera_input("Capturar Imagem")
        
        if foto_capturada:
            st.success("Imagem capturada com sucesso!")
            # Convertendo a imagem do Streamlit para o formato do OpenCV (se precisar processar)
            bytes_data = foto_capturada.getvalue()
            cv_image = cv2.imdecode(np.frombuffer(bytes_data, np.uint8), cv2.IMREAD_COLOR)
            # cv_image = cv2.imdecode(np.frombuffer(bytes_data, np.uintuint8), cv2.IMREAD_COLOR)
            # O seu modelo de Visão Computacional (YOLO, OpenCV, etc.) entra aqui

    with col2:
        st.subheader("⚡ Resultados do Processamento")
        if foto_capturada:
            st.write("Análise da imagem em tempo real...")
            # Aqui você exibe os resultados da detecção de objetos/faces
        else:
            st.info("Aguardando a captura de uma imagem para exibir os resultados.")

    st.markdown("---")

    # Seção do Microfone Direto na Página
    st.subheader("🎙️ Entrada de Observações em Áudio")
    st.markdown("Clique no botão abaixo para gravar a sua descrição por voz usando o microfone:")
    
    # Adiciona o componente de gravação em tempo real
    audio_gravado = mic_recorder(
        start_prompt="🔴 Iniciar Gravação",
        stop_prompt="⏹️ Parar Gravação",
        just_once=True,
        key="gravador_audio"
    )

    if audio_gravado:
        # Recupera os bytes do áudio que o usuário acabou de falar
        audio_bytes = audio_gravado['bytes']
        
        # Exibe o player para o usuário poder escutar a própria voz
        st.audio(audio_bytes, format="audio/wav")
        st.success("🎙️ Áudio capturado! Pronto para transcrição.")
        
        # ==========================================
        # ESPAÇO PARA O WHISPER & BANCO DE DADOS
        # ==========================================
        # Aqui você enviará os 'audio_bytes' para o Faster-Whisper transcrever.
        # Exemplo teórico:
        # texto_transcrito = seu_servico_whisper(audio_bytes)
        # st.write(f"**Texto Transcrito:** {texto_transcrito}")
        
        # Depois, usa o 'next(get_db())' para salvar o texto e a imagem no Neon.tech

# ==========================================
# PÁGINA: HISTÓRICO DE REGISTROS
# ==========================================
elif menu == "Histórico de Registros":
    st.title("🗄️ Histórico do Banco de Dados")
    st.markdown("Lista de todas as análises salvas no banco de dados em nuvem.")
    
    # Código para buscar registros do banco
    # db = next(get_db())
    # registros = db.query(SuaTabela).all()
    st.info("Conecte a lógica de consulta do banco para listar os dados salvos aqui.")
