## Objetivo
Crear un script en Python (integrable posteriormente en Open WebUI) que genere resúmenes y esquemas de apuntes de filosofía en PDF.

## Requisitos Core
1. **Priorización de Subrayados:** El usuario subraya los PDFs usando Microsoft Edge. El sistema debe extraer el texto e identificar qué partes están subrayadas.
2. **Filtrado por Temas:** El script debe identificar dónde empieza y acaba cada "Tema" (usando Regex) para permitir al usuario pedir resúmenes de temas concretos (ej. "Resume los temas 9 y 10").
3. **Revisión Filosófica (Doble Agente):**
   - Agente 1 (Generador): Crea el esquema priorizando lo subrayado y aceptando instrucciones extra (ej. "Omite a Kant").
   - Agente 2 (Revisor): Audita el esquema contra el texto original para corregir errores conceptuales o alucinaciones.
4. **Stack Tecnológico:** Python 3.10+, `PyMuPDF` (para el PDF), `openai` (para consumir la API de OpenRouter).

## Flujo de ejecución
1. Leer PDF.
2. Extraer texto plano e inyectar etiquetas `<subrayado>...</subrayado>`.
3. Trocear texto en un diccionario por temas.
4. Orquestar llamadas a LLMs.