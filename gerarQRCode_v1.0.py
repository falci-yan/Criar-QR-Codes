import qrcode

def GerarNovoQRCode():
    texto: str = input("Link para transformar em QR Code: \n") # Pega o texto desejado.
    
    img = qrcode.make(texto) #Gera imagem a partir do que for escrito na var "Texto"
    
    nomeQRCode: str = input("Nomeie o arquivo: \n")
    
    img.save(f"{nomeQRCode}.png") # Salva a imagem dentro do diretorio

def main():
    GerarNovoQRCode()
    
    
if __name__ == "__main__":
    main()