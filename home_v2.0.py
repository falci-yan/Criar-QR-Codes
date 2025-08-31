import streamlit as st
import time
import qrcode
from PIL import Image
import io
import numpy as np

def headerContent():
    st.write("## GERAR NOVO QR CODE")
    st.divider()

def GerarQRCode(texto, nomeQRCode):
    # Gera a imagem do QR Code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(texto)
    qr.make(fit=True)
    
    # Gera a imagem como PIL Image
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Converte para PIL Image se necessário (garante compatibilidade)
    if hasattr(img, 'convert'):
        img = img.convert('RGB')
    
    # Define nome do arquivo
    nome_arquivo: str = f"{nomeQRCode}.png"
    
    return img, nome_arquivo

def progressBar():
    barra_progresso = st.progress(0, "Preparando para gerar QR Code...")
    
    for percent_complete in range(101):
        time.sleep(0.01)
        if percent_complete < 50:
            barra_progresso.progress(percent_complete, "Processando dados...")
        elif percent_complete < 80:
            barra_progresso.progress(percent_complete, "Gerando QR Code...")
        else:
            barra_progresso.progress(percent_complete, "Finalizando...")
    
    time.sleep(0.1)
    barra_progresso.empty()

def criar_botao_download(img, nome_arquivo):
    # Converte a imagem PIL para bytes
    img_buffer = io.BytesIO()
    img.save(img_buffer, format='PNG')
    img_bytes = img_buffer.getvalue()
    
    # Cria o botão de download
    st.download_button(
        label="📥 Baixar QR Code",
        data=img_bytes,
        file_name=nome_arquivo,
        mime="image/png",
        help="Clique para fazer download da imagem"
    )

def mainContent():
    link = st.text_input("🔗 Link para transformar em QR Code", placeholder="https://exemplo.com")
    nome_arquivo = st.text_input("📝 Nome do arquivo", placeholder="meu_qrcode")
    
    # Inicializa o estado da sessão se não existir
    if 'qr_gerado' not in st.session_state:
        st.session_state.qr_gerado = False
    if 'img_qr' not in st.session_state:
        st.session_state.img_qr = None
    if 'nome_arquivo_qr' not in st.session_state:
        st.session_state.nome_arquivo_qr = None
    
    btnGerar = st.button("🎯 Gerar QR Code", key="btn_gerarNovo", type="primary")
    
    if btnGerar:
        if link and nome_arquivo:
            # Reseta o estado anterior
            st.session_state.qr_gerado = False
            
            # Mostra a barra de progresso
            progressBar()
            
            try:
                # Gera o QR Code
                img_qr, nome_arquivo_completo = GerarQRCode(link, nome_arquivo)
                
                # Armazena no estado da sessão
                st.session_state.img_qr = img_qr
                st.session_state.nome_arquivo_qr = nome_arquivo_completo
                st.session_state.qr_gerado = True
                
                st.success("✅ QR Code gerado com sucesso!")
                
            except Exception as e:
                st.error(f"❌ Erro ao gerar QR Code: {str(e)}")
        else:
            st.warning("⚠️ Por favor, preencha todos os campos!")
    
    # Mostra a imagem e botão de download apenas se o QR foi gerado
    if st.session_state.qr_gerado and st.session_state.img_qr:
        st.divider()
        st.write("### 🎉 Seu QR Code está pronto!")
        
        # Exibe a imagem (convertendo para array numpy para garantir compatibilidade)
        import numpy as np
        img_array = np.array(st.session_state.img_qr)
        st.image(img_array, caption="QR Code Gerado", width=300)
        
        # Botão de download
        criar_botao_download(st.session_state.img_qr, st.session_state.nome_arquivo_qr)

def main():
    st.set_page_config(
        page_title="Gerador de QR Code",
        page_icon="🎯",
        layout="centered"
    )
    
    headerContent()
    mainContent()
    
if __name__ == "__main__":
    main()