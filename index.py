import requests
import time
import os
url_img='https://i1.sndcdn.com/artworks-000349407444-0ssiex-t500x500.jpg'
nome_arquivo='download.jpg'
caminho_desktop=os.path.join(os.path.expanduser('~'),"Desktop")
caminho_completo=os.path.join(caminho_desktop,nome_arquivo)
resposta=requests.get(url_img)
if resposta.status_code==200:
    with open(caminho_completo,'wb') as f:
        f.write(resposta.content)
        print(f'imagem salva com sucesso em {caminho_completo}')
else:
    print('error ao baixar a imagem')
