"""Camada de acesso à WeatherAPI — encapsula a chamada HTTP e o tratamento de erros."""

import requests

from config import API_KEY, BASE_URL, TIMEOUT


def consultar_clima(cidade: str) -> dict | None:
    """
    Consulta o clima atual de uma cidade na WeatherAPI.

    Retorna o dicionário JSON da resposta em caso de sucesso ou ``None`` se
    qualquer erro ocorrer. Mensagens amigáveis são impressas ao usuário para
    cada tipo de falha (RF6/RF7).
    """
    # Parâmetros obrigatórios da API: chave, cidade e idioma em português
    params = {"key": API_KEY, "q": cidade, "lang": "pt"}

    try:
        response = requests.get(BASE_URL, params=params, timeout=TIMEOUT)
        # Converte 4xx/5xx em HTTPError para cair no except específico
        response.raise_for_status()
        return response.json()

    except requests.exceptions.ConnectionError:
        print(f"❌ Falha de conexão ao consultar {cidade}. Verifique sua internet.")
    except requests.exceptions.Timeout:
        print(f"⏱️  Tempo limite excedido ao consultar {cidade}.")
    except requests.exceptions.HTTPError as erro:
        status = erro.response.status_code if erro.response is not None else "?"
        print(f"⚠️  Erro HTTP {status} ao consultar {cidade}.")
    except requests.exceptions.RequestException as erro:
        print(f"⚠️  Erro inesperado de requisição para {cidade}: {erro}.")
    except Exception as erro:  # noqa: BLE001 — fallback genérico exigido pelo enunciado
        print(f"⚠️  Erro inesperado ao processar {cidade}: {erro}.")

    return None
