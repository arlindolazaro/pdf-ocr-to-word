import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil
from pathlib import Path

from pdf2image import convert_from_path
import pytesseract
from docx import Document


def localizar_tesseract():
    caminho_configurado = os.getenv("TESSERACT_CMD", "").strip()
    if caminho_configurado:
        caminho = Path(caminho_configurado)
        executavel = str(caminho) if caminho.is_file(
        ) else shutil.which(caminho_configurado)
        if executavel:
            return executavel
        raise FileNotFoundError(
            "Tesseract não encontrado em TESSERACT_CMD. Verifique a configuração."
        )

    executavel = shutil.which("tesseract")
    if not executavel:
        raise FileNotFoundError(
            "Tesseract não encontrado no PATH. Instale-o ou defina TESSERACT_CMD."
        )
    return executavel


def localizar_poppler():
    caminho_configurado = os.getenv("POPPLER_PATH", "").strip()
    if caminho_configurado:
        diretorio = Path(caminho_configurado)
        executaveis = ("pdftoppm", "pdftoppm.exe",
                       "pdftocairo", "pdftocairo.exe")
        if diretorio.is_dir() and any((diretorio / nome).is_file() for nome in executaveis):
            return str(diretorio)
        raise FileNotFoundError(
            "Poppler não encontrado em POPPLER_PATH. Indique a pasta que contém pdftoppm ou pdftocairo."
        )

    if not shutil.which("pdftoppm") and not shutil.which("pdftocairo"):
        raise FileNotFoundError(
            "Poppler não encontrado no PATH. Instale-o ou defina POPPLER_PATH."
        )
    return None


def extrair_texto_pdf():
    ficheiro_pdf = filedialog.askopenfilename(
        filetypes=[("PDF files", "*.pdf")])
    if not ficheiro_pdf:
        return

    try:
        tesseract_path = localizar_tesseract()
        poppler_path = localizar_poppler()
        pytesseract.pytesseract.tesseract_cmd = tesseract_path

        status_label.config(text="Convertendo PDF...")
        root.update()

        imagens = convert_from_path(ficheiro_pdf, poppler_path=poppler_path)

        documento = Document()

        for i, imagem in enumerate(imagens):
            status_label.config(text=f"A processar página {i+1}...")
            root.update()
            texto = pytesseract.image_to_string(
                imagem, lang='por')  # ou 'eng' para inglês
            documento.add_paragraph(f"--- Página {i+1} ---\n")
            documento.add_paragraph(texto)
            documento.add_page_break()

        ficheiro_saida = filedialog.asksaveasfilename(
            defaultextension=".docx", filetypes=[("Word Document", "*.docx")])
        if ficheiro_saida:
            documento.save(ficheiro_saida)
            messagebox.showinfo("Sucesso", "Texto extraído com sucesso!")
        else:
            messagebox.showinfo("Cancelado", "Exportação cancelada.")
        status_label.config(text="")

    except Exception as e:
        messagebox.showerror("Erro", str(e))
        status_label.config(text="Erro ao processar.")


# Interface Gráfica
root = tk.Tk()
root.title("PDF OCR to Word")
root.geometry("600x300")
root.resizable(False, False)

# Configuração de estilo
root.configure(bg="#f0f0f0")
style = {
    "font_title": ("Helvetica", 20, "bold"),
    "font_button": ("Arial", 12, "bold"),
    "font_status": ("Arial", 10),
    "font_footer": ("Arial", 8),
    "bg_button": "#4CAF50",
    "fg_button": "white",
    "pad": 10
}

# Frame principal para organizar o conteúdo
main_frame = tk.Frame(root, bg="#f0f0f0")
main_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)

# Cabeçalho com nome do app
header_frame = tk.Frame(main_frame, bg="#f0f0f0")
header_frame.pack(fill=tk.X, pady=(0, style["pad"]))

app_name = tk.Label(header_frame,
                    text="PDF OCR to Word",
                    font=style["font_title"],
                    bg="#f0f0f0",
                    fg="#333")
app_name.pack()

# Frame do conteúdo central
content_frame = tk.Frame(main_frame, bg="#f0f0f0")
content_frame.pack(expand=True, fill=tk.BOTH)

# Botão de ação
btn_extrair = tk.Button(content_frame,
                        text="Selecionar PDF e Exportar para Word",
                        command=extrair_texto_pdf,
                        bg=style["bg_button"],
                        fg=style["fg_button"],
                        font=style["font_button"],
                        padx=20,
                        pady=10,
                        bd=0,
                        highlightthickness=0,
                        relief=tk.FLAT)
btn_extrair.pack(pady=(20, 10))

# Status
status_label = tk.Label(content_frame,
                        text="",
                        fg="#666",
                        font=style["font_status"],
                        bg="#f0f0f0")
status_label.pack()

# Rodapé
footer_frame = tk.Frame(main_frame, bg="#f0f0f0")
footer_frame.pack(fill=tk.X, pady=(style["pad"], 0))

footer_text = tk.Label(footer_frame,
                       text="© 2025 PDF OCR to Word by Lazarus",
                       font=style["font_footer"],
                       bg="#f0f0f0",
                       fg="#999")
footer_text.pack()

root.mainloop()
