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

    