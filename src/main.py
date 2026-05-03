import argparse
import sys
import os
from pathlib import Path

from .extractor import extraer_texto, extraer_texto_y_subrayados
from .temas import detectar_temas
from .llm_client import LLMClient
from .agents.generador import generar_apuntes
from .agents.revisor import revisar_apuntes
from .output.markdown import generar_markdown, extraer_esquema_mermaid
from .output.pdf_generator import markdown_a_pdf
from .config import config


def main():
    parser = argparse.ArgumentParser(description="Generador de Apuntes de Filosofía")
    parser.add_argument("pdf", help="Ruta al archivo PDF")
    parser.add_argument("-t", "--temas", help="Temas a procesar (ej: 1,2,3)", default="")
    parser.add_argument("-m", "--modelo", help="Modelo a usar", default=None)
    parser.add_argument("-o", "--output", help="Archivo de salida", default=None)
    parser.add_argument("--schema", help="Generar esquema Mermaid", action="store_true")
    parser.add_argument("--revisar", help="Ejecutar revisor", action="store_true")
    parser.add_argument("--extra", help="Instrucciones extra", default="")
    parser.add_argument("--pdf-output", help="Guardar como PDF", default=None)
    parser.add_argument("--lmstudio", help="Usar LMStudio", action="store_true")
    
    args = parser.parse_args()
    
    if args.lmstudio:
        os.environ["USE_LMSTUDIO"] = "true"
    
    print(f"Extrayendo texto de: {args.pdf}")
    texto_original = extraer_texto(args.pdf)
    resultado = extraer_texto_y_subrayados(args.pdf)
    print(f"✓ {resultado.num_subrayados} subrayados encontrados")
    
    temas = detectar_temas(texto_original)
    print(f"✓ {len(temas)} temas detectados")
    
    temas_list = None
    if args.temas:
        try:
            temas_list = [int(t.strip()) for t in args.temas.split(",")]
            print(f"  Procesando temas: {temas_list}")
        except ValueError:
            print("Error: Formato de temas inválido", file=sys.stderr)
            sys.exit(1)
    
    llm = LLMClient(model=args.modelo) if args.modelo else LLMClient()
    print(f"  Usando modelo: {llm.model}")
    
    print("Generando resumen...")
    resumen = generar_apuntes(texto_original, llm, temas_list, args.extra)
    
    esquema_mermaid = None
    if args.schema:
        print("Generando esquema Mermaid...")
        esquema_mermaid = extraer_esquema_mermaid(resumen, llm)
    
    revision = None
    if args.revisar:
        print("Ejecutando revisor...")
        valido, revision = revisar_apuntes(resumen, texto_original, llm)
        print(f"  Revisión: {'✓OK' if valido else '✗Errores encontrados'}")
    
    output = generar_markdown(
        titulo=Path(args.pdf).stem,
        resumen=resumen,
        esquema_mermaid=esquema_mermaid,
        temas={k: v[:500] for k, v in list(temas.items())[:5]}
    )
    
    if args.output:
        Path(args.output).write_text(output)
        print(f"✓ Guardado en: {args.output}")
    else:
        print("\n" + "="*50)
        print(output)
        print("="*50)
    
    if args.pdf_output:
        markdown_a_pdf(output, args.pdf_output)
        print(f"✓ PDF guardado en: {args.pdf_output}")


if __name__ == "__main__":
    main()