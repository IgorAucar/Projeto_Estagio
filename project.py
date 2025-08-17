import yt_dlp
from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive
import os

#  Baixar vídeo do YouTube
def baixar_video(link):
    ydl_opts = {
        'format': 'best',  
        'outtmpl': '%(title)s.%(ext)s'  
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(link, download=True)
        arquivo = ydl.prepare_filename(info)
        print(f" Vídeo que foi baixado: {arquivo}")
        return arquivo

# Autenticar no Google Drive
def autenticar_drive():
    gauth = GoogleAuth()
    gauth.LocalWebserverAuth()  
    drive = GoogleDrive(gauth)
    return drive

# Enviar para o Google Drive
def enviar_para_drive(drive, arquivo):
    video = drive.CreateFile({'title': os.path.basename(arquivo)})
    video.SetContentFile(arquivo)
    video.Upload()
    video.InsertPermission({
        'type': 'anyone',
        'value': 'anyone',
        'role': 'reader'
    })
    print(" Video Baixado")
    return f"https://drive.google.com/file/d/{video['id']}/view?usp=sharing"


if __name__ == "__main__":
    link = input("Digite o link do vídeo do YouTube: ")
    arquivo = baixar_video(link)
    drive = autenticar_drive()
    link_drive = enviar_para_drive(drive, arquivo)
    print(f" Link no Google Drive: {link_drive}")
