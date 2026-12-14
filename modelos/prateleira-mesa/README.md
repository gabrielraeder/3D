# Prateleira basculante embaixo da mesa

Andar de baixo, sob o tampo, para o modem, o nobreak e os cabos. Cada placa de MDF tem dobradiça atrás e trava na frente. Ao soltar a trava, a frente desce e a placa inclina até um **batente de 60°**, como as calhas de cabo que abaixam.

- **Aparelhos:** ficam presos por **pinos** encaixados em furos de 4 mm no MDF, na frente de cada aparelho. Assim não escorregam nem puxam os cabos e a fibra quando a placa inclina.
- **Fibra:** entra pelo vão de trás. Deixe folga, porque o modem desce junto com a placa.

**Ferramenta:** text-to-cad (build123d). É um mecanismo (dobradiça, batente e trava), e o giro foi conferido no modelo grau a grau.

> **Estado (2026-12-14):** **opção B exportada** (`v1/`). O kit de teste e o teste do trinco foram aprovados (encaixe no MDF e trinco). Ainda não testadas impressas: o batente de 60° da dobradiça e a gravidade real com tudo montado.

## Arquivos para imprimir (opção B, `v1/`)

Cada placa tem um projeto pronto do Bambu Studio em `../../projetos/`. Configuração: Voolt3D PLA, 0,20 mm Standard, Textured PEI, 3 paredes, gyroid 15% e brim de 3 mm. Abra em **Arquivo → Abrir projeto**.

| Placa | Peças | Tempo | PLA |
| --- | --- | --- | --- |
| `prateleira-placa-1-suportes` | 6 meio-suportes de dobradiça (3 esquerdos, 3 direitos), deitados | 1 h 50 | 47 g |
| `prateleira-placa-2-cantos-pinos` | 6 cantos de trás (3 esq., 3 dir.) e 4 pinos de aparelho | 1 h 06 | 24 g |
| `prateleira-gabarito` | gabarito de furação (2 metades). **Imprima 1**: serve para as 3 portinholas | 37 min | 17 g |
| `prateleira-placa-3-bordas` | 3 bordas da frente | 1 h 09 | 32 g |
| `prateleira-placa-4-trava` | 3 pilares da trava (deitados) e 3 alavancas | 1 h 14 | 26 g |
| **Total** | | **~5 h 55** | **~146 g** |
| `prateleira-placa-pinos` (opcional) | só os 4 pinos de aparelho, para reimprimir | 16 min | ~4 g |
| `prateleira-placa-uma-portinhola` (alternativa) | **uma portinhola completa**: 2 meio-suportes, 2 cantos, borda, pilar, alavanca e 2 pinos (o gabarito é à parte) | 1 h 52 | ~43 g |

Os STLs de cada peça, já na orientação de impressão, ficam em `v1/prateleira-<peça>.stl`.

**Compre ou separe:**
- 3 placas de MDF de 15 × 21 cm, 3 mm (as do gaveteiro).
- 21 parafusos 3,5 × 16 de cabeça chata: 12 nos meio-suportes, 6 nos pilares e 3 nos eixos das alavancas.
- Filamento de 1,75 mm para as travas: 9 no MDF e 4 nos pinos.
- Brocas de 2 mm e ferro de solda.

**Checagem dos STLs:** todos OK. Os avisos que ficaram são esperados:
- as abas de cima de 3 mm dos abraços, em balanço;
- os escareados e furos oblongos das abas de parafuso, impressos deitados, com pontes de ~6 mm;
- o começo da rampa de 45° do rabicho, com 0,97 mm de parede.

## Opções

| | **B: 3 portinholas (escolhida)** | A: placa única |
| --- | --- | --- |
| Fonte | `prateleira_3_portas.py` | `prateleira_mesa.py` |
| MDF | 3 placas de **15 × 21 cm × 3 mm**, as do gaveteiro | 1 placa de **50 × 30 cm × 6 mm**, comprada |
| Abertura | cada portinhola sozinha, com 1 lingueta no meio da frente | tudo junto, 2 linguetas |
| Ocupa | 56 cm ao longo da mesa × 21 cm de fundo | 50 × 30 cm, de x = 280 a 780 (por causa do filtro de linha) |
| Parafusos 3,5 × 16 de cabeça chata | 21 (12 nos meio-suportes, 6 nos pilares da trava, 3 nas linguetas) | 12 |
| Peças impressas (estimativa a 100% de infill) | ~200 g | — |

Fundo da placa a **10 cm** do tampo. Os aparelhos ficam na portinhola 1 (modem, girado 90°: 11 × 16 cm) e na portinhola 2 (nobreak). A portinhola 3 é para cabos e fontes.

## Como funciona (opção B)

- **Dobradiça:** cada portinhola tem **dois meio-suportes** parafusados no tampo, um em cada ponta. Os meio-suportes de portinholas vizinhas ficam costas com costas.
  - Cada meio-suporte tem um **pino de 8 mm** na face de dentro.
  - Os **cantos de trás** da portinhola abraçam as quinas do MDF e têm um **gancho aberto para baixo** que apoia no pino. Para tirar a portinhola, é só levantar.
- **Batente de 60°:** um rabicho atrás do gancho encosta numa cunha do suporte.
- **Trava (trinco por gravidade):** a borda da frente tem um **pino** no meio. Um **pilar fino**, parafusado no tampo à frente da borda, segura uma **alavanca pendurada** num parafuso 3,5 × 16, que serve de eixo com folga. O **pé** da alavanca fica embaixo da ponta do pino.
  - **Fica fechada sozinha:** o eixo está 1 mm deslocado em relação ao pino, então o peso da placa empurra a alavanca **contra um batente**. O peso da própria alavanca também a leva de volta para lá.
  - **Fechar:** empurre a portinhola para cima. O pino empurra a **rampa** do pé, a alavanca se afasta e depois volta para baixo do pino.
  - **Abrir:** empurre o pé da alavanca para o lado com o dedo.
- **Borda da frente:** um filete de 1 cm, só para cabos soltos. Ela abraça o MDF apenas nas pontas e no meio.
- **Travas do MDF:** sem elas, a placa inclinada escorregaria para fora dos cantos de trás. São **3 por portinhola** (1 em cada canto de trás e 1 no meio da borda), feitas de **filamento de 1,75 mm**:
  1. Fure o MDF com broca de 2 mm, usando como guia o furo de 2,0 mm da aba de baixo.
  2. Passe o filamento e derreta as duas pontas, de preferência com a ponta do ferro de solda, rápido para não deformar a aba.
- **Pinos dos aparelhos:** são presos do mesmo jeito. Cada pino tem um furo de 2 mm de cima a baixo, e o filamento atravessa o pino e o MDF com as pontas derretidas.
- **Abraço do MDF:** aba de baixo de 12 mm, que sustenta a placa, e aba de cima de 3 mm, que só segura.
- **Sem peças deslizantes com folga exata:**
  - O pino da dobradiça tem 0,4 mm de folga no gancho.
  - A lingueta gira num parafuso com folga.
  - Os furos dos suportes no tampo são **oblongos, com ±3 mm** de ajuste.

## Instalação (opção B)

1. **Furação com o gabarito** (`prateleira-gabarito`, 2 metades em "T"):
   1. Encaixe as 2 metades. Prenda o gabarito embaixo do tampo com fita dupla face, com a **aba encostada na borda de trás**, onde a portinhola 1 deve começar.
   2. Fure os **6 furos-guia** com broca de 2 mm: 2 para cada meio-suporte de dobradiça e 2 para o pilar da trava.
   3. Tire o gabarito.
   4. **Próxima portinhola:** encoste a lateral do gabarito no meio-suporte direito da anterior (costas com costas) e repita. A largura do gabarito é exatamente o passo entre portinholas.
2. **Suportes:** parafuse os 2 meio-suportes de dobradiça e o pilar da trava nos furos-guia, com parafusos 3,5 × 16. Cada aba cobre a área que o contorno do gabarito marcava.
   - Antes de parafusar o pilar, monte a alavanca nele: parafuso 3,5 × 16 por trás da alavanca, para dentro do anel. Ela precisa girar livre.
   - Se preferir deixar o gabarito colado e parafusar por cima, tudo desce 2 mm por igual e continua funcionando.
3. **Portinholas:** pendure cada uma nos pinos dos seus meio-suportes e empurre a frente para cima até o trinco fechar.
4. **Pinos dos aparelhos:** use os pinos como gabarito. Encaixe o aparelho, marque os furos, fure o MDF com broca de 2 mm e prenda com filamento derretido.

## Kit de teste

Arquivos:
- `teste/prateleira-kit-teste.3mf` (ou `.stl`)
- Projeto pronto do Bambu Studio: `../../projetos/prateleira-kit-teste.3mf`. Já vem com Voolt3D, 0,20 mm, Textured PEI, 3 paredes, gyroid 15% e brim de 3 mm: **~35 min, ~14 g**.

São 6 peças, sem suporte:

| Peça | O que testa |
| --- | --- |
| Ponta do suporte de dobradiça (pino de 8 mm + cunha do batente) | Gancho no pino e batente de 60° |
| Canto de trás com gancho | Abraço no MDF de 3 mm, gancho e rabicho |
| Meio da borda com o pino da trava | Abraço da frente e pino |
| Pé do pilar da trava (apoio com furo-guia) | Parafuso 3,5 × 16 da lingueta |
| Lingueta | Girar, segurar e soltar |
| Pino de aparelho | Ponta de 4 mm num furo de 4 mm |

**Como testar, com uma placa de 15 × 21:**
1. **Abraço:** encaixe o canto numa quina da placa e o meio da borda na frente. Devem entrar firmes, sem folga e sem forçar.
2. **Dobradiça:** segure a ponta do suporte e pendure o gancho no pino. Gire: a placa deve parar em ~60°.
3. **Trava:** parafuse a lingueta no pé do pilar e apoie o pino da borda em cima. Deve segurar. Gire a lingueta 90°: deve soltar.
4. **Pino:** fure 4 mm no MDF e encaixe o pino.

**Checagem do STL:** OK. Ficaram 4 avisos esperados:
- **6 corpos:** são as 6 peças do kit.
- **Abas de cima de 3 mm** em balanço.
- **Ponte de 6,5 mm** no topo do gancho.
- **Parede mínima de 0,95 mm:** é o começo da rampa de 45° do rabicho, colado na mesa.

### Teste do trinco (2º teste)

Arquivos:
- `teste/prateleira-teste-trinco.3mf` (ou `.stl`)
- Projeto pronto: `../../projetos/prateleira-teste-trinco.3mf`, com as mesmas configurações: **~16 min, ~4 g**.

São 3 peças: **alavanca**, **pé do pilar** (com anel e batente) e **pino de aparelho novo** (furo de 2 mm). Use junto com o **meio da borda** do primeiro kit, porque o pino da trava não mudou. Imagem: `teste/montagem-trinco.png`.

## Checagens do modelo (opção B)

- **Interferência:** OK, fechada, com uma portinhola aberta e na instalação.
- **Giro:** de 0° a 60°, grau a grau, as 3 portinholas giram sem tocar em nada com as linguetas abertas. O batente pega logo depois de 60°.
- **Trinco:**
  - **Fechado:** o pino não desce.
  - **Abrindo** (alavanca a 35°): a portinhola desce livre até 60°.
  - **Fechando:** o pino empurra a rampa e afasta a alavanca até ~29° nos últimos 2,5°. Em 0° ela volta para baixo do pino, 0,3 mm abaixo dele.
  - A alavanca gira de 0° a 45° sem tocar o pilar.
- **Não checado:**
  - **Resistência (FEA):** as cargas são pequenas, ~2 N por pino.
  - **Fibra e cabos:** o caminho real deles.

## Parâmetros principais (`prateleira_3_portas.py`)

| Nome | Valor | O que é |
| --- | --- | --- |
| `B_X`, `B_Y`, `B_T` | 150, 210, 3 | MDF de cada portinhola |
| `BOTTOM_D` | 100 | fundo do MDF abaixo do tampo |
| `OPEN_DEG` | 60 | batente |
| `STUB_D`, `STUB_CLEAR` | 8, 0,4 | pino da dobradiça e folga no gancho |
| `JAW_D`, `TOP_JAW_D`, `CLAMP_GAP` | 12, 3, 0,3 | abas do abraço e folga por lado no MDF |
| `LIP_H` | 10 | altura da borda da frente |
| `PEG_D`, `PEG_H` | 8, 18 | pinos dos aparelhos (de `prateleira_mesa.py`) |
| `SLOT_ADJ` | 3 | ajuste dos furos oblongos |

## Impressão

PLA, camada 0,2 mm, 3 paredes, gyroid 15%, sem suporte.
- Meio-suportes e pilares da trava: deitados.
- Cantos e bordas: como usam, com a aba de baixo na mesa.
- Pinos: de cabeça para baixo.

## Histórico

- **2026-12-13:** conceito de placa única de 50 × 30 × 6 mm (opção A). O ferrolho deslizante foi trocado por uma lingueta giratória, e as cantoneiras por pinos.
- **2026-12-14:** opção B com 3 portinholas usando as placas de 15 × 21 × 3 mm. Ajustes:
  - **Material:** reduzido de ~424 para ~200 g. A borda passou de 4 cm para 1 cm, os pilares da trava ficaram finos, a régua de trás virou só cantos, e as placas passaram a ter 4 mm.
  - **Instalação:** espaçador e furos oblongos.
  - **Impressão:** desenho ajustado para imprimir sem suporte (meio-suportes, abas de cima de 3 mm, pino da trava achatado, rampa no rabicho).
  - **Correção:** as abas do abraço estavam 0,3 mm soltas da parede. Corrigido nas duas opções.
  - **Kit de teste exportado.**
- **2026-12-14 (cont.):**
  - **Travas do MDF:** filamento derretido em furos de 2 mm, ideia do Gabriel. Os rebites impressos foram descartados.
  - **Pinos dos aparelhos:** presos do mesmo jeito.
  - **Trava:** a lingueta giratória virou **trinco por gravidade**, que fecha sozinho e abre com o dedo.
  - **Material:** ~189 g.
  - **Teste do trinco exportado.**
- **2026-12-14 (exportação):**
  - **Anel do pilar da trava:** passou de 3 para **8 mm**. Assim o parafuso 3,5 × 16 termina rente à frente do pilar, sem a ponta para fora (vista no teste), e a rosca morde ~12 mm.
  - **Peças finais da opção B** exportadas em `v1/`: 4 placas com projetos do Bambu Studio, ~135 g e ~5 h 30.
  - **Pinos de aparelho:** o furo de 2,0 mm, vertical e com 18 mm de comprimento, saiu apertado demais para o filamento. Passou para **2,4 mm** (`PEG_HOLE_D`). Arquivos atualizados: `prateleira-pino-aparelho.stl` e a placa 2, mais a placa nova `prateleira-placa-pinos`. Nos pinos já impressos, alargue o furo com broca de 2 mm. Os furos das abas do MDF continuam com 2,0 mm, porque a broca passa por eles ao furar o MDF.
  - **Gabarito de furação:** substitui o espaçador. É um "T" de 2 mm em 2 metades, que encosta na borda de trás e tem os contornos e furos-guia de 2 mm dos 2 meio-suportes e do pilar da trava. Um gabarito serve para as 3 portinholas. Checado no modelo: os furos caem no centro dos furos oblongos. O espaçador saiu da placa 2 e da placa de uma portinhola.
