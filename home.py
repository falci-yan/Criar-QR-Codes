from qrcode.image.pil import PilImage
import streamlit as st
import time
import qrcode
import PIL
from streamlit.elements.lib.image_utils import PILImage

def headerContent():
    st.write("## GERAR NOVO QR CODE")
    
    st.divider()

def GerarQRCode(texto, nomeQRCode):
    img = qrcode.make(texto) #Gera imagem a partir do que for escrito na var "Texto"
    img.save(f"{nomeQRCode}.png") # Salva a imagem dentro do diretorio
    
    img_QRCode = st.image(img)
    
    return img_QRCode

def progressBar():
    barra_progresso = st.progress(0, "Gerar novo QR Code")
    
    for percent_complete in range(100):
        time.sleep(0.05)
        barra_progresso.progress(percent_complete, "Aguarde. Gerando...")
    
    time.sleep(0.05)
    barra_progresso.empty()

def mainContent():
    link: str = st.text_input("Link para transformar em QR Code")
    nomeArquivo : str = st.text_input("Nome do arquivo") 
    
    btnGerar = st.button("Gerar", key="btn_gerarNovo", on_click=GerarQRCode(link, nomeArquivo))
    
    if btnGerar:
       progressBar()
       
       
    
def main():
    headerContent()
    
    mainContent()
    
if __name__ == "__main__":
    main()