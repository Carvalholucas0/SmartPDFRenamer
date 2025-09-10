import os
import requests
from pdf2image import convert_from_path
from PIL import Image
import shutil
import re

PASTA_ENTRADA = "entrada"
PASTA_SAIDA = "renomeados"
PASTA_TEMP = "temp"
os.makedirs(PASTA_SAIDA, exist_ok=True)
os.makedirs(PASTA_TEMP, exist_ok=True)

OCR_API_URL = "https://api.ocr.space/parse/image"
OCR_API_KEY = "key"  

def extrair_texto_ocr(imagem):
    temp_image_path = os.path.join(PASTA_TEMP, "temp.jpg")
    buffered = imagem.convert("RGB")
    buffered.save(temp_image_path, format="JPEG")

    with open(temp_image_path, "rb") as f:
        response = requests.post(
            OCR_API_URL,
            files={"file": f},
            data={"apikey": OCR_API_KEY, "language": "por"},
            verify=False
        )
    os.remove(temp_image_path)
    resultado = response.json()
    return resultado["ParsedResults"][0]["ParsedText"]

def gerar_nome(texto):
    nome_match = re.search(r"Usuário[:\s]+([A-Za-zÀ-ÿ\s]+)", texto, re.IGNORECASE)
    id_match = re.search(r"Registro[:\s]+([A-Z0-9]+)", texto, re.IGNORECASE)
    
    if nome_match and id_match:
        nome = nome_match.group(1).strip()
        registro = id_match.group(1).strip()
        
        nome_match = re.search(r"Usuário[:\s]+([A-Za-zÀ-ÿ\s]+?)(?:\n|\r|TERMO|Marca|Registro|$)", texto, re.IGNORECASE)
       
        id_match = re.search(r"Registro[:\s]+([A-Z0-9]{5,15})\b", texto, re.IGNORECASE)
        if nome_match and id_match:
            nome = nome_match.group(1).strip()
            registro = id_match.group(1).strip()
            nome_registro = f"{nome} {registro}"
    
    nome_registro = re.sub(r'[<>:"/\\|?*]', '', nome_registro)
    
    nome_registro = nome_registro.strip(' .')
    
    nome_registro = re.sub(r'\s+', ' ', nome_registro)
    
    nome_registro = nome_registro[:100]
    return nome_registro
    return "dados_nao_encontrados"

def processar_pdf(caminho_pdf):
    imagens = convert_from_path(caminho_pdf, dpi=200, poppler_path="poppler/Library/bin/")
    texto_total = ""
    for imagem in imagens:
        texto_total += extrair_texto_ocr(imagem)

    novo_nome = gerar_nome(texto_total)
    novo_caminho = os.path.join(PASTA_SAIDA, f"{novo_nome}.pdf")
    shutil.copy2(caminho_pdf, novo_caminho)
    print(f"✅ {os.path.basename(caminho_pdf)} → {novo_nome}.pdf")

for arquivo in os.listdir(PASTA_ENTRADA):
    if arquivo.lower().endswith(".pdf"):
        caminho = os.path.join(PASTA_ENTRADA, arquivo)
        try:
            processar_pdf(caminho)
        except Exception as e:
            print(f"❌ Erro com {arquivo}: {e}")