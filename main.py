from pathlib import Path
import shutil

tipos = {
    "Documentos" : ['.pdf', '.txt', '.doc', '.docx', '.xls', '.xlsx'],
    "Imagens" : ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
    "Músicas" : ['.mp3', '.flac', '.wav', '.aac'],
    "Vídeos" : ['.mp4', '.mov','.avi', '.mkv', '.webvm']
}

caminho = input("Qual caminho diretório você quer organizar? (Ex: /home/seu_usuario/Downloads): ")
destino_arquivo = Path(caminho)

if destino_arquivo.is_dir(): #Verifica se o caminho do usuário realmente existe
    home = Path.home()
    
    for arquivo in destino_arquivo.glob('*'):
        if arquivo.is_file():
            ext = arquivo.suffix.lower()

            for pasta, extensoes in tipos.items(): 
                if ext in extensoes:
                    destino_final = home / pasta

                    destino_final.mkdir(exist_ok=True) #Cria a pasta de destino se ela não existir

                    print(f"Movendo {arquivo.name} para {pasta}")
                    shutil.move(str(arquivo), str(destino_final / arquivo.name))
                    break

    print("Organização concluída com sucesso")

else:

    print("Pasta não foi encontrada, tente novamente")