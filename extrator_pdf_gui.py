import tkinter as tk
from tkinter import filedialog, messagebox
from pdf2image import convert_from_path
import pytesseract
from docx import Document

# Caminhos no Windows – ALTERA conforme tua máquina
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
POPLER_PATH = r"C:\poppler\Library\bin"

pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def extrair_texto_pdf():
    ficheiro_pdf = filedialog.askopenfilename(
        filetypes=[("PDF files", "*.pdf")])
    if not ficheiro_pdf:
        return

    try:
        status_label.config(text="Convertendo PDF...")
        root.update()

        imagens = convert_from_path(ficheiro_pdf, poppler_path=POPLER_PATH)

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
root.title("Alazar UnPDF v1.0")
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
                    text="PDF to DOCX Converter",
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
                       text="© 2025 Alazar UnPDF by Lazarus",
                       font=style["font_footer"],
                       bg="#f0f0f0",
                       fg="#999")
footer_text.pack()

root.mainloop()
