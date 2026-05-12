"""Funções responsáveis por formatar e imprimir a saída no terminal."""

SEPARADOR = "=" * 45

# Palavras de ligação que permanecem em minúsculas em nomes próprios brasileiros
# (ex.: "Rio de Janeiro", "Campos dos Goytacazes").
_PALAVRAS_MINUSCULAS = {"de", "da", "do", "das", "dos", "e"}


def formatar_nome_cidade(nome: str) -> str:
    """
    Normaliza o nome de uma cidade digitada pelo usuário.

    Remove espaços extras (das pontas e múltiplos no meio) e aplica
    capitalização própria do português, mantendo conectivos em minúsculas.
    Retorna string vazia se a entrada for só espaços.
    """
    # Remove BOM (U+FEFF) que pode vir grudado no início em alguns terminais
    palavras = nome.lstrip("﻿").strip().split()
    if not palavras:
        return ""

    # A primeira palavra sempre vai capitalizada, mesmo se for um conectivo
    resultado = [palavras[0].capitalize()]
    for palavra in palavras[1:]:
        if palavra.lower() in _PALAVRAS_MINUSCULAS:
            resultado.append(palavra.lower())
        else:
            resultado.append(palavra.capitalize())
    return " ".join(resultado)


def nome_corresponde(consulta: str, dados: dict) -> bool:
    """
    Verifica se o nome retornado pela API corresponde à cidade pesquisada.

    Compara o trecho antes da vírgula (parte cidade) ignorando caixa e
    espaços. Retorna False quando o resultado parece divergente, o que
    geralmente acontece quando a cidade não está na base da WeatherAPI.
    """
    consultado = consulta.split(",")[0].strip().lower()
    retornado = dados["location"]["name"].strip().lower()
    return consultado in retornado or retornado in consultado


def imprimir_separador() -> None:
    """Imprime a linha separadora padrão entre blocos de cidades."""
    print(SEPARADOR)


def imprimir_busca(cidade: str) -> None:
    """Imprime a mensagem de status indicando o início da consulta."""
    print(f"🔍 Buscando clima para: {cidade}...")


def formatar_saida(dados: dict) -> str:
    """
    Monta o bloco de texto formatado para uma cidade a partir do JSON da API.

    Recebe o dicionário retornado por ``consultar_clima`` e devolve uma string
    pronta para impressão, com todos os 12 campos exigidos pela techspec §4.
    """
    # Os caminhos seguem o mapeamento descrito na techspec §7
    location = dados["location"]
    current = dados["current"]

    cidade = location["name"]
    regiao = location["region"]
    pais = location["country"]

    temperatura = current["temp_c"]
    sensacao = current["feelslike_c"]
    condicao = current["condition"]["text"]
    umidade = current["humidity"]
    vento_kph = current["wind_kph"]
    vento_dir = current["wind_dir"]
    visibilidade = current["vis_km"]
    nuvens = current["cloud"]
    atualizado = current["last_updated"]

    linhas = [
        SEPARADOR,
        f"📍 {cidade}, {regiao} - {pais}",
        SEPARADOR,
        f"🌡️  Temperatura: {temperatura}°C (sensação {sensacao}°C)",
        f"🌤️  Condição: {condicao}",
        f"💧  Umidade: {umidade}%",
        f"🌬️  Vento: {vento_kph} km/h ({vento_dir})",
        f"👁️  Visibilidade: {visibilidade} km",
        f"☁️  Nuvens: {nuvens}%",
        f"🕒 Última atualização: {atualizado}",
        SEPARADOR,
    ]
    return "\n".join(linhas)
