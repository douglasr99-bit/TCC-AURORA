"""Gera as figuras das etapas da metodologia do Aurora (SVG vetorial) para o banner."""
import os
import sys
from xml.sax.saxutils import escape

SAIDA = sys.argv[1]
os.makedirs(SAIDA, exist_ok=True)

FONTE = "Noto Sans, DejaVu Sans, sans-serif"
AZUL = "#111111"        # faixa dos títulos (preto)
AZUL_MEDIO = "#111111"  # ícones, números e destaques (preto)
TEXTO = "#1a1a1a"
TEXTO_SUAVE = "#3d4552"
FUNDO_CARTAO = "#f4f4f4"
BORDA = "#cccccc"
SETA = "#8c8c8c"

ETAPAS = [
    {
        "titulo": ["Levantamento", "de requisitos"],
        "icone": "requisitos",
        "texto": "Experiência do estágio e documentação oficial do DATASUS: layout do BPA, manuais, SIGTAP e tabelas do SIA",
    },
    {
        "titulo": ["Modelagem"],
        "icone": "modelagem",
        "texto": "Casos de uso, classes, sequência e atividades; modelos conceitual e lógico do banco (draw.io)",
    },
    {
        "titulo": ["Prototipação"],
        "icone": "prototipo",
        "texto": "Wireframes das telas principais, com foco na prevenção e no tratamento de erros",
    },
    {
        "titulo": ["Implementação"],
        "icone": "codigo",
        "texto": None,
        "itens": ["Autenticação e cadastros", "Lançamento com validação", "Competência, arquivo BPA e HTTPS"],
        "rodape": ["Java · Spring Boot", "PostgreSQL · HTML/CSS/JS"],
    },
    {
        "titulo": ["Testes e", "validação"],
        "icone": "testes",
        "texto": "Testes unitários (JUnit), de integração e pela interface; arquivo conferido campo a campo com o layout",
        "rodape": ["91 testes aprovados", "somente dados fictícios"],
    },
    {
        "titulo": ["Documentação"],
        "icone": "documento",
        "texto": "Decisões, desvios e resultados registrados em cada etapa e incorporados ao TCC",
    },
]

L, A = 520, 760            # largura e altura do cartão
PAD = 38                   # margem interna


def quebrar(texto, tamanho, largura):
    """Quebra em linhas de comprimento parecido (sem palavra sozinha na última linha)."""
    base = _quebrar(texto, int(largura / (tamanho * 0.53)))
    melhor = base
    for n in range(int(largura / (tamanho * 0.53)) - 1, 8, -1):
        tentativa = _quebrar(texto, n)
        if len(tentativa) != len(base):
            break
        melhor = tentativa
    return melhor


def _quebrar(texto, por_linha):
    linhas, atual = [], ""
    for palavra in texto.split():
        teste = (atual + " " + palavra).strip()
        if len(teste) <= por_linha:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


def icone(nome, cx, cy, cor):
    """Ícones simples em traço, desenhados numa caixa de 120 x 120 centrada em (cx, cy)."""
    s = f'fill="none" stroke="{cor}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
    x, y = cx - 60, cy - 60
    if nome == "requisitos":   # prancheta com lista de verificação
        return f"""<g {s}>
  <rect x="{x+18}" y="{y+14}" width="84" height="102" rx="10"/>
  <rect x="{x+40}" y="{y+4}" width="40" height="20" rx="6" fill="#fff"/>
  <path d="M{x+32} {y+50} l8 8 l14 -16"/><line x1="{x+64}" y1="{y+52}" x2="{x+90}" y2="{y+52}"/>
  <path d="M{x+32} {y+82} l8 8 l14 -16"/><line x1="{x+64}" y1="{y+84}" x2="{x+90}" y2="{y+84}"/>
</g>"""
    if nome == "modelagem":    # diagrama: caixas ligadas
        return f"""<g {s}>
  <rect x="{x+40}" y="{y+6}" width="40" height="30" rx="5"/>
  <rect x="{x+4}" y="{y+84}" width="40" height="30" rx="5"/>
  <rect x="{x+76}" y="{y+84}" width="40" height="30" rx="5"/>
  <path d="M{x+60} {y+36} v22 M{x+24} {y+84} v-26 h72 v26"/>
</g>"""
    if nome == "prototipo":    # janela de navegador com wireframe
        return f"""<g {s}>
  <rect x="{x+4}" y="{y+14}" width="112" height="92" rx="10"/>
  <line x1="{x+4}" y1="{y+36}" x2="{x+116}" y2="{y+36}"/>
  <circle cx="{x+18}" cy="{y+25}" r="2.5" fill="{cor}"/><circle cx="{x+30}" cy="{y+25}" r="2.5" fill="{cor}"/>
  <rect x="{x+18}" y="{y+50}" width="38" height="42" rx="4"/>
  <line x1="{x+68}" y1="{y+54}" x2="{x+102}" y2="{y+54}"/>
  <line x1="{x+68}" y1="{y+70}" x2="{x+102}" y2="{y+70}"/>
  <line x1="{x+68}" y1="{y+86}" x2="{x+90}" y2="{y+86}"/>
</g>"""
    if nome == "codigo":       # sinais de código </>
        return f"""<g {s} stroke-width="8">
  <path d="M{x+36} {y+30} l-28 30 l28 30"/>
  <path d="M{x+84} {y+30} l28 30 l-28 30"/>
  <path d="M{x+70} {y+18} l-20 84"/>
</g>"""
    if nome == "testes":       # escudo com marca de verificação
        return f"""<g {s}>
  <path d="M{x+60} {y+6} l46 16 v34 c0 30 -20 50 -46 60 c-26 -10 -46 -30 -46 -60 v-34 z"/>
  <path d="M{x+38} {y+60} l16 16 l30 -32" stroke-width="8"/>
</g>"""
    if nome == "documento":    # documento com dobra e linhas
        return f"""<g {s}>
  <path d="M{x+20} {y+6} h56 l26 26 v82 h-82 z"/>
  <path d="M{x+76} {y+6} v26 h26"/>
  <line x1="{x+36}" y1="{y+54}" x2="{x+86}" y2="{y+54}"/>
  <line x1="{x+36}" y1="{y+72}" x2="{x+86}" y2="{y+72}"/>
  <line x1="{x+36}" y1="{y+90}" x2="{x+70}" y2="{y+90}"/>
</g>"""
    raise ValueError(nome)


def cartao(n, etapa, x, y):
    """Um cartão de etapa com canto superior em (x, y)."""
    p = []
    p.append(f'<rect x="{x}" y="{y}" width="{L}" height="{A}" rx="28" fill="{FUNDO_CARTAO}" stroke="{BORDA}" stroke-width="3"/>')
    # faixa superior com número e título
    p.append(f'<path d="M{x} {y+28} a28 28 0 0 1 28 -28 h{L-56} a28 28 0 0 1 28 28 v172 h-{L} z" fill="{AZUL}"/>')
    p.append(f'<circle cx="{x+PAD+34}" cy="{y+100}" r="34" fill="#fff"/>')
    p.append(f'<text x="{x+PAD+34}" y="{y+114}" font-family="{FONTE}" font-size="40" font-weight="700" '
             f'fill="{AZUL}" text-anchor="middle">{n}</text>')
    linhas = etapa["titulo"]
    ty = y + 100 - (len(linhas) - 1) * 21 + 13
    for i, t in enumerate(linhas):
        p.append(f'<text x="{x+PAD+88}" y="{ty + i*42}" font-family="{FONTE}" font-size="36" '
                 f'font-weight="700" fill="#fff">{escape(t)}</text>')
    # ícone
    p.append(f'<circle cx="{x+L/2}" cy="{y+300}" r="80" fill="#fff" stroke="{BORDA}" stroke-width="3"/>')
    p.append(icone(etapa["icone"], x + L / 2, y + 300, AZUL_MEDIO))
    # texto
    cy = y + 450
    if etapa.get("texto"):
        linhas_txt = quebrar(etapa["texto"], 29, L - 2 * PAD)
        fim_area = y + A - (130 if etapa.get("rodape") else 40)
        cy = max(y + 450, (y + 400 + fim_area) / 2 - (len(linhas_txt) - 1) * 21 + 10)
        for linha in linhas_txt:
            p.append(f'<text x="{x+L/2}" y="{cy}" font-family="{FONTE}" font-size="29" fill="{TEXTO}" '
                     f'text-anchor="middle">{escape(linha)}</text>')
            cy += 42
    for i, item in enumerate(etapa.get("itens", [])):
        iy = y + 450 + i * 74
        p.append(f'<rect x="{x+PAD-14}" y="{iy-30}" width="{L-2*PAD+28}" height="58" rx="29" fill="#fff" stroke="{BORDA}" stroke-width="2.5"/>')
        p.append(f'<circle cx="{x+PAD+15}" cy="{iy-1}" r="22" fill="{AZUL_MEDIO}"/>')
        p.append(f'<text x="{x+PAD+15}" y="{iy+9}" font-family="{FONTE}" font-size="26" font-weight="700" '
                 f'fill="#fff" text-anchor="middle">{i+1}</text>')
        p.append(f'<text x="{x+PAD+48}" y="{iy+8}" font-family="{FONTE}" font-size="23" fill="{TEXTO}">{escape(item)}</text>')
    if etapa.get("rodape"):
        p.append(f'<line x1="{x+PAD}" y1="{y+A-96}" x2="{x+L-PAD}" y2="{y+A-96}" stroke="{BORDA}" stroke-width="2.5"/>')
        for i, linha in enumerate(etapa["rodape"]):
            p.append(f'<text x="{x+L/2}" y="{y+A-56+i*34}" font-family="{FONTE}" font-size="25" font-weight="700" '
                     f'fill="{AZUL_MEDIO}" text-anchor="middle">{escape(linha)}</text>')
    return "\n".join(p)


def seta_h(x1, x2, y):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2-18}" y2="{y}" stroke="{SETA}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x2-26} {y-18} L{x2} {y} L{x2-26} {y+18} z" fill="{SETA}"/>')


def svg(largura, altura, corpo, titulo):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
            f'viewBox="0 0 {largura} {altura}">\n<title>{escape(titulo)}</title>\n'
            f'<rect width="100%" height="100%" fill="#fff"/>\n{corpo}\n</svg>\n')


M, G = 40, 80   # margem externa e espaço entre cartões

# 1) Faixa horizontal: 1 → 2 → 3 → 4 → 5 → 6
corpo = []
for i, e in enumerate(ETAPAS):
    x = M + i * (L + G)
    corpo.append(cartao(i + 1, e, x, M))
    if i < len(ETAPAS) - 1:
        corpo.append(seta_h(x + L + 14, x + L + G - 14, M + A / 2))
largura = 2 * M + 6 * L + 5 * G
open(f"{SAIDA}/metodologia-horizontal.svg", "w", encoding="utf-8").write(
    svg(largura, A + 2 * M, "\n".join(corpo), "Etapas da metodologia do Aurora"))

# 2) Grade 3 x 2: linha 1 = 1 → 2 → 3; ligação de 3 para 4; linha 2 = 4 → 5 → 6
corpo = []
GV = 140
for i, e in enumerate(ETAPAS):
    col, lin = i % 3, i // 3
    x, y = M + col * (L + G), M + lin * (A + GV)
    corpo.append(cartao(i + 1, e, x, y))
    if col < 2:
        corpo.append(seta_h(x + L + 14, x + L + G - 14, y + A / 2))
# conector em cotovelo: base do cartão 3 até o topo do cartão 4
x3 = M + 2 * (L + G) + L / 2
x4 = M + L / 2
y_meio = M + A + GV / 2
corpo.append(f'<path d="M{x3} {M+A+12} V{y_meio} H{x4} V{M+A+GV-30}" fill="none" stroke="{SETA}" '
             f'stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
corpo.append(f'<path d="M{x4-18} {M+A+GV-36} L{x4} {M+A+GV-10} L{x4+18} {M+A+GV-36} z" fill="{SETA}"/>')
open(f"{SAIDA}/metodologia-grade.svg", "w", encoding="utf-8").write(
    svg(2 * M + 3 * L + 2 * G, 2 * M + 2 * A + GV, "\n".join(corpo), "Etapas da metodologia do Aurora"))

# 3) Um cartão por etapa
os.makedirs(f"{SAIDA}/etapas", exist_ok=True)
for i, e in enumerate(ETAPAS):
    nome = " ".join(e["titulo"])
    arquivo = f"{SAIDA}/etapas/etapa-{i+1}.svg"
    open(arquivo, "w", encoding="utf-8").write(svg(L + 2 * M, A + 2 * M, cartao(i + 1, e, M, M), f"Etapa {i+1} – {nome}"))

print("ok")
