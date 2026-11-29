# Gaveteiro sob a mesa (v2.4, braço com gancho e trava no trilho)

Três gavetas penduradas embaixo do tampo da mesa do PC, no vão entre a borda esquerda e o pé da mesa:

- **Gaveta da frente:** abre para a frente.
- **Duas gavetas laterais:** abrem para a borda lateral da mesa.

Não existe carcaça. Cada gaveta corre em um **par de trilhos** parafusado no tampo, e o **fundo da gaveta é uma placa de MDF de 15 × 21 cm** apoiada numa moldura. A fonte é [gaveteiro-mesa-v2.4.scad](gaveteiro-mesa-v2.4.scad) (OpenSCAD 2021.01).

## O que mudou da v2.3

Mudanças feitas depois do piloto da v2.3 (1 gaveta lateral impressa e instalada).

### 1. Braço com gancho: a gaveta não escapa mais com peso

**Problema na v2.3:** o braço só se apoiava na placa a 45° do trilho. O peso empurrava o braço para baixo e para fora, ao longo da rampa, e só a rigidez das paredes da gaveta o segurava. Com carga, as paredes abriam e a gaveta escapava.

**Correção:**
- A ponta do braço agora sobe na vertical, num **lábio de 2 mm**, com 4 mm de altura.
- O lábio corre numa **canaleta fechada** do trilho, formada pela alma, por uma ponte no topo e por uma cerca do lado de fora.
- Quando o peso empurra o braço para fora, o lábio encosta na cerca, e o braço não tem mais por onde sair.
- Folga entre o lábio e a cerca: 0,5 mm. Na boca do trilho há uma entrada chanfrada de 0,8 mm.
- O gancho também segura a gaveta aberta contra tombar, função que antes era do dente.

![perfil v2.3 × v2.4](preview-perfil-v2.3-v2.4.png)

### 2. Trava nova, embutida no par de trilhos

**Problema na v2.3:** o ressalto do braço não passava pelo dente do trilho quando a gaveta entrava pela ponta. A única forma de montar era encaixar o braço por baixo, abrindo as paredes, que é justamente o caminho por onde o peso desmontava a gaveta. Com o gancho, esse caminho fica bloqueado de propósito. Por isso o dente e o ressalto saíram, e a gaveta agora entra livre pela ponta do trilho.

**Como funciona a trava:**
- **Aba na gaveta:** no meio da parede de trás há uma aba de 30 mm de largura que sobe até 10 mm abaixo do tampo.
- **Lâmina de mola no trilho:** é uma lâmina de 2 mm, presa na barra de entrada da treliça e impressa junto com os trilhos, com um gancho na ponta.
- **Ao montar:** a aba empurra o gancho para o lado pela rampa de 45°, passa, e a lâmina volta. Você ouve um clique.
- **Ao abrir 70%:** a aba bate na face reta do gancho. O esforço vai ao longo da lâmina, em direção à raiz, e empurra o gancho ainda mais para dentro do caminho da aba. Por isso ele não solta com um puxão.
- **Para tirar a gaveta:** empurre a lâmina para o lado com um dedo, com cerca de 1 kg de força, e puxe (ver Montagem).
- **Sem furo extra:** a trava não usa parafuso nem fura o tampo.

![trava vista de cima](preview-trava-planta.png)

*Vista de cima, cortada 13 mm abaixo do tampo, com a gaveta lateral no batente. Em cinza está a treliça: a barra de entrada embaixo e as diagonais. A lâmina sai da barra, passa por baixo da diagonal e termina no gancho, que segura a aba (em cima).*

### 3. Recorte para os dedos maior

O recorte passou de 40 × 15 mm para **60 × 22 mm**. Ele cabe 3 dedos e deixa espaço para enganchar atrás da frente da gaveta.

![recorte para os dedos](preview-puxador.png)

**Sem mudança:** as medidas da gaveta, a posição dos trilhos no tampo, os parafusos, o MDF e a treliça.

![gaveta da frente aberta, com os trilhos](preview-montagem.png)

## Peças desta pasta

| Arquivo | Qtd. | Tamanho na mesa (mm) | Peso aprox. |
|---|---|---|---|
| `gaveteiro-mesa-v2.4-teste-encaixe.stl`: trilho curto e pedaço de parede com o braço e o lábio (2 peças) | 1 | 85 × 50, altura 50 | ~17 g |
| `gaveteiro-mesa-v2.4-trilhos-lateral.stl`: par de trilhos lateral com a trava (impresso em pé) | 2 | 209 × 30, altura 100 | ~55 g cada |
| `gaveteiro-mesa-v2.4-gaveta-lateral.stl`: gaveta lateral | 2 | 214 × 157, altura 109 | ~165 g cada |
| `gaveteiro-mesa-v2.4-trilhos-frente.stl`: par de trilhos da frente com a trava (impresso em pé) | 1 | 149 × 30, altura 140 | ~73 g |
| `gaveteiro-mesa-v2.4-gaveta-frente.stl`: gaveta da frente | 1 | 154 × 217, altura 109 | ~160 g |

- **Pesos:** são estimativas pelo volume sólido. O Bambu Studio deve mostrar um pouco menos.
- **Comprimento das gavetas:** passou a ser 217 mm (antes 215 mm) por causa da aba, que sobressai 2,4 mm atrás.
- **Laterais iguais:** as duas gavetas laterais são idênticas. Imprima 2× o mesmo STL de trilhos e 2× o mesmo STL de gaveta.
- **Incompatível com a v2.3:** as peças da v2.4 **não funcionam com as da v2.3**. A gaveta e os trilhos do piloto precisam ser reimpressos juntos.

### Outros materiais

- **Placas de MDF cru de 15 × 21 cm, 3 mm:** uma por gaveta. Na gaveta lateral, o lado de 21 cm fica atravessado, de uma parede lateral à outra.
- **Parafusos para madeira de cabeça chata, 3,5 × 16 mm:** 2 por trilho, 12 no conjunto. São os mesmos da v2.3.

## Medidas

- Gaveta: 109 mm de altura externa.
- Espaço útil: ~151 × 211 mm de fundo.
- Altura útil:
  - ~75 mm junto às laterais, na faixa de ~3 cm de cada lado onde passam os trilhos;
  - até ~100 mm no meio da gaveta.
- Faixa da lâmina: com a gaveta fechada, a lâmina da trava ocupa uma faixa de 2 mm ao lado do centro, que desce até 16 mm abaixo do tampo.
  - Na gaveta da frente, a faixa vai até ~6 cm a partir da frente; nas laterais, até ~4 cm.
  - Nessa faixa, a altura útil é de ~94 mm.
- Abertura: a gaveta sai 70% e para na trava.

## Impressão

Use o preset **"Gaveteiro - Acabamento"** do Bambu Studio, a partir do *0.16mm High Quality @BBL A1*:

| Configuração | Valor |
|---|---|
| Posição da costura | atrás |
| Costura em chanfro (*scarf seam*) | paredes externas |
| Velocidade da parede externa | 50 mm/s |
| Gerador de paredes | Arachne |
| Suporte | não |
| Brim | não, exceto nos trilhos |

- **Filamento:** PLA fosco (Matte).
- **Gavetas:** imprimem apoiadas no fundo, com a frente (a parede com o recorte) virada para a frente da mesa da impressora. Os STLs já saem assim.
  - A aba sobe da parede de trás e o lábio sobe do braço, os dois na vertical, sem suporte.
- **Trilhos:** imprimem **em pé**, com a boca, que é a ponta da barra de entrada, apoiada na mesa. O STL já sai assim.
  - Use brim **só externo de 5 mm**: clique com o botão direito na peça e mude o tipo de brim.
  - Deixe o lado comprido da base na direção frente-trás da mesa da impressora.
  - A lâmina da trava cresce a partir da barra de entrada, junto com o resto. Não precisa de nada especial.
- **Teste de encaixe:** imprime como está: o trilho em pé e o pedaço de parede apoiado no pé dele.

### Ordem sugerida

1. **Teste de encaixe** (~17 g). Deslize o pedaço de parede no trilho, pela ponta chanfrada. O lábio deve correr na canaleta sem prender e sem folga visível para fora.
   - Se prender, aumente `slide_clear` em 0,1 mm.
   - Se ficar folgado demais, diminua.
2. **Piloto:** um par de trilhos laterais e uma gaveta lateral, na posição da lateral 2. Teste o peso, a trava e o clique da montagem.
3. Depois, imprima a frente e a outra lateral.

## Montagem

1. **Coloque o MDF:** passe a placa inclinada por baixo dos braços e assente na moldura.
2. **Posicione o par de trilhos no tampo:** o mesmo que na v2.3.
   - A ponta com a **barra de entrada** fica do lado de onde a gaveta sai.
   - O trilho direito fica a 1 mm da aba metálica.
3. **Fure e parafuse:** furos-guia de 2 mm, sem atravessar o tampo, e parafusos 3,5 × 16 mm.
4. **Coloque a gaveta:**
   - Encaixe os dois lábios na boca dos trilhos, com a gaveta nivelada, e empurre.
   - Perto do fim do curso, a aba passa pelo gancho da trava com um **clique**.
   - Depois disso, a gaveta abre só até 70%.
5. **Para tirar a gaveta:**
   - Abra até a trava.
   - Ponha a mão dentro da gaveta, junto à parede de trás.
   - A lâmina fica logo **à direita da aba**, olhando de frente para a gaveta.
   - Empurre a lâmina **para a direita** com um dedo e puxe a gaveta.

**Posições no tampo**, medidas a partir da borda da frente da mesa (iguais à v2.3):

- **Gaveta da frente:** de 2 cm a 23,7 cm. Os trilhos ocupam de ~2,3 cm a ~16,3 cm.
- **Gavetas laterais:** os trilhos ficam perpendiculares à borda lateral, com a boca a **3 mm** dela.

| Gaveta lateral | Faces externas da gaveta | Par de trilhos (bordas externas) |
|---|---|---|
| Lateral 1 | 24,5 a 45,9 cm | 24,7 a 45,7 cm |
| Lateral 2 | 46,9 a 68,3 cm | 47,2 a 68,1 cm |

**Carga:** a gaveta aguenta canetas, cabos, fone, carregadores etc. (~2 kg), mas não é para objetos pesados. Não use a trava como alça: um tranco forte repetido pode quebrar a lâmina. Se ela quebrar, a gaveta continua funcionando, só que sem batente.

## Validação

**Checagem de impressão** (`cad stl dfm`, FDM, PLA, volume 256 × 256 × 256 mm). Os 5 STLs passaram (OK):

- nenhum overhang abaixo de 45°, sem suporte;
- cada peça é um sólido fechado;
- o teste de encaixe tem 2 corpos, o que é esperado: são as duas peças do teste;
- parede mínima de ~1 mm nos trilhos (ponta da entrada chanfrada da cerca) e de 1,2 mm nas gavetas.

**Lâmina da trava:**
- **Deformação** quando o gancho é empurrado para o lado: ~1,2% na lateral, onde a lâmina é mais curta (32 mm livres), e ~0,5% na frente (50 mm). O limite de projeto é 1,5%, abaixo do escoamento do PLA.
- **Força para soltar:** ~10 N, cerca de 1 kg.

**Análise de tensão:** a FEA da v2.2 valia para o perfil antigo. O perfil novo, com o gancho, ainda **não foi reanalisado**.
- Agora a cerca recebe um empurrão horizontal igual ao peso apoiado em cada lado, cerca de 10 N por lado com 2 kg na gaveta.
- A cerca é curta e presa à ponte e à alma, então a deformação esperada é pequena.

## Parâmetros principais

| Parâmetro | Padrão | O que faz |
|---|---|---|
| `slide_clear` | 0,5 | Folga do braço nas placas e do lábio na cerca |
| `lip_t` / `lip_h` | 2 / 4 | Espessura e altura do lábio (o gancho) |
| `fence_t` / `bridge_t` | 2 / 2,4 | Cerca e ponte da canaleta |
| `grip_width` / `grip_depth` | **60 / 22** | Recorte para os dedos (v2.3: 40 / 15) |
| `max_open_ratio` | 0,7 | Quanto a gaveta abre até a trava |
| `tab_w` / `tab_top_clear` | 30 / 10 | Largura da aba e distância do topo dela ao tampo |
| `catch_t` / `catch_hook` | 2 / 4,5 | Espessura da lâmina e profundidade do gancho |
| `catch_drop` | 16 | Até onde a lâmina desce abaixo do tampo |
| `web_t` | 4 | Espessura da alma do trilho |
| `front_rail_max` / `side_rail_max` | 140 / 100 | Comprimento dos pares de trilhos |

Os `assert`s barram:
- sobreposição da trava menor que 3 mm;
- lâmina curta demais, com deformação acima do limite;
- aba encostando na aba metálica da mesa.

Para gerar uma peça: `openscad -o arquivo.stl -D 'part="side_rails"' gaveteiro-mesa-v2.4.scad`.

Valores de `part`: `assembly`, `section`, `front_drawer`, `front_rails`, `side_drawer`, `side_rails`, `fit_test`.

## Histórico

- **v1** (18/11/2026): versão com carcaça, na pasta `modelos/gaveteiro-mesa/`. Descartada porque gastava ~2,5 kg de PLA.
- **v2 / v2.1** (20/11/2026): versão com trilhos e fundo em MDF. Os trilhos passaram a imprimir em pé e o teste de encaixe foi aprovado. Arquivos em [../v2.1/](../v2.1/).
- **v2.2** (20/11/2026): alma do trilho de 2,5 para 4 mm, depois da análise de tensão. Arquivos em [../v2.2/](../v2.2/).
- **v2.3** (20/11/2026): treliça fechada e trilhos encurtados. Arquivos em [../v2.3/](../v2.3/). O piloto lateral foi impresso e mostrou que a gaveta escapava com peso e só montava forçando o braço por baixo.
- **v2.4** (29/11/2026): braço com gancho (lábio + canaleta fechada), trava de mola embutida no par de trilhos no lugar do dente e do ressalto, aba na parede de trás e recorte dos dedos de 60 × 22 mm.
