# Gaveteiro sob a mesa (v3, trilho em C com braço horizontal)

Três gavetas penduradas embaixo do tampo da mesa do PC, no vão entre a borda esquerda e o pé da mesa:

- **Gaveta da frente:** abre para a frente.
- **Duas gavetas laterais:** abrem para a borda lateral da mesa.

Não existe carcaça. Cada gaveta corre em um **par de trilhos** parafusado no tampo, e o **fundo da gaveta é uma placa de MDF de 15 × 21 cm**. A fonte é [gaveteiro-mesa-v3.scad](gaveteiro-mesa-v3.scad) (OpenSCAD 2021.01).

## O que mudou da v2.5: perfil novo

**Problema até a v2.5:** o braço da gaveta apoiava numa rampa de 45°. Cada kg na gaveta virava um empurrão para fora de mesmo tamanho, e quem segurava esse empurrão era o gancho (lábio + cerca). O teste de encaixe da v2.4 ainda escapava com uma leve inclinação.

**Correção:** o perfil foi refeito, inspirado no modelo Cassetto:

- O braço agora é **horizontal**, com 3 mm de espessura, e apoia numa **prateleira horizontal** do trilho, numa faixa de 5,7 mm.
- O trilho virou um **"C"**: o **teto** fica logo acima do braço, com 0,5 mm de folga.
- A ponta do braço vira **para baixo** numa aba de 2,4 × 3 mm, que encaixa num **rebaixo** da prateleira.

![perfil v2.5 × v3](preview-perfil-v2.5-v3.png)

**Por que segura de três formas:**

1. **Peso:** o apoio é horizontal, então o peso só aperta o braço para baixo. Nada empurra para o lado.
2. **Para o lado:** a aba bate na borda do rebaixo. Para passar, ela teria que subir 3 mm.
3. **Para cima:** o teto não deixa o braço subir mais que ~1 mm. Ele também segura a parte de trás da gaveta quando ela está aberta, para ela não tombar.

Para a gaveta soltar, alguma peça teria que quebrar.

![corte da gaveta da frente](preview-corte.png)

### O que mais mudou por causa do perfil

- **A gaveta imprime de cabeça para baixo,** com a boca apoiada na mesa da impressora.
  - Braços, frente e parede de trás terminam na mesma altura e ficam deitados na mesa.
  - A aba do braço sai apontando para cima, sem suporte.
- **Altura:** a gaveta tem **98 mm** (era 109) e o topo dela fica 12 mm abaixo do tampo.
  - A altura útil aumentou: ~84–87 mm junto às laterais (era ~72) e ~90 mm no meio.
- **Faixa de acabamento:** o par de trilhos ganhou uma faixa na frente que cobre o vão entre a gaveta e o tampo, para os trilhos não aparecerem. Ela imprime deitada na mesa e ajuda na adesão.
- **MDF:** apoia num **chanfro de 45°** em vez da moldura reta, uns 4,7 mm acima do fundo, porque essa parte fica em cima na impressão. Ele continua entrando por cima, inclinado.
- **Puxador:** virou um **trapézio** com laterais a 45°: 60 mm de largura em cima, 21 mm de profundidade e ~18 mm embaixo. É a forma que imprime de cabeça para baixo sem suporte.
- **Trava:** é a mesma lâmina de mola da v2.4/v2.5.
  - Agora é a própria parede de trás que bate no gancho, com um reforço de 30 mm ao lado. A lâmina passa por um rasgo de 7,5 × 7 mm na parede ao montar e desmontar.
  - A lâmina desce até 18 mm abaixo do tampo (era 16).
- **Parede de trás:** fica mais baixa nos cantos, para passar por baixo dos trilhos.

![gaveta, vista de cima](preview-gaveta.png)

![gaveta da frente fechada: a faixa cobre os trilhos](preview-fechada.png)

![gaveta da frente aberta, com o par de trilhos](preview-montagem.png)

**Sem mudança:** a posição dos trilhos no tampo, os parafusos, a treliça, a abertura de 70% e o MDF.

## Peças desta pasta

| Arquivo | Qtd. | Tamanho na mesa (mm) | Peso aprox. |
|---|---|---|---|
| `gaveteiro-mesa-v3-teste-encaixe.stl`: trilho curto e pedaço de parede com o braço (2 peças) | 1 | 79 × 50, altura 50 | ~17 g |
| `gaveteiro-mesa-v3-trilhos-lateral.stl`: par de trilhos lateral com a trava e a faixa (impresso em pé) | 2 | 214 × 23, altura 100 | ~65 g cada |
| `gaveteiro-mesa-v3-gaveta-lateral.stl`: gaveta lateral (de cabeça para baixo) | 2 | 214 × 157, altura 98 | ~176 g cada |
| `gaveteiro-mesa-v3-trilhos-frente.stl`: par de trilhos da frente com a trava e a faixa (impresso em pé) | 1 | 154 × 23, altura 140 | ~84 g |
| `gaveteiro-mesa-v3-gaveta-frente.stl`: gaveta da frente (de cabeça para baixo) | 1 | 154 × 217, altura 98 | ~175 g |

- **Pesos:** são estimativas pelo volume sólido. O Bambu Studio deve mostrar um pouco menos.
- **Laterais iguais:** as duas gavetas laterais são idênticas. Imprima 2× o mesmo STL de trilhos e 2× o mesmo STL de gaveta.
- **Incompatível com a v2.x:** as peças da v3 **não funcionam com as da v2.x**. Gaveta e trilhos precisam ser da mesma versão.

### Outros materiais

- **Placas de MDF cru de 15 × 21 cm, 3 mm:** uma por gaveta. Na gaveta lateral, o lado de 21 cm fica atravessado, de uma parede lateral à outra.
- **Parafusos para madeira de cabeça chata, 3,5 × 16 mm:** 2 por trilho, 12 no conjunto. São os mesmos da v2.x.

## Impressão

Use o preset **"Gaveteiro - Acabamento"** do Bambu Studio, a partir do *0.16mm High Quality @BBL A1*:

| Configuração | Valor |
|---|---|
| Posição da costura | atrás |
| Costura em chanfro (*scarf seam*) | paredes externas |
| Velocidade da parede externa | 50 mm/s |
| Gerador de paredes | Arachne |
| Suporte | não |
| Brim | não |

- **Filamento:** PLA fosco (Matte).
- **Gavetas:** imprimem **de cabeça para baixo**, com a boca na mesa. Os STLs já saem assim.
  - A primeira camada são os dois braços, o topo da frente e o topo da parede de trás. É uma boa área de apoio.
  - O lado com acabamento da mesa (PEI) fica no topo da gaveta, que é o que aparece.
  - Há três vãos em ponte, todos até 20 mm: o fundo do puxador (~19 mm), os cantos de baixo da parede de trás (16 mm) e o rasgo da lâmina (7,5 mm).
- **Trilhos:** imprimem **em pé**, com a entrada apoiada na mesa. O STL já sai assim.
  - A faixa de acabamento fica deitada na mesa e dá uma base larga. Por isso não precisa de brim.
  - Se a base soltar, use brim só externo de 5 mm.
- **Teste de encaixe:** imprime como está. O trilho fica em pé e o pedaço de parede fica de cabeça para baixo, com o braço na mesa, igual à gaveta.

### Ordem sugerida

1. **Teste de encaixe** (~17 g). Deslize o pedaço de parede no trilho, pela ponta chanfrada.
   - O braço deve correr sem prender, com a aba no rebaixo.
   - Puxe para baixo, para o lado e incline: não deve sair.
   - Se prender, aumente `slide_clear` em 0,1 mm. Se ficar folgado demais, diminua.
   - Se quiser comparar, imprima junto o teste da v2.5 (`../v2.5/`).
2. **Piloto:** um par de trilhos laterais e uma gaveta lateral, na posição da lateral 2. Teste o peso, a trava e o clique da montagem.
3. Depois, imprima a frente e a outra lateral.

## Montagem

1. **Coloque o MDF:** passe a placa inclinada por baixo dos braços e assente no chanfro do fundo.
2. **Posicione o par de trilhos no tampo** (mesma posição da v2.x):
   - A ponta com a **faixa de acabamento** fica do lado de onde a gaveta sai.
   - O trilho direito fica a 1 mm da aba metálica.
3. **Fure e parafuse:** furos-guia de 2 mm, sem atravessar o tampo, e parafusos 3,5 × 16 mm. Os furos da v2.x servem.
4. **Coloque a gaveta:**
   - Encaixe os braços na boca dos trilhos, por baixo da faixa, com a gaveta nivelada, e empurre.
   - Perto do fim do curso, a parede de trás passa pelo gancho da trava com um **clique**.
   - Depois disso, a gaveta abre só até 70%.
5. **Para tirar a gaveta:**
   - Abra até a trava.
   - Ponha a mão dentro da gaveta, junto à parede de trás.
   - A lâmina desce do teto, logo **à direita do reforço** da parede, olhando de frente para a gaveta.
   - Empurre a lâmina **para a direita** com um dedo e puxe a gaveta.

**Posições no tampo**, medidas a partir da borda da frente da mesa (iguais à v2.x):

- **Gaveta da frente:** de 2 cm a 23,7 cm. Os trilhos ocupam de ~2,3 cm a ~16,3 cm.
- **Gavetas laterais:** os trilhos ficam perpendiculares à borda lateral, com a boca a **3 mm** dela.

| Gaveta lateral | Faces externas da gaveta | Par de trilhos (bordas externas) |
|---|---|---|
| Lateral 1 | 24,5 a 45,9 cm | 24,7 a 45,7 cm |
| Lateral 2 | 46,9 a 68,3 cm | 47,2 a 68,1 cm |

**Carga:** a gaveta aguenta canetas, cabos, fone, carregadores etc. (~2 kg), mas não é para objetos pesados. Não use a trava como alça: um tranco forte repetido pode quebrar a lâmina. Se ela quebrar, a gaveta continua funcionando, só que sem batente.

## Medidas

- Gaveta: 98 mm de altura externa.
- Espaço útil: ~151 × 211 mm de fundo.
- Altura útil:
  - ~84–87 mm sob os braços, nos ~1 cm de cada lado;
  - ~90 mm no meio.
- Faixa da lâmina: com a gaveta fechada, a lâmina da trava ocupa uma faixa de 2 mm ao lado do centro, que desce até 18 mm abaixo do tampo, ou seja, 6 mm abaixo do topo da gaveta.
  - Na gaveta da frente, a faixa vai até ~6 cm a partir da frente; nas laterais, até ~4 cm.
- Abertura: a gaveta sai 70% e para na trava.

## Validação

**Checagem de impressão** (`cad stl dfm`, FDM, PLA, volume 256 × 256 × 256 mm). Os 5 STLs passaram (OK):

- nenhum overhang abaixo de 45°, sem suporte;
- cada peça é um sólido fechado;
- o teste de encaixe tem 2 corpos, o que é esperado: são as duas peças do teste;
- parede mínima de ~1 mm nos trilhos (ponta da entrada chanfrada) e de 1,4 mm nas gavetas;
- **aviso que ficou:** o checador recomenda pontes de até 5 mm e aponta as três pontes da gaveta (19, 16 e 7,5 mm). Pela regra deste projeto, testada na A1, pontes de até 20 mm são aceitáveis.

**Lâmina da trava:** a mesma da v2.4/v2.5.
- **Deformação** quando o gancho é empurrado para o lado: ~1,2% na lateral e ~0,5% na frente. O limite de projeto é 1,5%.
- **Força para soltar:** ~10 N, cerca de 1 kg.

**Análise de tensão:** ainda **não foi feita** para o perfil da v3.
- O apoio horizontal tira o empurrão lateral que a cerca da v2.x precisava segurar.
- Os esforços que sobram são pequenos: a prateleira e o teto são balanços curtos de 3 e 2,4 mm.

## Parâmetros principais

| Parâmetro | Padrão | O que faz |
|---|---|---|
| `slide_clear` | 0,5 | Folga do braço na prateleira e no teto, e da aba no rebaixo |
| `arm_t` | 3 | Espessura do braço |
| `lip_t` / `lip_h` | 2,4 / 3 | Aba virada para baixo na ponta do braço |
| `roof_t` / `groove_floor` | 2,4 / 2,4 | Teto do C e fundo do rebaixo da prateleira |
| `top_clear` | 9 | Topo do teto abaixo do tampo (passa sob a aba metálica) |
| `valance` | true | Faixa de acabamento na frente do par de trilhos |
| `ledge_w` | 4 | Largura do chanfro de 45° que apoia o MDF |
| `grip_width` / `grip_depth` | 60 / 21 | Puxador em trapézio |
| `max_open_ratio` | 0,7 | Quanto a gaveta abre até a trava |
| `catch_t` / `catch_hook` | 2 / 4,5 | Espessura da lâmina e profundidade do gancho |
| `catch_drop` | 18 | Até onde a lâmina desce abaixo do tampo |
| `front_rail_max` / `side_rail_max` | 140 / 100 | Comprimento dos pares de trilhos |

Os `assert`s barram:
- apoio na prateleira menor que 5 mm;
- aba que conseguiria sair do rebaixo dentro da folga do teto;
- gaveta perto demais da aba metálica da mesa;
- sobreposição da trava menor que 5 mm (altura) e 3 mm (lado);
- lâmina curta demais, com deformação acima do limite;
- pontes acima de 20 mm no puxador, no rasgo da lâmina e nos cantos de trás.

Para gerar uma peça: `openscad -o arquivo.stl -D 'part="side_rails"' gaveteiro-mesa-v3.scad`.

Valores de `part`: `assembly`, `section`, `profile`, `front_drawer`, `front_rails`, `side_drawer`, `side_rails`, `fit_test`.

## Histórico

- **v1** (18/11/2026): versão com carcaça, na pasta `modelos/gaveteiro-mesa/`. Descartada porque gastava ~2,5 kg de PLA.
- **v2 / v2.1** (20/11/2026): versão com trilhos e fundo em MDF. Arquivos em [../v2.1/](../v2.1/).
- **v2.2** (20/11/2026): alma do trilho de 2,5 para 4 mm, depois da análise de tensão. Arquivos em [../v2.2/](../v2.2/).
- **v2.3** (20/11/2026): treliça fechada e trilhos encurtados. Arquivos em [../v2.3/](../v2.3/). O piloto mostrou que a gaveta escapava com peso.
- **v2.4** (29/11/2026), em [../v2.4/](../v2.4/): braço com gancho, trava de mola embutida no par de trilhos e recorte dos dedos de 60 × 22 mm. O teste de encaixe escapava com uma leve inclinação.
- **v2.5** (29/11/2026), em [../v2.5/](../v2.5/): gancho reforçado (lábio de 7 mm, cerca e ponte de 3 mm).
- **v3** (29/11/2026): perfil novo, inspirado no modelo Cassetto. Braço horizontal num trilho em C, com aba para baixo num rebaixo da prateleira. Gaveta impressa de cabeça para baixo, MDF no chanfro, puxador em trapézio e faixa de acabamento nos trilhos.
