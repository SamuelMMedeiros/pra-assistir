#!/usr/bin/env python3
"""Valida os dados do repositório Pra assistir. Sem dependências.

Uso: python3 scripts/validar.py
"""
import collections
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TIPOS = {"filme", "serie", "anime", "outro"}
STATUS = {"quero_assistir", "assistindo", "ja_assisti", "abandonado"}
CAMPOS = {"id", "titulo", "tipo", "ano", "generos", "sinopse",
          "status", "progresso", "nota"}


def carregar(rel):
    with open(RAIZ / rel, encoding="utf-8") as f:
        return json.load(f)


def main():
    erros = []
    catalogo = carregar("data/catalogo.json")
    resumo = carregar("data/resumo.json")
    a_identificar = carregar("data/a-identificar.json")

    ids = [item["id"] for item in catalogo]
    if len(ids) != len(set(ids)):
        erros.append("ids duplicados no catálogo")

    for item in catalogo:
        if set(item) != CAMPOS:
            erros.append(f"campos inesperados em {item.get('id')}: {sorted(item)}")
            break
        if item["tipo"] not in TIPOS:
            erros.append(f"tipo inválido em {item['id']}: {item['tipo']}")
        if item["status"] not in STATUS:
            erros.append(f"status inválido em {item['id']}: {item['status']}")
        if item["nota"] is not None and not 1 <= item["nota"] <= 5:
            erros.append(f"nota fora de 1-5 em {item['id']}")

    contagens = collections.Counter(item["tipo"] for item in catalogo)
    for tipo, arquivo in [("filme", "filmes"), ("serie", "series"),
                          ("anime", "animes"), ("outro", "outros")]:
        itens = carregar(f"data/{arquivo}.json")
        if len(itens) != contagens[tipo]:
            erros.append(f"{arquivo}.json tem {len(itens)}, catálogo tem {contagens[tipo]} de {tipo}")
        if any(i["tipo"] != tipo for i in itens):
            erros.append(f"{arquivo}.json contém item de outro tipo")
        if contagens[tipo] != resumo["por_tipo"][tipo]:
            erros.append(f"resumo.json diverge em {tipo}")

    if len(catalogo) != resumo["total"]:
        erros.append("resumo.json: total diverge do catálogo")
    if len(a_identificar) != resumo["a_identificar"]:
        erros.append("resumo.json: a_identificar diverge")

    print(f"Catálogo: {len(catalogo)} títulos "
          f"({contagens['filme']} filmes, {contagens['serie']} séries, "
          f"{contagens['anime']} animes, {contagens['outro']} outros)")
    print(f"A identificar: {len(a_identificar)}")
    if erros:
        print("ERROS:")
        for erro in erros:
            print(" -", erro)
        return 1
    print("Tudo válido.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
