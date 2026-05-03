from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List
import tempfile
import os
from pathlib import Path

from .extractor import extraer_texto_y_subrayados, extraer_texto
from .temas import detectar_temas
from .llm_client import LLMClient
from .agents.generador import generar_apuntes
from .agents.revisor import revisar_apuntes
from .output.markdown import generar_markdown, extraer_esquema_mermaid
from .output.pdf_generator import markdown_a_pdf
from .config import config


app = FastAPI(title="Generador de Apuntes de Filosofía")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/api/generar-apuntes")
async def generar_apuntes_api(
    file: UploadFile = File(...),
    temas: Optional[str] = Form(None),
    modelo: Optional[str] = Form(None),
    incluir_esquema: bool = Form(False),
    revisar: bool = Form(False),
    extra_instructions: Optional[str] = Form("")
):
    """
    Genera apuntes desde un PDF.
    - temas: lista separada por comas de números de tema (ej: "1,2,3")
    - modelo: modelo a usar (sobrescribe config)
    - incluir_esquema: si True, genera diagrama Mermaid
    - revisar: si True, ejecuta el agente revisor
    - extra_instructions: instrucciones extra para el generador
    """
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    try:
        texto_original = extraer_texto(tmp_path)
        resultado_subrayados = extraer_texto_y_subrayados(tmp_path)
        
        temas_list = None
        if temas:
            try:
                temas_list = [int(t.strip()) for t in temas.split(",")]
            except ValueError:
                raise HTTPException(400, "Formato de temas inválido. Usa: 1,2,3")
        
        llm = LLMClient(model=modelo) if modelo else LLMClient()
        
        resumen = generar_apuntes(
            texto_original,
            llm,
            temas_list,
            extra_instructions
        )
        
        esquema_mermaid = None
        if incluir_esquema:
            esquema_mermaid = extraer_esquema_mermaid(resumen, llm)
        
        revision = None
        if revisar:
            valido, revision = revisar_apuntes(resumen, texto_original, llm)
        
        return {
            "resumen": resumen,
            "num_subrayados": resultado_subrayados.num_subrayados,
            "esquema_mermaid": esquema_mermaid,
            "revision": revision,
            "temas_encontrados": list(detectar_temas(texto_original).keys())
        }
    
    finally:
        os.unlink(tmp_path)


@app.post("/api/generar-pdf")
async def generar_pdf_api(
    markdown: str = Form(...),
    titulo: str = Form("Apuntes de Filosofía"),
    output_file: str = Form("apuntes.pdf")
):
    """Convierte Markdown a PDF."""
    output_path = str(Path(output_file).resolve())
    markdown_a_pdf(markdown, output_path)
    return {"pdf": output_path}


@app.get("/api/config")
async def get_config():
    """Devuelve la configuración actual."""
    return {
        "modelo": config.DEFAULT_MODEL,
        "base_url": config.base_url,
        "use_lmstudio": config.USE_LMSTUDIO
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)