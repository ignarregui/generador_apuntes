---
name: philo-pipeline
description: Guía técnica y mejores prácticas para desarrollar el extractor de PDFs de filosofía usando PyMuPDF y llamadas a LLMs.
---

# Instrucciones de Desarrollo para el Agente

Estás desarrollando un pipeline en Python para procesar PDFs. Sigue estrictamente estas reglas de implementación:

## 1. Extracción de Subrayados
Microsoft Edge guarda los subrayados como anotaciones (`Annots`). Para extraer el texto subrayado, **debes utilizar obligatoriamente `PyMuPDF` (`fitz`)**.
- Itera sobre las páginas del documento.
- Itera sobre las anotaciones de la página (`page.annots()`).
- Filtra las anotaciones cuyo tipo sea "Highlight" (tipo 8 en PyMuPDF).
- Obtén las coordenadas (`annot.rect` o `annot.vertices`).
- Usa `page.get_text("words")` o funciones de intersección de geometría de PyMuPDF para encontrar el texto que cae bajo esas coordenadas.
- El string resultante del PDF debe ser un texto continuo donde el texto resaltado esté envuelto así: `El ser humano es <subrayado>un fin en sí mismo</subrayado> según Kant.`

## 2. Detección de Temas
Implementa una función separada que reciba el string completo y aplique Expresiones Regulares (`re`) para detectar encabezados como `Tema 1`, `Tema 2`, etc. Devuelve un diccionario: `{"Tema 1": "texto...", "Tema 2": "texto..."}`.

## 3. Integración con LLMs (OpenRouter)
Como libreria debes utilizar Openai Python SDK para consumir la API de OpenRouter o una API de un LM local (LMStudio). Aquí un ejemplo de cómo hacer una llamada a OpenRouter:
```python
from openai import OpenAI
client = OpenAI(
  base_url="[https://openrouter.ai/api/v1](https://openrouter.ai/api/v1)",
  api_key="TU_API_KEY"
)