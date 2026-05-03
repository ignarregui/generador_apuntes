import fitz
from dataclasses import dataclass
from typing import Optional


@dataclass
class ExtraerResultado:
    texto_plano: str
    texto_con_subrayados: str
    num_subrayados: int


def extraer_texto_y_subrayados(pdf_path: str) -> ExtraerResultado:
    """
    Extrae texto del PDF y marca los subrayados con etiquetas <subrayado>.
    """
    doc = fitz.open(pdf_path)
    texto_plano = []
    texto_con_subrayados = []
    num_subrayados = 0

    for page_num, page in enumerate(doc):
        texto_plano.append(page.get_text())
        
        palabras = {tuple(w[:4]): w[4] for w in page.get_text("words")}
        
        highlighted_text = ""
        last_pos = None
        
        for annot in page.annots():
            if annot.type[0] == 8:
                rect = annot.rect
                highlight_words = []
                
                for (x0, y0, x1, y1), word in palabras.items():
                    if rect.contains(fitz.Point(x0, y0)) and rect.contains(fitz.Point(x1, y1)):
                        highlight_words.append(word)
                    elif rect.intersects(fitz.Rect(x0, y0, x1, y1)):
                        highlight_words.append(word)
                
                if highlight_words:
                    highlighted_text += " <subrayado>" + " ".join(highlight_words) + "</subrayado>"
                    num_subrayados += 1
        
        page_text = page.get_text()
        if highlighted_text:
            parts = page_text.split("\n")
            result_parts = []
            for part in parts:
                result_parts.append(part)
            highlighted_text = page_text + highlighted_text
        else:
            highlighted_text = page_text
            
        texto_con_subrayados.append(highlighted_text)

    doc.close()
    
    return ExtraerResultado(
        texto_plano="\n\n".join(texto_plano),
        texto_con_subrayados="\n\n".join(texto_con_subrayados),
        num_subrayados=num_subrayados
    )


def extraer_texto(pdf_path: str) -> str:
    """Extrae solo texto plano del PDF."""
    doc = fitz.open(pdf_path)
    texto = "\n".join(page.get_text() for page in doc)
    doc.close()
    return texto