from .llm_client import LLMClient


SYSTEM_PROMPT_REVISOR = """Eres un revisor académico especializado en filosofía.
Tu tarea es аудита (revisar y criticar) resúmenes o esquemas para asegurar que:
1. No contienen alucinaciones (conceptos.no presentes en el texto original)
2. Son coherentes con el texto fuente
3. Los filósofos y conceptos mencionados son correctos
4. La información subrayada está correctamente priorizada

Responde en español. Si encuentras errores, indícalos claramente."""


USER_PROMPT_REVISOR = """Revisa el siguiente esquema/resumen contra el texto original.

=== ESQUEMA/RESUMEN A REVISAR ===
{esquema}

=== TEXTO ORIGINAL ===
{texto_original}

Indica:
1. ¿El esquema es fiel al texto original?
2. ¿Hay alucinaciones o errores conceptuales?
3. ¿La información subrayada está correctamente representada?
4. Correcciones necesarias (si las hay)"""


def revisar_apuntes(esquema: str, texto_original: str, llm_client: LLMClient) -> tuple[bool, str]:
    """
    Revisa el esquema generado contra el texto original.
    Returns: (es_valido, correcciones)
    """
    user_prompt = USER_PROMPT_REVISOR.format(
        esquema=esquema,
        texto_original=texto_original[:10000]
    )
    
    resultado = llm_client.chat(SYSTEM_PROMPT_REVISOR, user_prompt)
    
    valido = "sí" in resultado.lower() or "es correcto" in resultado.lower() or "es fiel" in resultado.lower()
    
    return valido, resultado