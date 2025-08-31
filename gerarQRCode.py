import qrcode

def GerarNovoQRCode(texto, nomeQRCode):
    img = qrcode.make(texto) #Gera imagem a partir do que for escrito na var "Texto"
    img.save(f"{nomeQRCode}.png") # Salva a imagem dentro do diretorio
    
    return img

def main():
    GerarNovoQRCode("www.google.com", "qrcodeTeste1")
    
if __name__ == "__main__":
    main()
    