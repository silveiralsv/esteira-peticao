#!/usr/bin/env python3
"""Pontilhado das linhas de valor da petição.

O Google Docs não tem tabulação com pontilhado: na conversão do docx o pontilhado some e
sobra um espaço em branco antes do valor. Por isso a esteira escreve os pontos no próprio
texto, até perto do valor, e a tabulação alinhada à direita (432 pt) leva o valor ao fim da linha.

Uso:
    uv run --with pillow python3 pontilhado.py "<rótulo>" "<valor>" [--negrito]
Imprime a linha pronta: "<rótulo> <pontos>\\t<valor>".

    uv run --with pillow python3 pontilhado.py --fim "<texto do pedido antes dos pontos>" "<palavra do fim>"
Imprime os pontos do fim do pedido, até o fim da linha (formatacao.md, "Fim do pedido").
"""
import sys

TAB_PT = 432     # tabulação à direita das linhas de valor, a partir da margem
RECUO_PT = 7.05  # recuo das linhas de valor
CORPO_PT = 11    # Times New Roman 11
# Pedido: A4 com margens de 78 pt, recuos de 7,05 e 7,22 pt e recuo da primeira linha de 92,1 pt (modelo timbrado).
LINHA_PEDIDO_PT = 595.28 - 2 * 78 - 7.05 - 7.22
PRIMEIRA_PEDIDO_PT = 92.1
FONTE = "/System/Library/Fonts/Supplemental/Times New Roman{}.ttf"


def largura(texto, negrito=False):
    """Largura do texto em pontos, em Times New Roman 11."""
    try:
        from PIL import ImageFont
        return ImageFont.truetype(FONTE.format(" Bold" if negrito else ""), 1000).getlength(texto) * CORPO_PT / 1000
    except (ImportError, OSError):
        # ponytail: média da Times sem a fonte instalada; erra alguns pontos, por isso a folga abaixo
        return sum(0.25 if c in ".,;:' " else 0.5 for c in texto) * CORPO_PT


def pontos(rotulo, valor, negrito=False):
    """Pontos que cabem entre o rótulo e o valor, deixando meio corpo de folga antes do valor."""
    livre = TAB_PT - RECUO_PT - largura(rotulo + " ", negrito) - largura(valor, negrito) - CORPO_PT / 2
    return "." * max(3, int(livre // largura(".", negrito)))


def pontos_fim(texto, fim):
    """Pontos do fim do pedido: enchem a última linha do texto até a palavra do fim (negrito).
    Se não cabem 3 pontos e a palavra, os pontos descem com ela e enchem a linha de baixo."""
    # ponytail: quebra de linha simulada palavra a palavra; erra uns 4 pontos contra o Google Docs
    x, limite, inicio = 0.0, LINHA_PEDIDO_PT - PRIMEIRA_PEDIDO_PT, True
    for palavra in texto.split():
        espaco = 0 if inicio else largura(" ")
        if not inicio and x + espaco + largura(palavra) > limite:
            x, limite, espaco = 0.0, LINHA_PEDIDO_PT, 0
        x += espaco + largura(palavra)
        inicio = False
    ponto, depois = largura(".", True), largura(" " + fim, True) + CORPO_PT / 2
    n = int((limite - x - largura(" ") - depois) // ponto)
    if n < 3:
        n = int((LINHA_PEDIDO_PT - depois) // ponto)
    return "." * n


def linha(rotulo, valor, negrito=False):
    return f"{rotulo} {pontos(rotulo, valor, negrito)}\t{valor}"


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a not in ("--negrito", "--fim")]
    if len(args) != 2:
        sys.exit(__doc__)
    if "--fim" in sys.argv:
        print(pontos_fim(*args))
    else:
        print(linha(*args, negrito="--negrito" in sys.argv))
