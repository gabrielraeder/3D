# Trilho de cabos (embaixo da mesa)

Sistema de trilho impresso para organizar os cabos embaixo da mesa:

- **Trilhos** parafusados no tampo, com o canal virado para baixo.
- **Bandejas** que entram pela ponta do trilho, deslizam e ficam penduradas por uma corrediça em "T".
- **Clipes de 1/4 de volta** travados nas pontas do trilho, que servem de **batente** para as bandejas não escaparem.

O canal é igual ao do perfil de alumínio **V-slot 2020**: abertura de 6,2 mm, abas de 1,8 mm, "V" de 45° e canal de 11 mm. Os clipes e as corrediças também servem num perfil de alumínio.

![preview](preview.png)

**Ferramenta:** text-to-cad (build123d), porque são peças que encaixam, deslizam e travam, e dava para checar o giro e as folgas no modelo. Fonte: `trilho_cabos.py`.

> **Estado:** este é o **kit de teste**. O trilho de 240 mm já está no script (`rail_segment`), mas não foi exportado. A bandeja ainda não foi desenhada: falta o comprimento coberto pelos trilhos e a distância entre o trilho da frente e o do fundo.

## Kit de teste

**Arquivo para imprimir:** `trilho-cabos-kit-teste.3mf`. Ele já traz todas as peças arrumadas e orientadas, numa área de 105 × 76 mm, com ~30 g de PLA.

| Peça | STL avulso | Qtd. | Medidas (mm) |
| --- | --- | --- | --- |
| Trilho de teste | `trilho-cabos-trilho-teste.stl` | 2 | 60 × 20 × 9,5 |
| Peça com corrediça (pedaço do topo de uma bandeja) | `trilho-cabos-corredica-teste.stl` | 1 | 40 × 30 × 9,3 |
| Clipe com aperto 0 mm (1 furinho) | `trilho-cabos-clipe-p0.stl` | 1 | 24 × 11 × 10 |
| Clipe com aperto 0,2 mm (2 furinhos) | `trilho-cabos-clipe-p2.stl` | 1 | 24 × 11 × 10 |
| Clipe com aperto 0,4 mm (3 furinhos) | `trilho-cabos-clipe-p4.stl` | 1 | 24 × 11 × 10 |
| Pinos da emenda | *não imprime*: 2 pedaços de **filamento 1,75 mm × 18 mm** | 2 | |

### O que testar

1. **Emenda:** enfie os 2 pinos de filamento nos furos de um trilho e encaixe o outro trilho, ponta com ponta. As faces devem ficar alinhadas.
2. **Corrediça:** com o canal virado para baixo, como vai ficar na mesa, entre com a peça pela ponta e deslize até o outro trilho, passando pela emenda.
   - Ela deve correr sem prender e ficar pendurada sem cair.
3. **Clipe/batente:** encaixe o clipe na abertura com o puxador **alinhado ao trilho** e gire **no sentido horário**, olhando por baixo, até parar (1/4 de volta).
   - Travado, o puxador fica atravessado no trilho.
   - Teste os 3 e me diga qual ficou firme sem precisar forçar.

**Se algo ficar justo ou folgado demais,** me diga o quê. As folgas são parâmetros e muda um número só:

- corrediça: `SLIDER_V_CLEARANCE` e `SLIDER_WALL_CLEARANCE`;
- clipe: `PRELOADS`;
- pinos: `PIN_HOLE_D`.

## Como funciona

- **Trilho:** perfil de 20 × 9,5 mm.
  - A face lisa (a que fica na mesa da impressora) vai no tampo.
  - Os parafusos são de madeira, **3,5 × 16 mm de cabeça chata**. Eles passam por uma janela de 8,5 mm na abertura do canal e ficam escareados e rentes no fundo do canal, sem atrapalhar a corrediça.
  - O segmento de 240 mm leva 3 parafusos, a 25 mm de cada ponta e no meio.
- **Emenda:** os segmentos encostam ponta com ponta e se alinham por 2 pinos de filamento, um em cada lateral (furos em gota com 10 mm de profundidade). Assim o canal fica livre para as bandejas passarem.
- **Corrediça:** pescoço de 5,4 mm e cabeça com os lados a 45°, paralelos ao "V" do canal.
  - Folga de 0,3 mm no "V" e nas paredes.
  - Pendurada, ela apoia no "V", e a aba da bandeja fica a ~0,8 mm do trilho.
  - As pontas são chanfradas (1,5 mm) para não enganchar na emenda.
- **Clipe:** a cabeça tem 2 cantos arredondados e 2 retos.
  - Ela entra alinhada ao trilho e só gira no sentido horário.
  - Depois de 1/4 de volta, os cantos retos batem na parede do canal e ele para.
  - O cone de 45° da cabeça encosta nas abas, com o aperto de cada variante.
  - A aba da bandeja bate no **puxador**, que fica 4 mm abaixo do trilho.

## Parâmetros principais (`trilho_cabos.py`)

| Parâmetro | Valor | O que é |
| --- | --- | --- |
| `SLOT_W` / `LIP_T` / `CHANNEL_W` | 6,2 / 1,8 / 11 | Canal V-slot 2020 (do desenho do perfil) |
| `RAIL_W` / `RAIL_H` / `RAIL_L` | 20 / 9,5 / 240 | Trilho |
| `PIN_HOLE_D` / `PIN_HOLE_DEPTH` | 2,0 / 10 | Furos dos pinos (filamento de 1,75 mm) |
| `SCREW_D` / `SCREW_HEAD_D` / `ACCESS_D` | 3,8 / 7,5 / 8,5 | Furo, escareado e janela do parafuso |
| `SLIDER_V_CLEARANCE` / `SLIDER_WALL_CLEARANCE` | 0,3 / 0,3 | Folgas da corrediça |
| `PRELOADS` | 0 / 0,2 / 0,4 | Aperto dos clipes de teste |

Para gerar de novo: `cad run modelos\trilho-cabos\trilho_cabos.py` e `cad model export <id> <arquivo> --tolerance 0.02`.

## Impressão

Os arquivos já estão na orientação de impressão:

- **Trilho:** deitado, face lisa na mesa e canal para cima. A parte de baixo das abas é inclinada a 45° e imprime sem suporte.
- **Corrediça:** com a placa na mesa e o "T" para cima.
- **Clipe:** com o puxador na mesa e a cabeça para cima.

| Configuração | Valor |
| --- | --- |
| Material | PLA |
| Camada | 0,2 mm (0,16 mm se quiser o canal mais liso) |
| Paredes | 3 |
| Infill | 30% gyroid |
| Suporte | não |
| Brim | não |

## Checagens

- **DFM** (STL, FDM, PLA, 256 × 256 × 256): **OK nos 5 STLs**.
  - Os clipes mostram 3 avisos de overhang que somam ~7 mm². Eles vêm da malha do cone de 45° da cabeça, facetada um pouco abaixo de 45°. No modelo exato, a checagem deu 0 mm². A A1 imprime sem suporte.
  - Os clipes de aperto 0,2 e 0,4 têm uma borda de ~0,8 mm na cabeça. Fica dentro do mínimo.
- **Interferência:** OK no kit montado (2 trilhos com pinos, corrediça na emenda e 2 batentes) e no layout de impressão.
- **Checagens de encaixe** (script de medição no modelo):
  - **Giro do clipe:** livre no sentido horário até travar, e bate na parede se passar.
  - **Corrediça pendurada:** encosta no "V" depois de descer 0,3 mm, sem prender.
  - **Batente:** a bandeja bate no clipe.
- **Não checado:**
  - Atrito e folga reais. É para isso que serve o kit de teste.
  - Resistência. Não rodei FEA. A carga são fontes e cabos (poucos kg no total), e a parte mais fraca deve ser a camada do pescoço da corrediça e do pino do clipe. Pela conta, eles aguentam dezenas de kg.

## Histórico

- **v1 (2026-12-07):** kit de teste do sistema de trilho, em substituição à `bandeja-cabos` (bandeja colada no tampo).
  - Emenda com chave dentro do canal e bandejas presas com 4 clipes cada. Descartada antes de imprimir.
- **v2 (2026-12-07):** corrediça em "T" na bandeja, com clipes só como batente nas pontas e emenda com pinos de filamento nas laterais.
