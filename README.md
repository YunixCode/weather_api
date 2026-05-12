# Sistema de Consulta de Clima

Aplicação CLI em Python que consulta o clima atual de uma lista de cidades brasileiras usando a [WeatherAPI](https://www.weatherapi.com/) e exibe os resultados formatados no terminal.

## Pré-requisitos

- Python 3.10+
- Chave gratuita da WeatherAPI (cadastro em [weatherapi.com](https://www.weatherapi.com/signup.aspx))

## Instalação

```bash
pip install -r requirements.txt
```

## Configuração

Defina sua chave em uma variável de ambiente (recomendado):

```powershell
# Windows (PowerShell)
$env:WEATHER_API_KEY = "sua_chave_aqui"
```

```bash
# Linux / macOS
export WEATHER_API_KEY="sua_chave_aqui"
```

Alternativamente, edite o valor padrão de `API_KEY` em `config.py`.

## Execução

```bash
python main.py
```

A aplicação consulta as cidades definidas em `config.py` (`CIDADES`) e imprime, para cada uma, os campos: cidade/região/país, temperatura, sensação térmica, condição, umidade, vento, visibilidade, nuvens e última atualização.

## Estrutura

```
temp-app/
├── main.py          # Orquestração das consultas
├── config.py        # Constantes (URL, chave, cidades, timeout)
├── weather_api.py   # Camada HTTP + tratamento de erros
├── formatter.py     # Formatação da saída no terminal
└── requirements.txt # Dependências
```

## Tratamento de erros

Se a consulta a uma cidade falhar (sem internet, timeout, erro HTTP, etc.), uma mensagem amigável é exibida e a aplicação continua com as demais cidades.
