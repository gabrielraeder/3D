# Trilho de cabos (embaixo da mesa)

Sistema impresso para organizar os cabos embaixo da mesa:

- **Trilhos** parafusados no tampo, com o canal virado para baixo.
- **Bandejas** que entram pela ponta do trilho, deslizam e ficam penduradas por corrediças em "T".
- **Clipes de 1/4 de volta** travados no trilho, que servem de **batente** para as bandejas não escaparem.
- **Berços do filtro de linha:** seguram o filtro de lado, com as tomadas viradas para a bandeja.

O canal é igual ao do perfil de alumínio **V-slot 2020**: abertura de 6,2 mm, abas de 1,8 mm, "V" de 45° e canal de 11 mm. Os clipes e as corrediças também servem num perfil de alumínio.

![preview](v1.3/preview.png)

**Ferramenta:** text-to-cad (build123d), porque são peças que encaixam, deslizam e travam, e dava para checar o giro, as folgas e a interferência no modelo. Fonte: `trilho_cabos.py`.

> **Estado (2026-12-08):** todas as peças foram exportadas. Diretriz: gastar o mínimo de material.

## Organização da pasta

```
trilho-cabos/
├── trilho_cabos.py   ← fonte paramétrica (gera a versão atual)
├── README.md
├── v1.3/             ← ATUAL: arquivos finais + previews (berço encaixado por baixo na viga do quadro, sem parafuso)
├── v1.2/             ← berço para filtro de 45 mm, parafusado no tampo
├── v1.1/             ← bandeja de 180 mm; berço pequeno demais (filtro de 40 mm)
├── v1/               ← versão anterior (bandeja de 200 mm, sem espaço para batente num par de trilhos)
└── teste/            ← kit de teste já impresso (trilho de 20 mm com pinos, corrediça)
```

Cada versão tem o conjunto completo: os arquivos que não mudaram foram copiados da versão anterior. Os arquivos de `teste/` saíram de uma versão anterior do script, com trilho de 20 mm e pinos de emenda. O canal é o mesmo, então as folgas aprovadas valem para a `v1.3`. A peça de corrediça de teste serve de gabarito de alinhamento nas emendas.

## Arquivos para imprimir

| Peça | Arquivo | Qtd. | Medidas (mm) | PLA aprox. |
| --- | --- | --- | --- | --- |
| Segmento de trilho | `v1.3/trilho-cabos-trilhos-x4.3mf` (4 segmentos = 1 trilho de 800 mm; imprima 2×) ou `v1.3/trilho-cabos-trilho-200.stl` | 8 | 200 × 16 × 9,5 | ~23 g cada |
| Bandeja | `v1.3/trilho-cabos-bandeja.3mf` ou `v1.3/trilho-cabos-bandeja.stl` | 1 por par de segmentos (2 no layout) | 180 × 110 × 41 | ~41 g cada |
| Berço do filtro | `v1.3/trilho-cabos-bercos-filtro.3mf` (os 2 na mesa) ou `v1.3/trilho-cabos-berco-filtro.stl` | 2 | 80 × 91 × 10 | ~12 g cada |
| Clipe/batente | `v1.3/trilho-cabos-clipe.stl` | 2 por par de trilhos, nas pontas de cada bandeja; entre 2 bandejas vizinhas, 1 na emenda (6 no layout) | 24 × 11 × 10 | ~1,5 g |

**Parafusos:** de madeira, 3,5 × 16 mm de **cabeça chata**. São 16 para os trilhos (2 por segmento). Os berços não usam parafuso.

Arquivos do **kit de teste** (versão anterior do trilho, com 20 mm de largura e pinos de emenda):

- `teste/trilho-cabos-trilho-teste.stl`
- `teste/trilho-cabos-corredica-teste.stl`
- `teste/trilho-cabos-kit-teste.3mf`

O canal é o mesmo da versão atual, então as folgas aprovadas continuam valendo. A peça de corrediça serve de **gabarito de alinhamento** na emenda dos trilhos.

## Berço do filtro de linha

Para o filtro **Clamper Energia 8** (240 × 80 × 45 mm, medidas por fora), de lado, com as tomadas viradas para a bandeja. Ideia tirada do exemplo `projetos/clip_V03.3mf`: berços vazados nas pontas, em vez de uma parede inteira.

- **Formato:** quadro aberto de barras de 4 mm, com 10 mm de largura, em volta do corte do filtro.
  - A folga é de **1,5 mm por lado**, com vão de 48 × 83 mm, para o filtro deslizar.
  - Os cantos internos são retos, **sem chanfro**.
- **Abas:** duas abas de 8 mm seguram as bordas da face das tomadas. Elas não cobrem nenhuma tomada (as tomadas começam ~10 mm para dentro).
- **Sem fechadura:** os berços **não usam os encaixes de fechadura** das costas do filtro, então servem para qualquer distância entre eles.
- **Fixação, sem parafuso:** o berço fica **pendurado na viga preta do quadro**, que tem 20 mm de largura × 40 mm de altura e um vão de ~4 mm até o tampo.
  - **Gancho em "U" invertido:** a barra de cima (2,0 mm) fica no vão e se apoia em cima da viga.
  - **Braço de trás:** desce **20 mm** pela face de trás da viga.
  - **Encosto:** a parede de trás do berço encosta na face da frente da viga.
  - **Encaixe por baixo:** a viga está livre por baixo e dos lados, então o berço entra por baixo.
  - **Não sai sozinho:** empurrado até o tampo, o berço sobe só ~2 mm, e o braço continua abraçando a viga. Ele não sai ao puxar um plugue nem com uma batida; só desliza ao longo da viga.

**Instalação:**

1. Encaixe os berços **vazios**, um de cada vez, **entre as cantoneiras pretas** que prendem a viga ao tampo (nelas não há vão):
   1. Posicione o berço **embaixo** da viga, com o "U" do gancho alinhado a ela.
   2. Suba até a barra entrar no vão sobre a viga.
   3. Solte: ele se apoia em cima da viga.
2. Ajuste a distância entre os dois berços para ~15 mm de cada ponta do filtro (eles deslizam ao longo da viga).
3. Enfie o filtro pela ponta, deitado de lado, com as tomadas viradas para a bandeja.
4. Para tirar o berço, tire o filtro, levante o berço ~2 mm e desça.

O filtro fica junto da viga, com as tomadas a ~300 mm da borda de trás (~170 mm da bandeja). O fundo dele fica a ~93 mm do tampo.

## Trilho e bandeja

Layout medido embaixo da mesa:

- **Trilhos:** 2 de 800 mm (do meio da mesa até a ponta direita). O eixo do trilho do fundo fica a 30 mm da borda de trás, e o da frente 100 mm à frente dele (a 130 mm da borda).
- **Bandeja:** fundo a 45 mm do tampo, na linha da viga.

| Peça | Medidas (mm) | PLA aprox. | Detalhes |
| --- | --- | --- | --- |
| Segmento de trilho (`rail_segment`) | 200 × 16 × 9,5 | ~23 g | 4 por trilho; 2 parafusos 3,5 × 16 mm de cabeça chata, escareados no fundo do canal |
| Bandeja (`tray_module`) | 180 × 110 × 41 (98 mm úteis) | ~41 g | Só para cabos. **Uma bandeja e seus 2 batentes cabem em um par de segmentos de 200 mm.** Paredes de 1,6 mm com janela em losango, fundo em treliça de 2,0 mm, 4 corrediças de 40 mm, vão de 100 mm para cabos em cada parede, pontas abertas |

**Bandejas por par de trilhos:** cada bandeja fica centrada no seu par de segmentos (frente e fundo), com um clipe travado em cada ponta, a 96 mm do centro do par. Se duas bandejas ficarem em pares vizinhos, basta **um** clipe na emenda entre elas. Em 800 mm cabem até 4 bandejas.

**Conjunto do layout:** 2 trilhos de 800 mm, 2 bandejas, 2 berços e 6 batentes. São **~300 g**, dos quais os trilhos são ~186 g. Para economizar, imprima só os pares onde houver bandeja.

## Como funciona

- **Trilho:** perfil de 16 × 9,5 mm.
  - A face lisa vai no tampo.
  - Os parafusos passam por uma janela de 8,5 mm na abertura do canal e ficam rentes no fundo do canal.
  - Os segmentos encostam ponta com ponta, sem peça de emenda, para o canal ficar livre. Para alinhar, segure a peça de corrediça atravessada na junção enquanto aperta os parafusos.
- **Corrediça:** pescoço de 5,4 mm e cabeça com os lados a 45°, paralelos ao "V" do canal.
  - Folga de 0,3 mm.
  - Pendurada, ela apoia no "V".
  - As pontas são chanfradas para não enganchar na emenda.
- **Clipe:** a cabeça tem 2 cantos arredondados e 2 retos.
  - Entra alinhado ao trilho e gira **no sentido horário**, olhando por baixo.
  - Depois de 1/4 de volta, os cantos retos batem na parede do canal e ele para.
  - O cone de 45° fica a 0,2 mm do "V".
  - A bandeja bate no **puxador**, que fica 4 mm abaixo do trilho.

## Parâmetros principais (`trilho_cabos.py`)

| Parâmetro | Valor | O que é |
| --- | --- | --- |
| `SLOT_W` / `LIP_T` / `CHANNEL_W` | 6,2 / 1,8 / 11 | Canal V-slot 2020 |
| `RAIL_W` / `RAIL_H` / `RAIL_L` | 16 / 9,5 / 200 | Trilho |
| `SLIDER_V_CLEARANCE` / `SLIDER_WALL_CLEARANCE` | 0,3 / 0,3 | Folgas da corrediça (testadas) |
| `CLIP_CLEARANCE` / `HEAD_HALF_L` | 0,2 / 5,1 | Folga do clipe (testada) e meia-largura da cabeça |
| `RUN_L` / `BACK_RAIL_OFFSET` / `RAIL_PITCH` / `TRAY_BOTTOM_D` | 800 / 30 / 100 / 45 | Layout medido na mesa (`RAIL_PITCH` é a largura da bandeja) |
| `TRAY_L` / `TRAY_WALL` / `TRAY_FLOOR` / `SLIDER_SEG_L` | 180 / 1,6 / 2,0 / 40 | Bandeja |
| `STRIP_L` / `STRIP_W` / `STRIP_T` / `STRIP_CLEARANCE` | 240 / 80 / 45 / 1,5 | Filtro (medido por fora) e folga no berço |
| `CRADLE_BAR` / `CRADLE_W` / `CRADLE_LIP` | 4 / 10 / 8 | Berço |
| `BEAM_W` / `BEAM_H` / `BEAM_GAP` / `BEAM_Y` | 20 / 40 / 4 / 350 | Viga do quadro (medida) e posição |
| `HOOK_T` / `HOOK_LIP` / `HOOK_CLEARANCE` | 2,0 / 20 / 0,5 | Barra do gancho, braço de trás e folga na viga |

Para gerar de novo: `cad run modelos\trilho-cabos\trilho_cabos.py` e `cad model export <id> <arquivo> --tolerance 0.02`.

## Impressão

Os arquivos já estão na orientação de impressão:

- **Berço:** deitado, com o quadro na mesa e 10 mm de altura.
- **Clipe:** com o puxador na mesa.
- **Trilho:** deitado, com a face lisa na mesa e o canal para cima.
- **Bandeja:** de pé, com o fundo na mesa.

| Configuração | Valor |
| --- | --- |
| Material | PLA |
| Camada | 0,2 mm |
| Paredes | 3 (2 no trilho e na bandeja, se quiser economizar) |
| Infill | 15% gyroid |
| Suporte | não |
| Brim | não |

## Checagens

- **DFM no STL** (FDM, PLA, 256 × 256 × 256):
  - **Trilho de 200 mm, bandeja e berço:** OK, sem overhang e sem suporte.
  - **Clipe:** OK. Sobram 2 avisos de overhang de ~7 mm², que vêm da malha do cone de 45°; no modelo exato deu 0 mm².
- **Interferência:** OK na montagem da mesa (20 peças: trilhos, 2 bandejas, 6 batentes, viga, filtro e berços) e nos 3MFs de impressão.
- **Checagens de encaixe:** giro do clipe (livre até travar e para ~10° depois), clipe e corrediça pendurados no "V" e bandeja batendo no batente.
- **Não checado:**
  - **Resistência:** não rodei FEA. Com 100 mm de vão, o fundo de 2,0 mm flexiona pouco (bem menos de 1 mm com ~0,5 kg de cabos).
  - **Encaixe do berço v1.3:** ainda não impresso. O vão é o mesmo da v1.2. A v1.1 não entrou porque o filtro tem 45 mm de espessura, a impressão saiu com 41 mm por dentro (desenho: 42) e os chanfros internos travavam a entrada. A largura de 80 mm coube.

## Histórico

- **v1 (2026-12-07):** kit de teste do sistema de trilho, em substituição à `bandeja-cabos` (bandeja colada no tampo).
  - Emenda com chave dentro do canal e bandejas presas com 4 clipes cada. Descartada antes de imprimir.
- **v2 (2026-12-07):** corrediça em "T" na bandeja, com clipes só como batente nas pontas e emenda com pinos de filamento.
- **v2.1 (2026-12-08):** 1ª impressão de teste.
  - **Aprovados:** os pinos (entram justos) e a corrediça (corre solta pela emenda, com folga de 0,3 mm).
  - **Clipes:** os 3 de aperto (0 / 0,2 / 0,4 mm) emperraram no meio do giro.
  - **Correção:** clipes com folga de 0,2 / 0,3 / 0,4 mm e cabeça mais curta (de 10,6 para 10,2 mm).
- **v2.2 (2026-12-08):** 2ª impressão de teste.
  - A folga de 0,2 mm gira até o fim e segura; 0,3 e 0,4 ficam frouxos.
  - **Padrão: 0,2 mm** (`v1/trilho-cabos-clipe.stl`).
- **v3 (2026-12-08):** layout da mesa (800 mm de trilho, 160 mm entre trilhos, fundo a 45 mm), bandeja e berços do filtro. Foco em gastar pouco material:
  - **Trilho:** de 20 para 16 mm, sem pinos, de ~32 para ~23 g por 200 mm.
  - **Bandeja:** de ~97 para ~61 g.
  - **Exportados:** só os berços.
- **v3.1 (2026-12-08):** bandeja só para cabos, de 160 para **100 mm** de largura (98 mm úteis):
  - A treliça do fundo agora vai até a borda.
  - Janelas em losango nas paredes.
  - Peso de ~61 para **~43 g** por módulo.
  - O trilho da frente e o filtro ficam mais perto da parede.
  - O berço não mudou.
- **v3.2 (2026-12-08):** exportados o trilho de 200 mm (STL e 3MF com 4 segmentos) e a bandeja de 100 mm (STL e 3MF).
- **v1.1 (2026-12-08):** bandeja de 200 para **180 mm**, para caber **uma bandeja + 2 batentes em cada par de segmentos de 200 mm**:
  - Peso de ~43 para ~41 g.
  - Entre bandejas vizinhas, um batente só, na emenda.
  - Os outros arquivos não mudaram e foram copiados da `v1`.
- **v1.2 (2026-12-08):** berço do filtro refeito depois da impressão da v1.1, que não coube:
  - O filtro tem **45 mm** de espessura por fora, não 40.
  - A folga foi de 1,0 para **1,5 mm** por lado, porque o vão impresso saiu ~1 mm menor.
  - Os **chanfros dos cantos internos** foram removidos.
  - O berço passou para 76 × 91 × 10 mm e ~11 g. As outras peças não mudaram.
- **v1.3 (2026-12-08):** berço do filtro **encaixado na viga preta do quadro**, sem parafuso:
  - Gancho em "U" invertido: barra de 2,0 mm no vão de ~4 mm e braço de 20 mm atrás da viga. Ele entra por baixo e não sai sozinho.
  - A barra foi afinada de 2,4 para 2,0 mm depois que o vão foi remedido (~4 mm em vez de 5).
  - A primeira versão da v1.3, com aba de 1,8 mm que passava pelo vão de lado, foi substituída antes de ser impressa.
  - O vão do filtro não mudou (48 × 83 mm). As outras peças também não.
- **Teste de ganchos (2026-12-08), em `teste/`:** o berço da v1.3, com braço de 20 mm, **não entra**. Ele é um "U" invertido e só encaixaria vindo por cima da viga, onde há só ~4 mm de vão. A checagem anterior via só a posição final, não o caminho. Para escolher a trava, há duas opções de teste (`trilho-cabos-teste-ganchos.3mf`, ~6 g):
  - **B:** barra de 2 mm × 10 mm que passa no vão, mais uma **trava separada** que sobe por baixo atrás da viga. O ressalto cônico dela prende por pressão no entalhe da ponta da barra (`gancho-b` + `trava-b`).
  - **Giro:** gancho fino de 1,8 × 2,4 mm que entra **deitado** no vão; depois o berço gira 90° para baixo e o braço de 15 mm desce atrás da viga (`gancho-giro`).
  - Os dois caminhos de montagem foram checados no modelo, ângulo por ângulo e posição por posição: sem colisão com viga nem tampo, e os dois seguram quando puxados em direção à bandeja.
- **Resultado do teste de ganchos (2026-12-08):**
  - **As duas opções encaixaram na viga.**
  - Na trava B, a ponta da barra depois do entalhe falhou na impressão: virou uma "ilha" de 2,7 × 2 mm, solta na mesa nos primeiros 4 mm de altura. Lição: não deixar ilhas pequenas no começo da peça.
  - **Escolhido: o gancho que gira.** Segundo teste, mais grosso (`teste/trilho-cabos-teste-gancho-giro-v2.3mf`): barra de 2,0 × 3,0 mm (diagonal de 3,6 mm no vão de ~4 mm) e braço de 5 × 15 mm, as medidas do berço final. Caminho de montagem checado no modelo.
