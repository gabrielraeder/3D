# Porta-cânfora (pote ventilado com tampa de encaixe)

Potinho Ø23 × 15 mm (v2) para uma pedra de cânfora de ~1 cm, com furos na lateral, no fundo e na tampa para o vapor sair.

A trava da tampa segue a ideia do **Silikat-Dose Mini** (`projetos/Silikat-Dose.3mf`): **sem rosca**, encaixe por pressão. O gargalo tem um sulco e a tampa tem 5 linguetas flexíveis com um calombo que cai no sulco ("clique"). O original é feito para vase mode e não tem furos de verdade. Aqui as peças são impressas normalmente, e as fendas dos lados de cada lingueta dão a flexibilidade que a parede fina do original dava. Os furos seguem o estilo do Beast Lab (`projetos/Desiccate_Holder_For_Bags_Beast_Lab.3mf`).

![preview](preview.png)

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `porta_canfora.py` | Fonte paramétrica (text-to-cad / build123d): modelos `pot`, `lid` e `assembly` |
| `porta-canfora-v2-pote.stl` | **v2 (atual)**: pote Ø23, já na orientação de impressão |
| `porta-canfora-v2-tampa.stl` | **v2 (atual)**: tampa Ø23, já na orientação de impressão (de cabeça para baixo) |
| `porta-canfora-pote.stl`, `porta-canfora-tampa.stl` | v1 (Ø20), mantidos como histórico |
| `preview.png` | Montagem fechada (v2) |
| `preview-v1.png` | Montagem fechada (v1) |

**Ferramenta:** text-to-cad. São duas peças que encaixam, e assim dá para checar a interferência e a folga da trava.

## Dimensões (v2)

- Fechado: **Ø23 × 15 mm**. Pote: 13,8 mm de altura. Tampa: 6,5 mm (placa de 1,2 mm + saia de 5,3 mm).
- Parede do pote: 1,2 mm. Fundo: 1,2 mm.
- Abertura do gargalo: Ø17,7 mm (passa até a diagonal de um cubo de 1 cm, ~14,1 mm). Interior do corpo: Ø20,6 mm.
- Ventilação:
  - Lateral: 18 fendas de 2 × 4,4 mm com topo em ponta de 45°.
  - Fundo e tampa: 19 furos hexagonais de 2,25 mm entre faces em cada.

## Parâmetros principais (`porta_canfora.py`)

| Parâmetro | Valor | Para que serve |
| --- | --- | --- |
| `OUTER_D`, `TOTAL_H` | 23, 15 mm | Tamanho externo |
| `SNAP_INTERFERENCE` | 0,25 mm | Quanto a lingueta precisa abrir para passar. **Tampa dura demais → diminua; frouxa → aumente** |
| `SKIRT_T` | 0,9 mm | Espessura da saia/linguetas. Mais fina = mais flexível |
| `CLEARANCE` | 0,2 mm | Folga radial entre saia e gargalo |
| `TAB_COUNT`, `TAB_ARC_DEG` | 5, 22° | Número e largura das linguetas |
| `SLOT_W`, `SLOT_COUNT` | 2 mm, 18 | Fendas laterais |
| `HEX_R`, `HEX_PITCH` | 1,3, 3,4 mm | Furos do fundo e da tampa |

Para gerar a v1 de novo: `OUTER_D = 20`, `TAB_ARC_DEG = 25`, `SLOT_COUNT = 16`.

Para gerar de novo: `cad run modelos\porta-canfora\porta_canfora.py` e depois `cad model export <id> <arquivo>.stl --tolerance 0.02`.

## Orientação na mesa

- **Pote:** em pé, fundo na mesa.
- **Tampa:** de cabeça para baixo, placa com furos na mesa e linguetas para cima. O STL já vem assim.

Nenhuma das duas precisa de suporte.

## Checagens

- `cad model interference` na montagem: OK, as peças não se sobrepõem. Com a tampa fechada, o calombo fica ~0,07 mm do sulco.
- `cad stl dfm` (FDM, PLA, 256³) nos STLs da v1 e da v2: **OK, 0 avisos**, 0 mm² de overhang abaixo de 45°, sem suporte.
- Desvios conscientes das regras do CLAUDE.md:
  - Saia da tampa com 0,9 mm (regra: 1,2 mm). É de propósito: com 1,2 mm a lingueta fica rígida demais para flexionar 0,25 mm sem trincar.
  - A borda do pote afina para ~1,05 mm no chanfro de entrada.
- As faces de retenção (sulco e calombo) e o degrau interno do gargalo ficaram a ~50°, não a 45°. Assim a malha não cai abaixo de 45° por arredondamento.

## Impressão sugerida

- Material: PLA (ver aviso abaixo)
- Altura de camada: 0,2 mm (0,12–0,16 mm deixa o calombo e o sulco mais definidos)
- Paredes: 3
- Infill: 30% gyroid (as paredes são quase todas perímetro mesmo)
- Suporte: não
- Brim: não, mas a peça é pequena: limpe bem a mesa

**Teste:** imprima um par e teste o encaixe. Se a tampa ficar dura, trincar a lingueta ou soltar fácil demais, ajuste `SNAP_INTERFERENCE` em passos de 0,05 mm.

**Cânfora e plástico:** não confirmei se o vapor de cânfora amolece o PLA com o tempo. Se a peça ficar pegajosa ou deformar, reimprima em PETG.

## Histórico

- v1 (2026-11-29): Ø20 × 15 mm, primeira versão de teste. A trava ficou boa, mas a pedra de cânfora entrava forçada pelo gargalo de Ø14,7 mm.
- v2 (2026-11-29): diâmetro +3 mm (Ø23; gargalo Ø17,7 mm), mesma altura e mesma trava. 18 fendas laterais (eram 16), linguetas de 22° (eram 25°) para manter ~4 mm de largura e a mesma flexibilidade.
