from openai import OpenAI
import os

endpoint=os.environ["AZURE_OPENAI_ENDPOINT"]
deployment_name = "classificar_docs"
api_key=os.environ["AZURE_OPENAI_KEY"]

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

def classificar_documento(texto):
    completion = client.chat.completions.create(
        model=deployment_name,
        messages=[
            {"role": "system", "content": "Você é um classificador de documentos. Classifique o texto recebido como 'Nota Fiscal', 'Ata', 'Contrato' ou 'Outros'."},
            {"role": "user", "content": texto},
        ],
    )
    return completion.choices[0].message.content
