░█▀█░█▀▄░█▀▀░█▀█░█▀▀░█░█░█▀▀░█▀▄
░█▀█░█░█░█▀▀░█░█░█░░░█░█░█▀▀░█▀▄
░▀░▀░▀▀░░▀▀▀░▀▀▀░▀▀▀░▀▀▀░▀▀▀░▀░▀

💻 EXTRATOR DE TEXTO DE PDF ESCANEADO - OCR
===========================================

📌 Descrição:
-------------
Este é um aplicativo simples que permite extrair texto de documentos PDF escaneados (imagens) usando OCR (Reconhecimento Óptico de Caracteres).
O texto extraído é exportado para um ficheiro Microsoft Word (.docx).

🧠 Objetivo: facilitar tarefas pessoais e académicas, evitando o uso de ferramentas pagas.

🛠️ Funcionalidades:
--------------------
✔ Interface gráfica amigável (Tkinter)
✔ Seleção de ficheiro PDF escaneado
✔ Extração de texto com Tesseract OCR
✔ Exportação do texto para Word (.docx)
✔ Suporte ao idioma português 🇵🇹

📦 Requisitos:
--------------
✔ Python 3.x instalado
✔ Tesseract OCR instalado
✔ Poppler for Windows instalado
✔ Bibliotecas Python:

   ▪ pytesseract  
   ▪ pdf2image  
   ▪ python-docx  
   ▪ tkinter (já incluído no Python)

📥 Instalação dos pacotes:
---------------------------
No terminal ou PowerShell:

pip install pytesseract pdf2image python-docx

⚙️ Instalação do Tesseract OCR:
-------------------------------
1. Baixa o Tesseract:
   https://github.com/UB-Mannheim/tesseract/wiki

2. Instala e anota o caminho:
   Ex: C:\Program Files\Tesseract-OCR\tesseract.exe

3. Baixa o idioma português (por.traineddata):
   https://github.com/tesseract-ocr/tessdata/raw/main/por.traineddata

4. Copia o ficheiro para:
   C:\Program Files\Tesseract-OCR\tessdata

🧰 Instalação do Poppler (Windows):
-----------------------------------
1. Baixa: https://github.com/oschwartz10612/poppler-windows/releases
2. Extrai para: C:\poppler
3. Usa no script: C:\poppler\Library\bin

🚀 Como usar:
-------------
1. Executa o script: extrator_pdf_gui.py
2. Seleciona o ficheiro PDF escaneado
3. Escolhe onde guardar o Word (.docx)
4. O texto é extraído com sucesso 🎉

📦 Empacotar como EXE (opcional):
---------------------------------
1. Instala o PyInstaller:
   pip install pyinstaller

2. Gera o executável:
   pyinstaller --noconsole --onefile extrator_pdf_gui.py

3. Vai encontrar o `.exe` em: /dist

👨‍💻 Autor:
-----------
🧑‍💻 Lazaro Junior  
📌 Projeto pessoal feito com foco em produtividade, estudo de OCR e automação

📊 Status:
----------
✅ Projeto funcional  
🚧 Melhorias futuras: barra de progresso, ícone personalizado, multi-idiomas

═══════════════════════════════════════
🌟 Obrigado por usar! Boas extrações 🌟
═══════════════════════════════════════
# extract-text-pdf
App simples em Python com OCR para extrair texto de PDFs escaneados e exportar para Word (.docx). Ideal para evitar ferramentas pagas e ganhar tempo com documentos digitalizados.
