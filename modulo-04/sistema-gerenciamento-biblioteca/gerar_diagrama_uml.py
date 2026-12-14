from pathlib import Path

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

# SENAC - Desenvolvimento Web Back-End
# Projeto Final Integrador
# Autor: Leandro Martins Carneiro
# Diagrama UML de casos de uso - Versão 1.0

BASE = Path(__file__).resolve().parent
DESTINO = BASE / "diagrama_casos_de_uso.pdf"

AZUL = colors.HexColor("#17365D")
CINZA = colors.HexColor("#475569")
LINHA = colors.HexColor("#64748B")
FUNDO = colors.HexColor("#F1F5F9")

casos_de_uso = [
    ("RF01", "Adicionar livros"),
    ("RF02", "Remover livros"),
    ("RF03", "Listar acervo"),
    ("RF04", "Registrar usuários"),
    ("RF05", "Listar usuários"),
    ("RF06", "Registrar empréstimos"),
    ("RF07", "Registrar devoluções"),
    ("RF08", "Consultar livros disponíveis"),
    ("RF09", "Consultar livros emprestados"),
    ("RF10", "Pesquisar livros"),
    ("RF11", "Encerrar o sistema"),
]

assert len(casos_de_uso) == 11
assert len({rf for rf, _ in casos_de_uso}) == 11

pdf = canvas.Canvas(str(DESTINO), pagesize=A4)

largura, altura = A4

pdf.setTitle("Diagrama UML de Casos de Uso")
pdf.setAuthor("Leandro Martins Carneiro")
pdf.setSubject("SENAC - Sistema de Gerenciamento de Biblioteca")

# Cabeçalho institucional

pdf.setFillColor(AZUL)
pdf.setFont("Helvetica-Bold", 10)
pdf.drawString(35, altura - 30, "SENAC | Desenvolvimento Web Back-End")

pdf.setStrokeColor(AZUL)
pdf.line(35, altura - 42, largura - 35, altura - 42)

pdf.setFont("Helvetica-Bold", 18)
pdf.drawCentredString(
    largura / 2,
    altura - 72,
    "DIAGRAMA UML DE CASOS DE USO"
)

pdf.setFont("Helvetica", 10)
pdf.drawCentredString(
    largura / 2,
    altura - 91,
    "Sistema de Gerenciamento de Biblioteca"
)

# Fronteira do sistema

pdf.setStrokeColor(AZUL)
pdf.setLineWidth(1.2)
pdf.rect(150, 145, 410, 580, stroke=1, fill=0)

pdf.setFillColor(AZUL)
pdf.setFont("Helvetica-Bold", 11)
pdf.drawCentredString(
    355, 705,
    "Sistema de Gerenciamento de Biblioteca"
)

# Ator externo ao sistema

ator_x = 75
ator_y = 435

pdf.setStrokeColor(AZUL)
pdf.setLineWidth(1.6)

pdf.circle(ator_x, ator_y + 28, 12, stroke=1, fill=0)

pdf.line(ator_x, ator_y + 16, ator_x, ator_y - 25)

pdf.line(ator_x - 22, ator_y + 3, ator_x + 22, ator_y + 3)

pdf.line(ator_x, ator_y - 25, ator_x - 20, ator_y - 50)
pdf.line(ator_x, ator_y - 25, ator_x + 20, ator_y - 50)

pdf.setFillColor(AZUL)
pdf.setFont("Helvetica-Bold", 10)
pdf.drawCentredString(ator_x, ator_y - 67, "Operador da")
pdf.drawCentredString(ator_x, ator_y - 80, "Biblioteca")

# Associações entre o ator e os casos de uso

centro_x = 380
raio_x = 158
raio_y = 19
inicio_y = 670
espacamento = 49

pdf.setStrokeColor(LINHA)
pdf.setLineWidth(0.7)

for indice, (rf, descricao) in enumerate(casos_de_uso):
    centro_y = inicio_y - indice * espacamento

    pdf.line(
        ator_x + 22,
        ator_y + 3,
        centro_x - raio_x,
        centro_y
    )

# Casos de uso

for indice, (rf, descricao) in enumerate(casos_de_uso):
    centro_y = inicio_y - indice * espacamento

    pdf.setStrokeColor(AZUL)
    pdf.setFillColor(FUNDO)
    pdf.setLineWidth(0.9)

    pdf.ellipse(
        centro_x - raio_x,
        centro_y - raio_y,
        centro_x + raio_x,
        centro_y + raio_y,
        stroke=1,
        fill=1
    )

    pdf.setFillColor(CINZA)
    pdf.setFont("Helvetica", 8)
    pdf.drawCentredString(centro_x, centro_y + 5, rf)

    pdf.setFillColor(AZUL)
    pdf.setFont("Helvetica-Bold", 10)
    pdf.drawCentredString(
        centro_x,
        centro_y - 7,
        descricao
    )

# Legenda e rastreabilidade

pdf.setFillColor(AZUL)
pdf.setFont("Helvetica-Bold", 10)
pdf.drawString(35, 120, "Legenda e rastreabilidade")

pdf.setFillColor(CINZA)
pdf.setFont("Helvetica", 9)

pdf.drawString(
    35, 104,
    "Ator: responsável pela operação do sistema via terminal."
)

pdf.drawString(
    35, 90,
    "Elipses: casos de uso associados aos requisitos RF01 a RF11."
)

pdf.drawString(
    35, 76,
    "Linhas contínuas: associações entre o ator e os casos de uso."
)

# Rodapé

pdf.setStrokeColor(AZUL)
pdf.line(35, 48, largura - 35, 48)

pdf.setFillColor(CINZA)
pdf.setFont("Helvetica", 8)

pdf.drawString(
    35, 33,
    "Autor: Leandro Martins Carneiro | Versão 1.0"
)

pdf.drawRightString(largura - 35, 33, "Página 1")

pdf.showPage()
pdf.save()

print("DRS - Diagrama UML gerado.")
print(f"Casos de uso: {len(casos_de_uso)}")
print("Atores: 1")
print("Associações: 11")
print(f"Arquivo: {DESTINO}")
print(f"Tamanho: {DESTINO.stat().st_size} bytes")