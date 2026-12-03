# Foco: temas calmos para o Securo

Plugin de temas do [Securo](https://github.com/securo-finance/securo) com cinco variações de cor, cada uma em claro e escuro. Uma cor de acento por tema, contraste suave, gráficos discretos: nada disputa a atenção com os números.

Foi desenhado para quem se distrai com cor e movimento, como pessoas com TDAH, e serve também a quem tem baixa visão, usa tela pequena ou passa muito tempo na frente de planilhas. Chama-se "Foco" porque nomeia o efeito, não o diagnóstico: ninguém precisa se declarar para escolher.

É um plugin só de temas. Não tem código, não acessa a rede e não lê nenhum dado do workspace.

## Os temas

| Tema | Acento no claro | Acento no escuro | Para quem |
|---|---|---|---|
| Foco Ardósia | `#2B5991` | `#90B7EA` | Azul sóbrio; o ponto de partida |
| Foco Sálvia | `#286648` | `#8AC3A4` | Verde acinzentado |
| Foco Areia | `#705223` | `#D1AE7E` | Neutros quentes, acento ocre |
| Foco Ameixa | `#78426D` | `#D3A3C7` | Roxo-rosado discreto |
| Foco Grafite | `#54585F` | `#B0B5BB` | Sem matiz: o mais neutro |

O claro, escuro ou "seguir o sistema" continua sendo escolhido à parte, nas preferências do Securo. A fonte não muda: os temas não definem `font`, então o texto segue na fonte do próprio Securo.

## As regras de desenho

Os cinco temas seguem as mesmas regras; só o matiz muda.

- **Um acento por tela.** Botão principal, item ativo do menu, anel de foco do teclado e a primeira série dos gráficos usam a mesma cor.
- **Cor significa, não decora.** Verde e vermelho aparecem só em entradas e saídas, e diferem também em luminosidade, o que ajuda quem confunde as duas cores.
- **Gráficos sem gritaria.** As doze séries têm a mesma luminosidade e saturação baixa. Diferem em matiz, e matizes vizinhos na ordem ficam distantes no círculo de cores.
- **Contraste suave, mas folgado.** O texto principal fica perto de 13:1: acima do AAA (7:1) e abaixo do preto puro sobre branco (21:1), que cansa em leitura longa. O texto secundário fica acima de 5,8:1.
- **Fundo liso.** Quase branco com um leve tom do acento no claro; cinza-carvão, e não preto puro, no escuro. O cartão fica um passo acima do fundo.

### Contraste medido

Valores mínimos entre as dez combinações (cinco temas, dois modos):

| Par | Mínimo medido | Exigido |
|---|---|---|
| Texto sobre fundo e sobre cartão | 12,3:1 | 4,5:1 (Securo e WCAG 1.4.3) |
| Texto secundário sobre fundo, cartão e neutro | 5,8:1 | 4,5:1 |
| Texto do botão principal | 6,8:1 | 4,5:1 |
| Acento como texto, sobre fundo e cartão | 6,3:1 | 4,5:1 |
| Séries de gráfico, entradas e saídas sobre o cartão | 3,7:1 | 3:1 (WCAG 1.4.11) |

`tests/test_manifest.py` confere todos esses pares a cada mudança.

## Limites conhecidos

Um tema de plugin do Securo define cores, raio dos cantos e família da fonte, e mais nada. Por isso:

- **O movimento continua.** Transições e indicadores de carregamento são do Securo; um tema não os desliga. Quem precisa de menos movimento deve ligar "reduzir movimento" no sistema operacional, que o Securo respeita em parte.
- **A borda dos campos de formulário fica em 1,4:1** sobre o cartão, abaixo dos 3:1 do WCAG 1.4.11. O Securo usa o mesmo token para a borda dos campos e para todas as divisórias; subir o contraste engrossaria todas as linhas da tela. O tema padrão do Securo tem a mesma limitação.
- **A cor de erro não muda.** `--destructive` não é um token de tema, então o vermelho de erro segue o do Securo.
- **Séries de gráfico se distinguem só por matiz.** Em gráficos com muitas categorias, quem tem daltonismo depende da legenda e dos rótulos.

## Instalar

Requer Securo 0.24.0 ou mais novo, com `PLUGINS_ENABLED`.

1. Abra o catálogo de plugins do Securo e instale **Foco**.
2. Na biblioteca, aba **Temas**, escolha uma das cinco variações.

Para um catálogo próprio, inclua esta pasta ao montar o índice (no deploy privado: `python deploy/build_index.py deploy/plugin-index/site ../securo-foco …`).

## Mudar as cores

As cores não são escritas à mão. `build.py` calcula cada uma em OKLCH a partir de três números por tema (matiz, quanto do matiz vai nos neutros, saturação do acento) e escreve o `securo-plugin.json`.

```sh
python build.py           # reescreve securo-plugin.json
python -m pytest          # confere os contrastes
SECURO_BACKEND=/caminho/securo/backend python -m pytest   # roda também o validador do Securo
```

O primeiro teste falha se o manifesto em disco não for o que o `build.py` escreve: mude sempre o `build.py`, nunca o JSON.

O ícone (`icon.png`, 256 px) é um anel com um ponto no centro, no azul do Foco Ardósia.

## Créditos

- As regras de desenho vêm de [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/) (W3C, COGA), das [WCAG](https://www.w3.org/TR/WCAG22/) e dos cartazes [Designing for accessibility](https://github.com/UKHomeOffice/posters/tree/master/accessibility) do Home Office do Reino Unido.
- O espaço de cor é o [OKLab/OKLCH](https://bottosson.github.io/posts/oklab/), de Björn Ottosson; as matrizes de conversão em `build.py` são as publicadas por ele.
- O contrato de temas, a fórmula de contraste e a lista de tokens são do [Securo](https://github.com/securo-finance/securo).

## Licença

[AGPL-3.0-only](LICENSE), a mesma do Securo.
