# Trilho de cabos (embaixo da mesa)

Sistema impresso para organizar os cabos embaixo da mesa:

- **Trilhos** parafusados no tampo, com o canal virado para baixo.
- **Bandejas** que entram pela ponta do trilho, deslizam e ficam penduradas por corrediças em "T".
- **Clipes de 1/4 de volta** travados no trilho, que servem de **batente** para as bandejas não escaparem.
- **Berços do filtro de linha:** seguram o filtro de lado, com as tomadas viradas para a bandeja.

O canal é igual ao do perfil de alumínio **V-slot 2020**: abertura de 6,2 mm, abas de 1,8 mm, "V" de 45° e canal de 11 mm. Os clipes e as corrediças também servem num perfil de alumínio.

![preview](v1.5/preview.png)

**Ferramenta:** text-to-cad (build123d), porque são peças que encaixam, deslizam e travam, e dava para checar o giro, as folgas e a interferência no modelo. Fonte: `trilho_cabos.py`.

> **Estado (2026-12-08):** todas as peças foram exportadas. Diretriz: gastar o mínimo de material.

## Organização da pasta

```
trilho-cabos/
├── trilho_cabos.py   ← fonte paramétrica (gera a versão atual)
├── README.md
├── v1.5/             ← ATUAL: arquivos finais + previews (inclui a bandeja de rede para modem e nobreak)
├── v1.4/             ← berço com gancho que gira na viga do quadro, sem parafuso
├── v1.3/             ← INVÁLIDA: o berço dela não entra na viga (ver Histórico)
├── v1.2/             ← berço para filtro de 45 mm, parafusado no tampo
├── v1.1/             ← bandeja de 180 mm; berço pequeno demais (filtro de 40 mm)
├── v1/               ← versão anterior (bandeja de 200 mm, sem espaço para batente num par de trilhos)
└── teste/            ← kit de teste já impresso (trilho de 20 mm com pinos, corrediça)
```

Cada versão tem o conjunto completo: os arquivos que não mudaram foram copiados da versão anterior. Os arquivos de `teste/` saíram de uma versão anterior do script, com trilho de 20 mm e pinos de emenda. O canal é o mesmo, então as folgas aprovadas valem para a `v1.5`. A peça de corrediça de teste serve de gabarito de alinhamento nas emendas.

## Arquivos para imprimir

| Peça | Arquivo | Qtd. | Medidas (mm) | PLA aprox. |
| --- | --- | --- | --- | --- |
| Segmento de trilho | `v1.5/trilho-cabos-trilhos-x4.3mf` (4 segmentos = 1 trilho de 800 mm; imprima 2×) ou `v1.5/trilho-cabos-trilho-200.stl` | 8 | 200 × 16 × 9,5 | ~23 g cada |
| Bandeja | `v1.5/trilho-cabos-bandeja.3mf` ou `v1.5/trilho-cabos-bandeja.stl` | 1 por par de segmentos (2 no layout) | 180 × 110 × 41 | ~41 g cada |
| Berço do filtro | `v1.5/trilho-cabos-bercos-filtro.3mf` (os 2 na mesa) ou `v1.5/trilho-cabos-berco-filtro.stl` | 2 | 87 × 93 × 10 | ~13 g cada; **4 paredes e 100% de infill** |
| Clipe/batente | `v1.5/trilho-cabos-clipes-x10.3mf` (10 na mesa: o layout completo) ou `v1.5/trilho-cabos-clipe.stl` | 2 por par de trilhos, nas pontas de cada bandeja; entre 2 bandejas vizinhas, 1 na emenda (6 no layout) | 24 × 11 × 10 | ~1,5 g |

| Bandeja de rede (2 andares) | `v1.5/trilho-cabos-bandeja-rede.3mf` ou `.stl` | 1 | 180 × 122 × 108 | ~108 g |
| Prateleira da bandeja de rede (opcional) | `v1.5/trilho-cabos-prateleira-rede.3mf` ou `.stl` | 0 ou 1 | 180 × 117 × 8,4 | ~27 g |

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
- **Fixação, sem parafuso:** o berço fica **pendurado na viga preta do quadro**, que tem 20 mm de largura × 40 mm de altura e um vão de ~5 mm até o tampo.
  - **Gancho que gira**, numa das bordas do berço:
    - Uma barra de **3,3 × 3,3 mm com os cantos chanfrados** (0,9 mm) passa no vão sobre a viga. O chanfro deixa a barra grossa e ainda permite girar no vão: o "diâmetro de giro" é de 3,6 mm.
    - Um braço desce **15 mm** atrás da viga, com reforço triangular: 10 mm de espessura junto à barra, afinando até 5 mm.
  - **Encosto:** a parede de trás do berço encosta na face da frente da viga.
  - **Calço:** corre ao longo de todo o topo do berço e chega a ~0,4 mm do tampo. O berço não sobe nem balança.
    - No lado do gancho, a quina de cima do calço tem um chanfro de 1,5 mm, para não bater no tampo durante o giro.
  - **Não sai sozinho:** o berço não tem como subir além do calço, e o braço continua atrás da viga. Ele não sai ao puxar um plugue nem com uma batida; só desliza ao longo da viga.

**Instalação:**

1. Encaixe os berços **vazios**, um de cada vez, **entre as cantoneiras pretas** que prendem a viga ao tampo (nelas não há vão):
   1. Segure o berço **deitado** embaixo do tampo, do lado da bandeja, com o gancho "de lado" (achatado no vão).
   2. Deslize o gancho pelo vão por cima da viga até o braço passar do outro lado.
   3. **Gire o berço 90° para baixo**, em volta da própria barra, com ela **apoiada na viga** (a quina da barra rola sobre a viga e levanta ~0,3 mm, o suficiente). O braço desce atrás da viga e o corpo do berço fica em pé na frente. Com o calço alto, não dá para girar com a barra levantada no meio do vão.
   4. Solte: ele assenta em cima da viga.
   - Deitado, o berço ocupa ~90 mm ao longo da viga: gire longe das cantoneiras e do outro berço.
2. Ajuste a distância entre os dois berços para ~15 mm de cada ponta do filtro (eles deslizam ao longo da viga).
3. Enfie o filtro pela ponta, deitado de lado, com as tomadas viradas para a bandeja.
4. Para tirar o berço, tire o filtro e faça o caminho inverso: levante ~1 mm, gire o berço para deitar e puxe o gancho pelo vão.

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

## Bandeja de rede (modem e nobreak)

Para o **modem Huawei** da Ligga (160 × 110 × 40 mm, com antenas articuladas nas quinas de trás, que somam 30 mm de cada lado) e o **nobreak de modem** Marsriva (115 × 85 × 40 mm, 300 g). Ela usa os mesmos trilhos (eixos a 100 mm), as mesmas corrediças e os mesmos clipes.

- **Paredes por fora dos trilhos** (118 mm úteis): em cada ponta, uma ponte com escora a 45° leva a corrediça até o trilho.
- **Dois andares:** o fundo fica a **112 mm** do tampo. À meia altura, apoios a 45° em cada parede seguram a **prateleira opcional**, que desliza pela ponta.
  - **Trava da prateleira:** cada apoio tem um ressalto de 1 mm, com rampas, no meio do comprimento, e a prateleira tem um rebaixo embaixo de cada borda.
    - **Para pôr:** ela sobe 1 mm ao passar pela rampa e encaixa com um clique.
    - **Para tirar:** levante a borda da frente ~1 mm e puxe.
  - **Sem prateleira:** o modem fica no fundo, com bastante ar em cima.
  - **Com prateleira:** o modem fica em cima (~22 mm de ar até o tampo, para a ventilação de cima dele) e o nobreak no fundo (5 mm de ar até a prateleira). O cabo entre os dois fica curto.
- **Antenas para fora:** as pontas da bandeja são abertas, só com uma borda de 6 mm no fundo. As bases das antenas passam para fora e as antenas giram **para baixo**, abaixo da mesa.
- **Cabos e LEDs:** há um vão em cima (aberto até a prateleira) e outro embaixo (laterais a 45°) em cada parede. Os cabos saem por trás e os LEDs ficam visíveis na frente.
- **Posição no layout:** a bandeja de rede fica no par 1, o par 2 fica livre e as bandejas de cabos ficam nos pares 3 e 4. São 5 clipes por trilho (10 no total).
- **O nobreak na bandeja de cabos normal:** cabe na planta, mas fica no limite da altura. Com 40 mm de altura, ele ficaria a ~3 mm do tampo, passando entre os trilhos (84 mm de vão) por causa das quinas arredondadas. Testar quando a bandeja de cabos estiver impressa; se raspar, use a prateleira.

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
| `BEAM_W` / `BEAM_H` / `BEAM_GAP` / `BEAM_Y` | 20 / 40 / 5,0 / 350 | Viga do quadro e posição (vão: 5 mm medido no início, confirmado pelo 3º teste) |
| `HOOK_T` / `HOOK_W` / `HOOK_CHAMFER` | 3,3 / 3,3 / 0,9 | Barra do gancho (diâmetro de giro de 3,6 mm) |
| `HOOK_LIP` / `HOOK_LIP_W` / `HOOK_ARM_ROOT` | 15 / 5 / 10 | Braço atrás da viga e reforço |
| `CALCO_REACH` / `CALCO_EDGE_CHAMFER` | 4,6 / 1,5 | Calço contínuo (altura acima da viga) e chanfro no lado do gancho |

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
| Paredes | 3 (2 no trilho e nas bandejas, se quiser economizar); **4 no berço do filtro** |
| Infill | 15% gyroid; **100% no berço do filtro**, porque o gancho tem só 3 mm de largura e precisa sair maciço |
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
  - **Berço v1.4:** ainda não impresso completo. O gancho é igual ao do 3º teste, que deu certo. O calço contínuo, 1 mm mais alto, foi checado só no modelo: o giro fica livre para vãos de 4,9 a 5,0 mm. Se ele bater no tampo ao girar, baixe `CALCO_REACH`. O vão é o mesmo da v1.2. A v1.1 não entrou porque o filtro tem 45 mm de espessura, a impressão saiu com 41 mm por dentro (desenho: 42) e os chanfros internos travavam a entrada. A largura de 80 mm coube.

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
- **Berço com gancho que gira (2026-12-08):**
  - Barra de 2,0 × 3,0 mm no vão.
  - Braço de trás com **reforço triangular**: 10 mm de espessura junto à barra, afinando até 5 mm na ponta. O reforço fica do lado de fora, que não passa pelo vão.
  - Sem cantos arredondados no gancho: exigiriam medida exata das quinas da viga.
  - Imprimir com 4 paredes e 100% de infill.
- **v1.4 (2026-12-08):** berço do filtro com **gancho que gira**, a ideia do Gabriel, validada em três testes de gancho:
  - Barra de **3,3 × 3,3 mm com chanfros de 0,9 mm** (testada no 3º teste).
  - Braço de 15 mm com reforço triangular (10 para 5 mm).
  - **Calço contínuo** por todo o topo, 1 mm mais alto que no teste e na largura inteira, a pedido do Gabriel depois do 3º teste. Tem chanfro de 1,5 mm no lado do gancho para girar sem bater no tampo.
  - O vão sobre a viga passou a valer 5 mm.
  - A primeira exportação da v1.4 (barra de 2,2 × 3,2 mm, sem calço) foi substituída antes de ser impressa.
  - Imprimir com 4 paredes e 100% de infill.
  - A `v1.3` fica marcada como **inválida**: o berço dela é um "U" invertido que não entra na viga.
- **3º teste do gancho (2026-12-08), `teste/trilho-cabos-teste-gancho-giro-v3.3mf`:** mesmo toco dos testes anteriores, recortado do berço novo:
  - Barra de **3,3 × 3,3 mm com chanfros de 0,9 mm**: +55% de área e o mesmo "diâmetro de giro" (3,6 mm) do teste aprovado.
  - Braço com reforço triangular.
  - **Calço** junto à viga, a 0,4–0,6 mm do tampo. O berço completo tem outro calço na ponta da frente.
  - Caminho de montagem checado no modelo com vão de 4,0 e 4,2 mm. A `v1.4` exportada ainda tem a barra antiga (2,2 × 3,2 mm, sem calços).
- **3º teste do gancho: aprovado.** O Gabriel pediu o calço 1 mm mais alto, contínuo e na largura inteira (aplicado na v1.4).
- **v1.5 (2026-12-09):** **bandeja de rede de dois andares** com **prateleira opcional**, para o modem e o nobreak.
  - Paredes por fora dos trilhos, pontes com escoras finas a 45°, apoios a 45° com a ponta achatada, vãos de cabo nos dois andares e pontas abertas para as antenas.
  - Caminho da prateleira checado no modelo: desliza sem bater e apoia nos apoios.
  - Avisos de ponte de 20 mm (topo do vão de baixo) e de 8,6 mm (escoras), dentro do limite das regras deste projeto.
  - Opções descartadas: duas bandejas de rede separadas (mais material e dois pares de trilho) e aparelhos de pé (~160 mm de profundidade, com os cabos e a fibra saindo para cima).
  - 3MF com 10 clipes para o layout completo. As outras peças foram copiadas da v1.4.
  - **Trava da prateleira (adicionada no mesmo dia, antes de imprimir):** ressalto de 1 mm em cada apoio e rebaixo embaixo da prateleira, com 0,3 mm de folga. Os arquivos da v1.5 foram substituídos.
    - **Checado no modelo:** encaixada, não interfere. Empurrada 2 mm sem levantar, bate no ressalto. Levantada 1 mm, desliza livre.
