from weasyprint import HTML, CSS
from pathlib import Path


CSS_BASE = CSS(string="""
    @page {
        size: A4;
        margin: 2cm;
    }
    body {
        font-family: Arial, sans-serif;
        font-size: 12pt;
        line-height: 1.6;
    }
    h1 { font-size: 24pt; text-align: center; margin-bottom: 20pt; }
    h2 { font-size: 18pt; margin-top: 20pt; border-bottom: 1px solid #333; }
    h3 { font-size: 14pt; margin-top: 15pt; }
    code { background: #f4f4f4; padding: 2px 5px; font-family: monospace; }
    pre { background: #f4f4f4; padding: 10px; overflow-x: auto; }
""")


def markdown_a_pdf(markdown: str, output_path: str) -> None:
    """Convierte Markdown a PDF usando WeasyPrint."""
    from markdown_it import MarkdownIt
    
    md = MarkdownIt()
    html_content = md.render(markdown)
    
    html_doc = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
    </head>
    <body>{html_content}</body>
    </html>
    """
    
    HTML(string=html_doc).write_pdf(output_path, stylesheets=[CSS_BASE])