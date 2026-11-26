# Raven SB

Tema escuro para o VS Code, feito por fã e inspirado na Raven, de Stellar Blade. A base é cinza neutro, e os destaques são em rosa, laranja, coral, azul, ciano, verde-água e lilás. Não é um produto oficial e não tem ligação com a Shift Up nem com a Sony Interactive Entertainment.

## Ícone

Uma flor de sakura nas cores do tema, desenhada em `imagens/icone.svg`. O `imagens/icone.png` (256 px) é gerado a partir dele com `rsvg-convert -w 256 -h 256 imagens/icone.svg -o imagens/icone.png`.

## Paleta (0.7.1)

| Cor | Hex | Onde aparece | Contraste com o fundo |
|---|---|---|---|
| Grafite | `#1F1F1E` | fundo do editor | — |
| Carvão | `#1B1B1A` | barras laterais, abas, painel, terminal, barra de status | — |
| Rosa | `#FE6B93` | cursor, aba ativa, destaques da interface | — |
| Vinho | `#9E164A` | item da barra de status, botão ao passar o mouse | — |
| Framboesa | `#BC3468` | botões, contadores | — |
| Ametista | `#8D70AC` | links e arquivos modificados na interface, busca, contadores da barra de atividades, barra de status na depuração, mensagens de erro da interface | 4,14:1 nos painéis |
| Rosa-orquídea | `#E37FAF` | palavras-chave, tags, interpolação | 6,22:1 |
| Azul-acinzentado | `#89B0D4` | funções e métodos | 7,25:1 |
| Azul-lavanda | `#788ABD` | strings | 4,85:1 |
| Ciano | `#7DCBE8` | tipos e classes | 9,10:1 |
| Coral | `#DC716E` | números, `true`/`false`, itens de `enum` | 5,21:1 |
| Laranja | `#FF8426` | atributos de HTML, links no Markdown | 6,74:1 |
| Damasco | `#E9A366` | parâmetros | 7,77:1 |
| Verde-água | `#64BCAC` | `this`/`self` | 7,33:1 |
| Malva | `#B07EB2` | propriedades | 5,09:1 |
| Rosa-pó | `#CCA1BC` | decoradores | 7,38:1 |
| Cinza-claro | `#B0B3AF` | namespaces e módulos | 7,79:1 |
| Stone | `#CCCBC4` | texto, variáveis | 10,14:1 |
| Cinza-azulado | `#808989` | operadores, pontuação | 4,60:1 |
| Cinza-chumbo | `#565F5F` | comentários | 2,51:1 |
| Escarlate | `#FC3C33` | erros | 4,58:1 |

O contraste é medido contra o fundo do editor pela fórmula da WCAG 2. Fora o cinza-chumbo, todas as cores de texto do código passam do mínimo de 4,5:1 do nível AA. O cinza-chumbo fica abaixo de propósito, para os comentários ficarem em segundo plano. As seleções são em cinza neutro (`#383838` no editor, `#2A2A2A` nas listas). O código sem uso aparece com cerca de 31% de opacidade.

As cores da 0.6.0 foram escolhidas no laboratório interativo, a partir da 0.5.0. O laboratório está em `ferramentas/laboratorio.html` e abre direto no navegador.

### Interface (0.7.0)

Na 0.7.0 a interface passou a seguir as regras do editor, para a leitura nos painéis (chat, barra lateral, notificações) cansar menos:

| | 0.6.1 | 0.7.0 |
|---|---|---|
| Fundo dos painéis e barras | `#171717` | `#1B1B1A` |
| Texto dos painéis | `#CCC8B9`, 10,70:1 | `#C4C3BC`, 9,75:1 |
| Texto de itens ativos | `#D6D0C5` | `#CCCBC4`, o mesmo do código |
| Trechos de código no meio do texto | `#F3D9A0` sobre `#2F2F2F` | `#D4B8A1` sobre `#2A2A29` |
| Caixas flutuantes e menus | `#222222` | `#262625` |

As cores de destaque que tinham ficado da 0.5.0 passaram para a paleta nova: informação em azul `#89B0D4`, avisos em damasco `#E9A366`, sucesso e lado atual dos conflitos em verde-água `#64BCAC`. O terminal ganhou cores próprias na mesma luminosidade do código (verde `#6FC884`, amarelo `#E2C06D`, azul `#89B0D4`, magenta `#E37FAF`, ciano `#7DCBE8`). As cores de diff (verde `#9CCB8A`, escarlate `#FC3C33`) não mudaram.

### Ajustes de conforto (0.2.0)

- Texto principal em tom de pedra, sem branco puro.
- Itálico só nos comentários.
- Colchetes coloridos com três cores suaves (na 0.6.0: `#A37DB1`, `#E27BAC`, `#A9B6D3`).

Fora do tema, a Academia Americana de Oftalmologia recomenda a regra 20-20-20: a cada 20 minutos, olhar por 20 segundos algo a uns 6 metros.

## Comparação com o Dark 2026 (padrão do VS Code 1.148)

| | Dark 2026 | Raven SB |
|---|---|---|
| Fundo do editor | `#121314` | `#1F1F1E` |
| Texto principal | `#BBBEBF`, 9,95:1 | `#CCCBC4`, 10,14:1 |
| Comentários | `#6A9955`, 5,58:1 | `#565F5F`, 2,51:1 |
| Números de linha | `#858889`, 5,21:1 | `#8B8883`, 4,67:1 |
| Destaque da interface | azul `#3994BC` | rosa `#FE6B93` |

## Testar

1. Abra esta pasta no VS Code.
2. Aperte F5. Abre uma janela nova com o tema carregado e a pasta `samples/`.
3. Na janela nova: `Cmd+K Cmd+T` e escolha **Raven SB**.

Depois de editar `themes/raven-sb-color-theme.json`, recarregue a janela de teste com `Cmd+R`.

## Instalar

```sh
npx @vscode/vsce package
code --install-extension raven-sb-theme-0.7.2.vsix
```
