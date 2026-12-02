# Suporte para batente magnético na porta

Suportes para o batente magnético de porta, já que fita dupla-face não segura no acabamento. São duas peças:

- **Na porta:** a peça redonda (disco preto largo + corpo com ranhuras + ponta de metal). Tem duas versões, o clipe e o anel.
- **No rodapé:** a contraparte (base preta de 5 cm + haste cônica + bola de metal), presa pelo suporte de rodapé.

| Versão | Arquivo | Fixação |
|---|---|---|
| **Suporte de rodapé** (contraparte) | `suporte-batente-porta-parede.stl` | 2 parafusos de madeira pequenos (3,5 × 16 mm) no rodapé |
| **Clipe** (recomendada) | `suporte-batente-porta-clipe.stl` | Encaixe por pressão na borda de baixo da porta, sem furar |
| **Anel** | `suporte-batente-porta-anel.stl` | 3 parafusos de madeira 3,5 mm (ou fita VHB / cola de montagem na face de trás) |
| Teste do clipe | `suporte-batente-porta-clipe-teste.stl` | Fatia de 10 mm só do "U", para testar o aperto antes de imprimir o clipe inteiro |

## Medidas usadas

Peça da porta:

- Disco preto largo (A): **50 mm** de diâmetro
- Corpo com ranhuras (B): **35 mm** de diâmetro
- Altura total da peça (C): 20 mm
- Espessura do disco preto: **4 mm (estimada, não medida)**
- Porta: **35 mm** de espessura, vão até o chão de **5 mm**

Peça do rodapé:

- Base preta: **50 mm** de diâmetro, borda com **10 mm** de espessura
- Degrau onde nasce a haste: **35 mm** de diâmetro
- Altura total: 80 mm; bola: Ø 20 mm
- Rodapé de **madeira**, **65 mm** de altura

## Como funciona

**Clipe:** um "U" que abraça a borda inferior da porta. A parte de 3 mm passa por baixo da porta (sobram ~2 mm até o chão). No braço do lado da peça há um rebaixo onde o disco preto entra, virado para a porta; o corpo passa por um furo e fica com a ponta de metal para fora. O disco fica preso entre o clipe e a porta. No outro braço, uma nervura faz o aperto.

Montagem: encaixe a peça no rebaixo do clipe e depois empurre o clipe de baixo para cima na borda da porta.

**Suporte de rodapé:** anel redondo que prende a borda da base de 5 cm contra o rodapé, com duas abas finas (4 mm) para os parafusos. A base entra num rebaixo pelo lado do rodapé e a haste com a bola passa pelo furo de Ø 35,6 mm. Só o anel tem a espessura da borda da base (12,1 mm); as abas ficam encostadas no rodapé, o que deixa a peça leve e permite parafusos curtos.

Montagem: encaixe a peça no suporte (base no rebaixo, bola para fora pela frente). Abra a porta até a peça da porta grudar na bola, encoste o suporte no rodapé e marque os furos nessa posição. Assim a altura e o alinhamento saem certos sem medir. Se preferir medir, o centro do furo fica a **32,3 mm do chão** (altura da peça da porta no clipe: vão 5 − ponte 3 + 30,3 mm), e o fundo do anel fica a 3,5 mm do chão. Faça furo-guia de 2 mm no rodapé, para a madeira não rachar.

**Anel:** anel de 80 mm com rebaixo para o disco do lado da porta e furo para o corpo na frente. Três furos escareados (cabeça do parafuso fica embutida).

## Dimensões finais

- Clipe: 44 × 61 × 62 mm (espessura × altura na porta × largura ao longo da borda). Centro da peça a ~27 mm acima da borda de baixo da porta.
- Anel: Ø 80 × 6,1 mm.
- Suporte de rodapé: 82 × 57,6 × 12,1 mm (largura com as abas × altura × espessura do anel). Anel Ø 57,6 mm; abas de 22 mm de altura e 4 mm de espessura. Ocupa de 3,5 a 61,1 mm de altura no rodapé de 65 mm.

## Parâmetros principais

Clipe (`suporte-batente-porta-clipe.scad`):

- `door_t` — espessura da porta (35)
- `grip` — quanto a nervura aperta a porta (1,0 mm). Se ficar frouxo, aumente para 1,5; se não entrar, reduza para 0,5.
- `bridge_t` — espessura da parte que passa sob a porta (3 mm; precisa ser menor que o vão)
- `disk_t` — espessura do disco preto (4 mm, **conferir**)
- `width` — largura do clipe ao longo da borda (62 mm)
- `test_fit` — `true` gera só a fatia de teste

Anel (`suporte-batente-porta-anel.scad`): `disk_t`, `plate_d`, `screw_d`, `head_d`, `screw_count`.

Suporte de rodapé (`suporte-batente-porta-parede.scad`):

- `flange_t`: espessura da borda da base (10 mm)
- `clamp`: aperto da base contra o rodapé (0,3 mm)
- `front_t`: lábio da frente que segura a base (2,4 mm)
- `ring_wall`: parede do anel em volta da base (3,5 mm)
- `tab_t`, `tab_h`, `plate_w`: espessura (4), altura (22) e largura total (82) das abas
- `screw_dx`, `screw_d`, `head_d`: posição e tamanho dos furos dos parafusos
- `axis_h`: altura do eixo acima do chão (32,3 mm; só referência)

Ex.: `openscad -o clipe.stl -D "grip=1.5" -D "disk_t=3.5" suporte-batente-porta-clipe.scad`

## Impressão

**Clipe**

- Orientação: **em pé, com o perfil em "U" deitado na mesa** (como o STL já vem). Assim as camadas seguem o "U" e o braço flexiona sem rachar entre camadas.
- Material: **PETG de preferência** (flexiona sem quebrar e não afrouxa com o tempo); PLA funciona com aperto um pouco menor.
- Altura de camada 0,2 mm, 4 paredes, infill 40% gyroid
- Suporte: não (os furos têm formato de gota com topo plano)
- **Brim: sim**, 5 mm — a área de contato com a mesa é pequena para 62 mm de altura
- Imprima antes a fatia de teste (`-clipe-teste.stl`, ~10 min) e encaixe na porta para conferir o aperto.

**Anel**

- Orientação: frente para baixo (como o STL já vem), rebaixo para cima
- PLA ou PETG, 0,2 mm, 3 paredes, infill 30% gyroid, sem suporte, sem brim

**Suporte de rodapé**

- Orientação: **lado do rodapé na mesa** (como o STL já vem). As abas ficam deitadas na mesa, o encosto no rodapé sai plano e a frente sai lisa.
- **Suporte: sim, só dentro do rebaixo**, embaixo do lábio que segura a base. No Bambu Studio: suporte tree (auto), "somente na mesa". Ele fica escondido depois de montado e sai pelo lado de trás.
- PLA, 0,2 mm, 3 paredes, infill 30% gyroid, sem brim
- Parafusos: 2 parafusos de madeira **3,5 × 16 mm** (ou 3 × 12 mm), cabeça chata. A cabeça fica embutida na aba.
- Checagem de DFM (`cad stl dfm`): **OK**, sem overhang abaixo de 45° e parede mínima de 1,9 mm. O único aviso é o lábio sobre o rebaixo (vão de 15 mm), que é resolvido pelo suporte acima.

## Histórico

- v1 (2026-11-18): anel com parafusos e clipe por pressão.
- v1.1 (2026-12-01): suporte de rodapé para a contraparte (base + bola), com 2 parafusos. Versões no mesmo dia:
  - placa retangular inteira de 12,1 mm, apoiada no chão, impressa com a frente na mesa (descartada: grossa demais);
  - anel com laterais retas até o chão e abas finas, impresso em pé (descartada: a parte de baixo devia ser redonda);
  - **atual:** anel redondo + abas finas arredondadas, impresso com o lado do rodapé na mesa.
