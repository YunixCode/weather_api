"""Ponto de entrada — orquestra as consultas de clima."""

from config import CIDADES
from formatter import (
    formatar_nome_cidade,
    formatar_saida,
    imprimir_busca,
    nome_corresponde,
)
from weather_api import consultar_clima


def consultar_e_exibir(cidade: str) -> None:
    """
    Executa o fluxo completo de consulta e exibição para uma cidade.

    Em caso de falha, ``consultar_clima`` já imprimiu a mensagem amigável,
    então aqui apenas formatamos a saída quando há dados.
    """
    imprimir_busca(cidade)
    dados = consultar_clima(cidade)

    if dados is None:
        return

    # Alerta quando a base da WeatherAPI devolve outra cidade próxima por
    # não ter a exata cadastrada
    if not nome_corresponde(cidade, dados):
        retorno = dados["location"]
        print(
            f"AVISO: a cidade pesquisada '{cidade}' não foi encontrada"
            f" exatamente. Exibindo dados de"
            f" '{retorno['name']}, {retorno['region']}'."
        )
    print(formatar_saida(dados))


def coletar_cidade() -> str:
    """
    Pergunta ao usuário uma cidade a ser consultada.

    A entrada passa por ``formatar_nome_cidade`` para padronizar espaços e
    capitalização. Retorna string vazia se o usuário não digitar nada.
    """
    entrada = input("Digite o nome da cidade: ")
    return formatar_nome_cidade(entrada)


def deseja_continuar() -> bool:
    """
    Pergunta ao usuário se deseja realizar uma nova consulta.

    Aceita variantes de "sim" (s, sim, y, yes) — qualquer outra resposta
    encerra o loop.
    """
    resposta = input("Deseja consultar outra cidade? (s/n): ").strip().lower()
    return resposta in {"s", "sim", "y", "yes"}


def executar() -> None:
    """
    Fluxo principal:
    1. Percorre a lista fixa de cidades brasileiras pré-cadastradas;
    2. Em seguida, permite ao usuário consultar cidades adicionais em loop.
    """
    print("Sistema de Consulta de Clima - iniciando...\n")

    # Etapa 1 — consultas automáticas das cidades pré-cadastradas (RF3 + for)
    print(f"Consultando {len(CIDADES)} cidades pré-cadastradas...\n")
    for cidade in CIDADES:
        consultar_e_exibir(cidade)
        print()  # espaçamento entre blocos

    # Etapa 2 — modo interativo: usuário digita cidades extras (desafio extra)
    print("Modo interativo: você pode consultar outras cidades.\n")
    while True:
        cidade = coletar_cidade()
        if not cidade:
            print("Nenhuma cidade informada.")
        else:
            consultar_e_exibir(cidade)

        print()  # linha em branco antes da pergunta de continuação
        if not deseja_continuar():
            break
        print()  # separador visual antes da próxima consulta

    print("Consultas finalizadas.")


if __name__ == "__main__":
    executar()
