# Formatação da petição

A petição sai no papel timbrado do escritório: logo no cabeçalho, endereço e contatos no rodapé, Times New Roman, títulos numerados e os recuos da petição de referência. Quem garante isso é o modelo `Modelo de Petição - papel timbrado.docx` (link em `config.local.md`) e o script `scripts/gerar_docx.py`.

## Como funciona

1. O Redator escreve `peticao.html` só com as marcações abaixo. Nada de CSS, fonte ou cor.
2. O Validador corrige o `peticao.html` e, no fim, gera o docx:

   ```bash
   uv run --with python-docx --with pillow python3 <skill>/scripts/gerar_docx.py modelo.docx peticao.html peticao.docx
   ```

3. O Validador sobe `peticao.docx` com `contentMimeType` de docx, deixando converter. O Google Doc mantém cabeçalho, rodapé e formatação.

O modelo tem um parágrafo de exemplo por papel. Cada bloco do HTML copia a formatação do exemplo do seu papel. O script avisa se usar um papel que o modelo não tem.

## Papéis

| HTML | Papel | Uso |
|---|---|---|
| `<p class="enderecamento">` | endereçamento | `AO JUÍZO DA VARA DO TRABALHO DE SÃO PAULO/SP – <zona>` na capital; fora da capital, `AO JUÍZO DA VARA DO TRABALHO DA COMARCA DE <cidade>/SP` (regra da advogada). Em negrito |
| `<p class="preambulo">` | preâmbulo | qualificação da procuração, com o nome em `<b>`. CTPS e PIS só entram com o número num documento (ex.: `PIS sob o nº ...`, depois do CPF); sem o número, o campo sai, sem `[PENDENTE]` (regra da advogada) |
| `<h1>` | título | `R E C L A M A Ç Ã O&nbsp;&nbsp;&nbsp;T R A B A L H I S T A` (use `&nbsp;` entre as palavras). Sai com fundo azul-claro na linha inteira (sombreamento do parágrafo), não só atrás das letras |
| `<p class="em-face">` | em face de | reclamadas, com os nomes em `<b>` |
| `<p class="local">` | local da prestação | `<b>Local da prestação de serviços:</b> ...`. O tipo do logradouro vai por extenso ("Rua", não "R."), como no em face de, mesmo que a entrevista abrevie (regra da advogada) |
| `<h2>` | seção | títulos das seções, inclusive "PLEITEIA AINDA A RECLAMANTE:" (regra da advogada: esse tópico também é numerado). O número (1., 2., 3. ...) é automático; não escreva o número |
| `<h3>` | subseção | uma por tese dentro de "DOS FUNDAMENTOS". O número é automático; não escreva o número |
| `<p>` | corpo | parágrafo comum, com recuo de primeira linha |
| `<blockquote><p>` | citação | lei, súmula, jurisprudência |
| `<li>` | lista | itens da síntese (com marcador) |
| `<p class="pedido">` | pedido | `<b>A-</b> Seja ...`. Pedido sem valor termina com o pontilhado e `DECLARAR;`, `EXPEDIR;`, `DEFERIR.` etc. Pedido de valor fixo (multa do PPP) termina com o pontilhado e o valor. O pedido só de danos morais fecha com uma linha `total` (`teses.md`, "Danos morais (pedido)"). O pontilhado e a palavra ou o valor do fim vão em `<b>` |
| `<p class="item">` | linha de valor | `Horas extras ........ R$ 7.338,46;` O script escreve os pontos até perto do valor, e o valor fica alinhado à direita |
| `<p class="total">` | total | `TOTAL DAS HORAS EXTRAS ........ R$ 10.180,98;` em negrito |
| `<p class="subtotal">` | subtotal | `SUBTOTAL em <data> R$<valor> (<extenso>)`, sem pontilhado. O script afasta o valor da data com tabulações |
| `<p class="nota">` | nota do Validador | `<b>[NOTA DO VALIDADOR]</b> ...`, sai com fundo amarelo |
| `<p class="fecho">` | fecho | três parágrafos, um por linha: "Termos em que,", "Pede deferimento." e "São Paulo, data e assinatura certificadas." |
| `<p class="assinatura">` | assinatura | três linhas, em `<b>`, separadas por `<br>`: nome, OAB e CPF |

Dentro de qualquer bloco valem `<b>`, `<i>`, `<u>` e `<br>`.

O endereço, o e-mail e os telefones do escritório já estão no rodapé. Não os repita na assinatura.

## Regras da advogada

- **Linhas de cálculo:** toda linha tem o pontilhado visível até o valor no fim da linha. Isso evita que o juiz se perca entre as linhas. O Google Docs não tem tabulação com pontilhado, então os pontos vão no texto: `scripts/pontilhado.py` dá a linha pronta (rótulo, pontos, tabulação, valor). O `gerar_docx.py` já usa esse script. A linha cabe numa linha só: se o rótulo não cabe (o `gerar_docx.py` avisa), encurte o rótulo, como a advogada fez ("... na multa de 40%", sem "do FGTS").
- **Fim do pedido:** o pontilhado do fim de cada pedido (antes de `EMITIR;`, `DEFERIR.`, de um valor fixo etc.) vai até o fim da linha, como a advogada corrigiu à mão; não deixe só "........". Se a palavra ou o valor do fim não cabe na linha, ele desce com o pontilhado e a linha de baixo fica cheia, como no `EXPEDIR` (111 pontos) e no PPP (105 pontos). O número de pontos depende do texto do pedido: nunca copie o número de outro pedido (a advogada corrigiu à mão pedidos com o número de pontos do PPP). O `gerar_docx.py` calcula os pontos de cada `<p class="pedido">` que termina com pontilhado (`pontos_fim` de `scripts/pontilhado.py`); só o `EXPEDIR` e o PPP ficam com os pontos dos textos fixos. Na rodada de ajuste, o pontilhado errado ganha ou perde pontos como sugestão, com a conta de `uv run --with pillow python3 scripts/pontilhado.py --fim "<texto do pedido antes dos pontos>" "<palavra ou valor do fim>"`.
- **Negrito:** a linha do TOTAL de cada bloco vai inteira em negrito. No fim de cada pedido, o pontilhado e o valor (ou `DECLARAR;`, `EXPEDIR;`, `DEFERIR.`) vão em negrito, para o juiz achar o valor rápido.
- **Encerramento:** sempre centralizado, nesta ordem: "Termos em que," e "Pede deferimento." em duas linhas seguidas, sem espaço entre elas; depois "São Paulo, data e assinatura certificadas." com espaço antes e depois; depois a assinatura em negrito. O Redator escreve três `<p class="fecho">`, um por linha, e o `<p class="assinatura">`. O `gerar_docx.py` tira o espaço de um `fecho` seguido de outro `fecho`, então só o último `fecho` (local e data) fica com o espaço do modelo.
- **Linhas em branco:** 3 entre o endereçamento e o preâmbulo, 2 entre o "em face de" e o "Local da prestação de serviços", 1 entre o "Local da prestação de serviços" e a primeira seção, 1 entre uma lista e o parágrafo comum que vem depois dela (ex.: depois da lista dos direitos violados, antes de "Perante essa realidade"), 1 depois do SUBTOTAL e 1 antes de "Termos em que,". O `gerar_docx.py` põe essas linhas; o Redator não escreve parágrafo vazio (o script ignora).
- **R$ junto do número** no texto corrido (ex.: o salário em DOS FATOS), no SUBTOTAL e no valor da causa (item G): `R$1.234,56`. Nas linhas de valor e nos TOTAIS fica `R$ 1.234,56`.
- **SUBTOTAL:** o valor fica longe da data, depois de tabulações: `SUBTOTAL em <data>`, tabulações, `R$<valor> (<extenso>)`. O `gerar_docx.py` põe as tabulações.
- **Assinatura:** três linhas, em negrito: nome do advogado; OAB; CPF.

Na rodada de ajuste, o Doc já existe: o pontilhado entra como texto sugerido logo antes da tabulação da linha (`insertText` com os pontos de `pontilhado.py`, precedidos de um espaço), e o negrito como `updateTextStyle` em modo sugestão.
