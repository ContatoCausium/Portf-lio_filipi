# Gera o PDF do CV em inglês a partir de fonte/cv/cv-en.html, no Edge (Calibri do Windows, A4, links clicáveis).
# Uso: python fonte/cv/gera-pdf.py   (precisa de: pip install playwright; o Edge já vem no Windows)
# O PDF em português é o do Word, copiado como está para public/cv/Filipi-Moraes-CV-PT.pdf.
from pathlib import Path
from playwright.sync_api import sync_playwright

aqui = Path(__file__).resolve().parent
saida = aqui.parent.parent / 'public' / 'cv' / 'Filipi-Moraes-CV-EN.pdf'
saida.parent.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge')
    pg = b.new_page()
    pg.goto((aqui / 'cv-en.html').as_uri(), wait_until='load')
    pg.pdf(path=str(saida), format='A4', prefer_css_page_size=True, print_background=True,
           tagged=True, outline=False, display_header_footer=False)
    b.close()
print(saida)
