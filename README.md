# Pra assistir — dados

Catálogo pessoal de filmes, séries e animes para assistir, organizado como
dados abertos em JSON para consumo por API ou site próprio.

Os títulos foram extraídos dos itens salvos do Instagram e do Facebook do
dono da conta (coleções "Pra assistir"), deduplicados por título. A origem
de cada título não é registrada: o que importa aqui é a obra e o que ela é.

## Conteúdo atual

| Tipo    | Quantidade |
|---------|-----------:|
| Filmes  |      1.060 |
| Séries  |        432 |
| Animes  |        362 |
| Outros  |        108 |
| **Total identificado** | **1.962** |
| A identificar | 468 |

Contagens sempre atualizadas em [`data/resumo.json`](data/resumo.json).

## Estrutura

```
.
├── README.md
├── data/
│   ├── catalogo.json       # todos os títulos identificados
│   ├── filmes.json         # só filmes
│   ├── series.json         # só séries
│   ├── animes.json         # só animes
│   ├── outros.json         # documentários e demais formatos
│   ├── a-identificar.json  # itens salvos sem título confirmado
│   └── resumo.json         # contagens, data da exportação, versão do esquema
├── schema/
│   └── catalogo.schema.json  # JSON Schema de um item do catálogo
└── scripts/
    └── validar.py          # valida os JSONs e confere as contagens
```

## Esquema de um item (`data/catalogo.json`)

```json
{
  "id": "500-dias-com-ela",
  "titulo": "500 Dias com Ela",
  "tipo": "filme",
  "ano": null,
  "generos": [],
  "sinopse": null,
  "status": "quero_assistir",
  "progresso": { "temporada": null, "episodio": null },
  "nota": null
}
```

| Campo       | Tipo                                   | Descrição |
|-------------|----------------------------------------|-----------|
| `id`        | string (slug)                          | Identificador estável derivado do título; use como chave. |
| `titulo`    | string                                 | Título da obra como identificado. |
| `tipo`      | `filme` \| `serie` \| `anime` \| `outro` | O que a obra é. |
| `ano`       | inteiro ou `null`                      | Ano de lançamento, quando conhecido. Hoje vem `null`: os dados de origem não traziam ano, e nenhum metadado foi inventado. Ideal para enriquecer via API externa (TMDB, AniList etc.) usando `titulo` + `tipo`. |
| `generos`   | lista de strings                       | Gêneros, quando conhecidos. Hoje vem vazia pelo mesmo motivo do `ano`. |
| `sinopse`   | string ou `null`                       | Sinopse curta, quando conhecida. Hoje vem `null`. |
| `status`    | `quero_assistir` \| `assistindo` \| `ja_assisti` \| `abandonado` | Situação na lista pessoal. |
| `progresso` | `{ temporada, episodio }` (inteiro ou `null`) | Progresso em séries/animes. |
| `nota`      | número de 1 a 5 ou `null`              | Avaliação pessoal. |

Os arquivos `data/filmes.json`, `data/series.json`, `data/animes.json` e
`data/outros.json` contêm exatamente os mesmos objetos de
`data/catalogo.json`, filtrados por `tipo` — para consumir só o que
interessa sem filtrar no cliente.

## `data/a-identificar.json`

Itens salvos cujo título não pôde ser confirmado a partir do texto
disponível. Cada item tem `id`, `autor` (quem publicou o post salvo) e
`texto` (trecho extraído). Não há links: a ideia é identificar a obra pelo
texto e então movê-la para o catálogo com título e tipo.

## Como consumir

Direto do GitHub (raw), sem chave:

```js
const url = "https://raw.githubusercontent.com/SamuelMMedeiros/pra-assistir/main/data/catalogo.json";
const catalogo = await (await fetch(url)).json();
const animes = catalogo.filter(item => item.tipo === "anime");
```

Em Python:

```python
import json, urllib.request
url = "https://raw.githubusercontent.com/SamuelMMedeiros/pra-assistir/main/data/catalogo.json"
catalogo = json.load(urllib.request.urlopen(url))
```

Para enriquecer com pôster, ano, gêneros e sinopse, a sugestão é cruzar
`titulo` + `tipo` com uma API de metadados (TMDB para filmes/séries,
AniList/Jikan para animes) e gravar o resultado de volta nos campos
`ano`, `generos` e `sinopse`, mantendo o `id` como chave estável.

## Validação

```bash
python3 scripts/validar.py
```

Confere se todos os JSONs são válidos, se os ids são únicos, se os tipos e
status estão dentro do esquema e se as contagens batem com
`data/resumo.json`. Sem dependências.

## Atualização

Toda verificação dos itens salvos (Instagram/Facebook) salva também neste
repositório: a rotina semanal relê as coleções "Pra assistir", importa as
novidades no painel e, havendo qualquer novidade, regenera os JSONs de
`data/` e faz push para a branch `main`, registrando a data da verificação
em `data/resumo.json` (`exportado_em`). Títulos novos entram com
`status: "quero_assistir"`, ids existentes não mudam e
status/progresso/nota já marcados são preservados. Sem novidade, nada é
empurrado.

## Uso

Dados pessoais, publicados para uso do próprio dono em seus projetos.
Títulos de obras pertencem aos respectivos detentores.
