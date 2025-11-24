import os
from PyPDF2 import PdfReader
from classific import classificar_documento

PASTA_PDFS = "pdfs"

def extrair_texto_pdf(caminho_pdf):
    texto = ""
    with open(caminho_pdf, "rb") as f:
        reader = PdfReader(f)
        for pagina in reader.pages:
            texto += pagina.extract_text() or ""
    return texto

def main():
    for nome_arquivo in os.listdir(PASTA_PDFS):
        if nome_arquivo.lower().endswith(".pdf"):
            caminho = os.path.join(PASTA_PDFS, nome_arquivo)
            print(f"Lendo: {nome_arquivo}")
            texto = extrair_texto_pdf(caminho)
            resultado = classificar_documento(texto)
            print(f"Classificação para {nome_arquivo}: {resultado}")

if __name__ == "__main__":
    main()
