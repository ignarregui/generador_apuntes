from .llm_client import LLMClient
from .temas import detectar_temas


SYSTEM_PROMPT_GENERADOR = """Eres un asistente académico especializado en filosofía. 
Tu tarea es generar resúmenes y esquemas claros y rigurosos del texto proporcionado.
Prioriza la información subrayada (marcada con <subrayado>).
Responde siempre en español."""


USER_PROMPT_GENERADOR = """Genera un resumen y esquema del siguiente texto de filosofía.
El esquema debe incluir:
1. Ideas principales del texto
2. Argumentos clave de los filósofos mencionados
3. Conexiones entre conceptos

Texto:
{texto}

{extra_instructions}"""


def generar_apuntes(
    texto: str,
    llm_client: LLMClient,
    temas_especificos: list[int] = None,
    extra_instructions: str = ""
) -> str:
    """
    Genera apuntes usando el LLM.
    Si temas_especificos contiene números, solo resume esos temas.
    """
    temas = detectar_temas(texto)
    
    if temas_especificos:
        texto_a_procesar = ""
        for num in temas_especificos:
            clave = f"Tema {num}"
            for key, value in temas.items():
                if key.lower().replace(" ", "") == clave.lower():
                    texto_a_procesar += f"\n\n{key}:\n{value}"
                    break
        if not texto_a_procesar:
            texto_a_procesar = texto
    else:
        texto_a_procesar = texto

    user_prompt = USER_PROMPT_GENERADOR.format(
        texto=texto_a_procesar,
        extra_instructions=f"\nInstrucciones extra: {extra_instructions}" if extra_instructions else ""
    )
    
    return llm_client.chat(SYSTEM_PROMPT_GENERADOR, user_prompt)