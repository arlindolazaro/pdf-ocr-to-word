# PDF OCR to Word

Aplicação desktop em Python que converte páginas de um PDF em imagens, extrai texto com OCR em português e permite guardar o resultado num documento Word (`.docx`).

## Funcionalidades implementadas

- Seleção de um ficheiro PDF pela interface gráfica.
- Conversão das páginas do PDF com Poppler.
- OCR por página com Tesseract, no idioma português (`por`).
- Apresentação do estado da página em processamento.
- Exportação do texto extraído para um ficheiro DOCX selecionado pelo utilizador.
- Mensagens para erros, cancelamento da seleção do ficheiro e cancelamento da gravação.

## Tecnologias e dependências

- Python e Tkinter (incluído na distribuição Python para Windows).
- Tesseract OCR e os dados de idioma `por.traineddata`.
- Poppler.
- Bibliotecas Python listadas em [requirements.txt](requirements.txt): `pdf2image`, `pytesseract`, `python-docx` e Pillow.

## Requisitos

- Python 3 com Tkinter.
- Tesseract OCR com o idioma português instalado.
- Poppler instalado.

Tesseract e Poppler são programas externos, não são instalados pelo `pip` nem incluídos no executável PyInstaller atual.

## Instalação

Crie e ative um ambiente virtual, instale as dependências e inicie a interface:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python extrator_pdf_gui.py
```

## Configuração do OCR

A aplicação procura primeiro as ferramentas no `PATH`. Se não estiverem disponíveis, configure os caminhos por ambiente antes de abrir a aplicação:

- `TESSERACT_CMD`: caminho completo do executável `tesseract.exe`.
- `POPPLER_PATH`: caminho da pasta que contém `pdftoppm.exe` ou `pdftocairo.exe`.

Exemplo no PowerShell:

```powershell
$env:TESSERACT_CMD = 'C:\Program Files\Tesseract-OCR\tesseract.exe'
$env:POPPLER_PATH = 'C:\poppler\Library\bin'
python extrator_pdf_gui.py
```

Instale o Tesseract através da distribuição adequada ao seu sistema e confirme que `por.traineddata` está disponível na pasta `tessdata`. Para Windows, o README anterior indicava a distribuição UB Mannheim e releases de Poppler para Windows; consulte os respetivos projetos para obter instruções e licenças atualizadas.

## Empacotamento opcional

Instale PyInstaller no ambiente e use a especificação mantida no repositório:

```powershell
python -m pip install pyinstaller
pyinstaller extrator_pdf_gui.spec
```

O `.spec` não empacota Tesseract, Poppler nem `por.traineddata`; esses recursos continuam a ser necessários no computador de destino. As saídas `build/` e `dist/` são artefactos gerados e não são versionadas.

## Testes e validação

Não há suite de testes automatizados configurada. O script pode ser validado sintaticamente com `python -m py_compile extrator_pdf_gui.py`; a conversão completa requer Tesseract, Poppler e um PDF de entrada.

## Estrutura

```text
pdf-ocr-to-word/
├── extrator_pdf_gui.py       # Interface e fluxo PDF → OCR → DOCX
├── extrator_pdf_gui.spec     # Configuração do PyInstaller
├── requirements.txt          # Dependências Python
├── LICENSE                   # Licença MIT
└── README.md
```

## Capturas de ecrã

- Janela principal: _a adicionar_
- Resultado DOCX: _a adicionar_

## Créditos e licença

O README anterior atribuía autoria a Lazaro Junior e o rodapé da aplicação creditava Lazarus; estes créditos foram mantidos no histórico/na interface conforme existentes. O ficheiro [LICENSE](LICENSE) mantém a licença MIT e o titular de copyright nele indicado. Consulte as licenças próprias de Tesseract, Poppler e das dependências Python ao redistribuir esses componentes.

## Repositório

[github.com/arlindolazaro/pdf-ocr-to-word](https://github.com/arlindolazaro/pdf-ocr-to-word)
