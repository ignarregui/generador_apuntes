import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class Tema:
    nombre: str
    contenido: str


def detectar_temas(texto: str) -> dict[str, str]:
    """
    Detecta temas en el texto usando Regex.
    Busca patrones como 'Tema 1', 'TEMA 1', 'Tema 1.', 'Tema 1:', etc.
    """
    patron = re.compile(
        r"(?i)\b(Tema\s*\d+|Unidad\s*\d+|Lecc[ió]n\s*\d+|Cap[iú]tulo\s*\d+)\s*[:.\-]?\s*([^\n]+)?",
        re.MULTILINE
    )
    
    temas = {}
    matches = list(patron.finditer(texto))
    
    for i, match in enumerate(matches):
        nombre_tema = match.group(1).strip()
        inicio = match.end()
        
        if i + 1 < len(matches):
            fin = matches[i + 1].start()
        else:
            fin = len(texto)
        
        contenido = texto[inicio:fin].strip()
        temas[nombre_tema] = contenido
    
    return temas


def obtener_tema(texto: str, num_tema: int) -> Optional[str]:
    """Obtiene el contenido de un tema específico."""
    temas = detectar_temas(texto)
    clave = f"Tema {num_tema}"
    for key in temas:
        if key.lower().replace(" ", "") == clave.lower():
            return temas[key]
    return None