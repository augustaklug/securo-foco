# Foco: detalhes técnicos

Para quem quer conferir as medidas, mudar as cores ou publicar o plugin em um catálogo próprio. Para instalar e usar, veja o [README](README.md).

## As cores de cada tema

| Tema | Acento no claro | Acento no escuro |
|---|---|---|
| Foco Ardósia | `#2B5991` | `#90B7EA` |
| Foco Sálvia | `#286648` | `#8AC3A4` |
| Foco Areia | `#705223` | `#D1AE7E` |
| Foco Ameixa | `#78426D` | `#D3A3C7` |
| Foco Grafite | `#54585F` | `#B0B5BB` |

Os temas não definem `font`; o raio dos cantos é 0,5 rem.

## As regras de desenho

- **Um acento por tela.** Botão principal, item ativo do menu, anel de foco do teclado e a primeira série dos gráficos usam a mesma cor.
- **Cor significa, não decora.** Verde e vermelho aparecem só em entradas e saídas, e diferem também em luminosidade.
- **Gráficos sem gritaria.** As doze séries têm a mesma luminosidade e saturação baixa. Diferem em matiz, e matizes vizinhos na ordem ficam distantes no círculo de cores.
- **Contraste suave, mas folgado.** O texto principal fica perto de 13:1: acima do AAA (7:1) e abaixo do preto puro sobre branco (21:1). O texto secundário fica acima de 5,8:1.
- **Fundo liso.** Quase branco com um leve tom do acento no claro; cinza-carvão no escuro. O cartão fica um passo acima do fundo.

## Contraste medido

Valores mínimos entre as dez combinações (cinco temas, dois modos):

| Par | Mínimo medido | Exigido |
|---|---|---|
| Texto sobre fundo e sobre cartão | 12,3:1 | 4,5:1 (Securo e WCAG 1.4.3) |
| Texto secundário sobre fundo, cartão e neutro | 5,8:1 | 4,5:1 |
| Texto do botão principal | 6,8:1 | 4,5:1 |
| Acento como texto, sobre fundo e cartão | 6,3:1 | 4,5:1 |
| Séries de gráfico, entradas e saídas sobre o cartão | 3,7:1 | 3:1 (WCAG 1.4.11) |

`tests/test_manifest.py` confere todos esses pares a cada mudança.

## Limites, em termos técnicos

Um tema de plugin do Securo define cores, raio dos cantos e família da fonte, e mais nada.

- **Movimento.** Transições e indicadores de carregamento são do Securo; um tema não os desliga.
- **Borda dos campos de formulário: 1,4:1** sobre o cartão, abaixo dos 3:1 do WCAG 1.4.11. O Securo usa o mesmo token para a borda dos campos e para todas as divisórias; subir o contraste engrossaria todas as linhas da tela.
- **Cor de erro.** `--destructive` não é um token de tema.
- **Séries de gráfico** se distinguem só por matiz.

## Mudar as cores

As cores não são escritas à mão. `build.py` calcula cada uma em OKLCH a partir de três números por tema (matiz, quanto do matiz vai nos neutros, saturação do acento) e escreve o `securo-plugin.json`. As matrizes de conversão são as publicadas por Björn Ottosson.

```sh
python build.py           # reescreve securo-plugin.json
python -m pytest          # confere os contrastes
SECURO_BACKEND=/caminho/securo/backend python -m pytest   # roda também o validador do Securo
```

O primeiro teste falha se o manifesto em disco não for o que o `build.py` escreve: mude sempre o `build.py`, nunca o JSON.

O ícone (`icon.png`, 256 px) é um anel com um ponto no centro, no azul do Foco Ardósia.

## Publicar em um catálogo próprio

Inclua esta pasta ao montar o índice. No deploy privado:

```sh
python deploy/build_index.py deploy/plugin-index/site ../securo-foco …
```
