from typing import Optional


def generar_markdown(
    titulo: str,
    resumen: str,
    esquema_mermaid: Optional[str] = None,
    temas: dict[str, str] = None
) -> str:
    """
    Genera un documento Markdown con el resumen y esquema Mermaid opcional.
    """
    md = f"# {titulo}\n\n"
    
    md += "## Resumen\n\n"
    md += f"{resumen}\n\n"
    
    if esquema_mermaid:
        md += "## Esquema Conceptual\n\n"
        md += f"```mermaid\n{esquema_mermaid}\n```\n\n"
    
    if temas:
        md += "## Resumen por Temas\n\n"
        for nombre, contenido in temas.items():
            md += f"### {nombre}\n\n{contenido}\n\n"
    
    return md


def extraer_esquema_mermaid(resumen: str, llm_client) -> str:
    """Usa el LLM para generar un diagrama Mermaid desde el resumen."""
    prompt = f"""Del siguiente resumen filosófico, genera un diagrama de flujo en sintaxis Mermaid.
Solo devuelve el código Mermaid, sin explicaciones.

Resumen:
{resumen}"""
    
    return llm_client.chat_simple(prompt)