# Bandeja de cabos modular (embaixo da mesa)

Calha em U, aberta em cima, que vai **colada com fita dupla face** (ou parafusada) embaixo do tampo. Ela guarda as fontes, os filtros e as sobras de cabo enroladas logo abaixo do tampo, para acabar com os cabos pendurados.

Os módulos são **todos iguais** e encaixam nos dois sentidos:
- **em linha**, emendados pela luva, com uma tampa em cada ponta da fileira;
- **lado a lado**, ligados pela ponte lateral, com os cabos passando pelas aberturas das paredes.

![preview](preview.png)

**Ferramenta:** text-to-cad (build123d), porque são peças que encaixam e vale checar a folga e a interferência. Fonte: `bandeja_cabos.py`.

## Peças

| Arquivo | Peça | Quantas imprimir | Medidas (mm) | PLA aprox. |
| --- | --- | --- | --- | --- |
| `bandeja-cabos-modulo.stl` | Módulo | uma por módulo | 220 × 169 × 60 | ~157 g |
| `bandeja-cabos-luva.stl` | Luva de emenda em linha | uma por emenda em linha | 40 × 150 × 40 | ~27 g |
| `bandeja-cabos-tampa.stl` | Tampa de ponta | 2 por fileira (a mesma peça, girada) | 22 × 150 × 62 | ~23 g |
| `bandeja-cabos-ponte-lateral.stl` | Ponte lateral | uma por par de módulos vizinhos | 29 × 34 × 10 | ~4 g |

Exemplos:
- **1 fileira de 3 módulos (~67 cm):** 3 módulos + 2 luvas + 2 tampas ≈ 570 g.
- **2 fileiras de 2 módulos:** 4 módulos + 2 luvas + 4 tampas + 2 pontes ≈ 780 g.

## Como funciona

- **Interior:** 140 mm de largura (frente–fundo) por 57,6 mm de altura. A altura total, até o tampo, é de **60 mm**.
- **Abas de colagem:** 4 por módulo, uma em cada canto, em forma de T. Cada uma tem 50 mm de comprimento e 12 mm para fora + 2,4 mm de parede + 14 mm para dentro, com ~5.000 mm² de fita por módulo.
- **Furos opcionais:** 4 furos de Ø 4,5 mm na parte externa das abas, para parafuso de madeira **4 × 16 mm de cabeça panela**. O tampo tem 25 mm, então o parafuso não atravessa.
- **Aberturas laterais:** frente e fundo são iguais. Entre as abas, a parede fica aberta até um rebordo de 15 mm. A abertura tem ~30 mm de largura no rebordo e ~120 mm junto ao tampo.
  - Os lados são inclinados a 45°, e não verticais, para a peça imprimir em pé sem suporte.
- **Fundo:** rasgos de 5 × 22 mm que ventilam as fontes e servem para passar velcro de até 20 mm e prender os cabos enrolados.
- **Luva (em linha):** encaixe deslizante por fora, com folga de 0,25 mm por lado e batente no meio. Os módulos ficam 2 mm afastados e alinhados.
- **Tampa:** encaixa por fora na ponta do módulo. Só sobram as laterais (15 mm) e um rebordo de 10 mm embaixo; o meio fica aberto para os cabos saírem.
- **Lado a lado:** os módulos ficam a **24 mm** um do outro (parede a parede). Nessa distância as abas externas encostam borda com borda e formam uma faixa de colagem contínua.
  - A **ponte lateral** é um U invertido que monta sobre os dois rebordos vizinhos, com folga de 0,3 mm.
  - Ela fixa esse afastamento, alinha os módulos e serve de passagem lisa para os cabos.

## Parâmetros principais (`bandeja_cabos.py`)

| Parâmetro | Valor | O que é |
| --- | --- | --- |
| `MODULE_L` | 220 | Comprimento do módulo (é a altura de impressão) |
| `INNER_W` / `INNER_H` | 140 / 57,6 | Interior (altura total de 60) |
| `WALL` / `FLOOR_T` | 2,4 / 2,4 | Parede e fundo |
| `FLANGE_OUT` / `FLANGE_IN` / `FLANGE_T` | 12 / 14 / 3 | Aba em T |
| `TAB_L` / `LIP_H` | 50 / 15 | Comprimento da aba e altura do rebordo da abertura lateral |
| `FIT_CLEARANCE` | 0,25 | Folga por lado entre a luva/tampa e o módulo |
| `CAP_SIDE_W` / `CAP_LIP_H` | 15 / 10 | Laterais e rebordo que sobram na tampa |
| `BRIDGE_CLEARANCE` / `BRIDGE_LEG` | 0,3 / 8 | Folga e altura das pernas da ponte lateral |
| `MODULE_COUNT` / `ROW_COUNT` | 2 / 2 | Tamanho da montagem de preview |

Para gerar de novo: `cad run modelos\bandeja-cabos\bandeja_cabos.py` e `cad model export <id> <arquivo>.stl --tolerance 0.02`.

## Impressão

Os STLs já estão na orientação de impressão.

- **Módulo:** **em pé**, apoiado numa ponta, com 220 mm de altura e base de 60 × 169 mm. Assim todo o perfil (paredes, fundo e abas planas) fica no plano da camada e sai **sem suporte**.
  - Use **brim de 5 mm**.
  - Deixe o lado largo (169 mm) alinhado com o movimento da mesa (eixo Y da A1). No meio da altura, a seção é só o fundo e os rebordos baixos.
- **Luva e tampa:** deitadas, com o fundo na mesa.
- **Ponte lateral:** com o topo na mesa e as pernas para cima, já no STL.

| Configuração | Valor |
| --- | --- |
| Material | PLA |
| Camada | 0,2 mm |
| Paredes | 3 (com parede de 2,4 mm, a peça sai praticamente sólida) |
| Infill | 15% gyroid |
| Suporte | não |
| Brim | 5 mm no módulo; não precisa nas outras peças |

## Instalação

1. Limpe o tampo com álcool isopropílico onde as abas vão colar.
2. Coloque fita dupla face de espuma (tipo VHB, 19 mm) nas 4 abas.
3. **Em linha:** cole o primeiro módulo, encaixe a luva na ponta dele, encaixe o próximo módulo até o batente e cole. Feche as pontas da fileira com as tampas.
4. **Lado a lado:** com a primeira fileira colada, apoie as pontes sobre os rebordos dela. Encoste o módulo vizinho até as pernas das pontes entrarem no rebordo dele, e cole.
5. Passe os cabos pelas aberturas e prenda as sobras com velcro pelos rasgos do fundo.

O filtro de linha (240 × 80 mm) pode continuar parafusado no tampo, entre as paredes. Ele cabe na largura interna de 140 mm.

## Checagens

- **Interferência** (montagem 2 × 2: 4 módulos + 2 luvas + 4 tampas + 2 pontes): OK, nenhuma peça se sobrepõe.
- **DFM** (`cad stl dfm`, FDM, PLA, 256 × 256 × 256): **OK nos 4 STLs**, com 0 mm² de overhang abaixo de 45° e paredes de no mínimo 1,9 mm (a média é 2,4).
  - O módulo mostra uma estimativa de "suporte" de ~11 cm³. Ela vem dos rasgos do fundo, que em pé viram pontes de 5 mm, e dos furos horizontais de 4,5 mm. A A1 imprime os dois sem suporte.
  - Aviso informativo: os arredondamentos internos (raio de 4 mm) encostam na mesa e podem ceder levemente nas primeiras camadas. O efeito é só estético.
- **Não checado:**
  - **Carga:** não rodei FEA, já que a peça só leva fontes e cabos (algumas centenas de gramas por módulo). A fita dupla face é o elo mais fraco: se o tampo for poroso, use os parafusos.
  - **Folgas reais:** as folgas da luva (0,25) e da ponte (0,3) não foram testadas impressas. Imprima uma de cada com um módulo antes do resto.

## Histórico

- **v1 (2026-12-07):** abas com cunha de 45° e parafusos escareados, 82 mm de altura e vão só no fundo. Descartada.
- **v2 (2026-12-07):** abas em T planas para fita dupla face (impressão em pé), altura de 60 mm, vão simétrico de 20 mm, abas de 60 mm e tampa com o meio aberto.
- **v3 (2026-12-07):** abertura lateral até o rebordo de 15 mm, com lados a 45°, para encaixar módulos lado a lado. Abas de 50 mm e peça nova, a ponte lateral.
- **v4 (2026-12-07, não exportada):** módulo de 150 mm e fundo em treliça de losangos (~76 g). Interrompida: o projeto seguiu como sistema de trilho em `modelos\trilho-cabos\`.
