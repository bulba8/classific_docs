# Classificador de Documentos com Agente Azure Foundry

## Visão Geral

Este projeto automatiza a **classificação de documentos** utilizando um **agente do Azure Foundry**. Ele lê arquivos PDF de uma pasta específica, extrai o texto e envia para o agente para classificação. Os resultados podem ser usados para organizar, processar ou analisar documentos de forma automatizada.

---

## Funcionalidades

* Escaneia uma pasta em busca de arquivos PDF.
* Extrai texto dos PDFs.
* Envia o texto para um agente do Azure Foundry para classificação.
* Exibe os resultados da classificação para cada documento.

---

## Requisitos

* Python 3.9+
* Conta no [Azure Foundry](https://azure.microsoft.com/pt-br/services/ai-services/) e chave de API
* Pacotes Python necessários:

  ```bash
  pip install azure-ai-foundry PyPDF2 python-dotenv openai
  ```

---

## Configuração

1. Clone o repositório:

   ```bash
   git clone https://github.com/bulba8/classific_docs
   cd classific_docs
   ```
2. Configure suas credenciais do Azure Foundry em um arquivo `.env` ou como variáveis de ambiente:

   ```env
   AZURE_FOUNDARY_API_KEY=sua_chave_aqui
   AZURE_FOUNDARY_API_URL=url_do_agente_aqui
   ```
3. Coloque seus arquivos PDF na pasta `PFDS`.

---

## Como Usar

Execute o script para classificar todos os PDFs da pasta:

```bash
python get_files.py
```

O script fará:

1. Leitura de cada PDF.
2. Extração do texto.
3. Envio do texto para o agente do Azure Foundry.
4. Impressão ou registro do resultado da classificação.

---

## Exemplo de Saída

```
Classificação para fatura_2025.pdf: Nota Fiscal

Classificação para contrato_abc.pdf: Contrato
```

---

## Estrutura do Projeto

```
classific_docs/
│
├─ print_execucao/     # Pasta contendo print de execucao
├─ PFDS/               # Pasta contendo os arquivos PDF
├─ get_files.py # Script principal
├─ classific.py          # Scrip do agente
├─ requirements.txt          # Dependências Python
└─ README.md
```

---

## Observações

* Certifique-se de que seu agente Azure está treinado para os tipos de documentos que você deseja classificar.
* A extração de texto de PDFs pode não ser perfeita em documentos escaneados; considere usar OCR se necessário.