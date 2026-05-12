"""Configurações globais da aplicação de consulta de clima."""

import os

# Endpoint da WeatherAPI (clima atual)
BASE_URL = "http://api.weatherapi.com/v1/current.json"

# Chave de autenticação — preferimos a variável de ambiente; fallback para uso local
API_KEY = os.getenv("WEATHER_API_KEY", "9d96856eedeb4171b2c00959260805")

# Lista inicial de cidades brasileiras consultadas automaticamente (mín. 5)
CIDADES = [
    "Brasília",
    "São Paulo",
    "Rio de Janeiro",
    "Salvador",
    "Curitiba",
]

# Tempo máximo (em segundos) de espera por uma resposta HTTP
TIMEOUT = 10
