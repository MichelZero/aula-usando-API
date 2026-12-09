# autor: Michel
# data: 09/12/2026

# o https://github.com/fawazahmed0/exchange-api foi utilizado para obter as cotações de moedas

# Descrição: Este script fornece uma função para converter valores entre diferentes
# moedas usando a API de câmbio de moedas. Ele utiliza a biblioteca `requests` para 
# fazer solicitações HTTP e obter as taxas de câmbio.

import requests  # o requests é utilizado para fazer requisições HTTP para a API de câmbio de moedas

# Função para converter valores entre diferentes moedas, 
# essa versão da função foi pensada apenas para duas moedas.
def converter_moeda(
    valor: float, moeda_origem: str = "usd", moeda_destino: str = "brl"
) -> float:
  """
    Converte um valor entre duas moedas usando a fawazahmed0/exchange-api.
    Padrão: Dólar Americano (usd) <--> Real Brasileiro (brl).
    """

  origem = moeda_origem.lower().strip()
  destino = moeda_destino.lower().strip()

  # Montando as URLs para buscar as cotações de moedas
  # ver montagemURL.MD para a explicação de como montar a URL para buscar as cotações de moedas
  # url 1: https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/usd.min.json
  # url 2: https://latest.currency-api.pages.dev/v1/currencies/usd.min.json

  # deixe o "https://" separado da URL base, pois caso seja necessário alterar a URL base no futuro, 
  # será mais fácil de alterar apenas a URL base, sem precisar alterar o "https://"
  base_jsdelivr = "https://" + "cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/"
  base_cloudflare = "https://" + "latest.currency-api.pages.dev/v1/currencies/"

  # montando uma lista de URLs para tentar obter a cotação da moeda de origem
  urls = [
      f"{base_jsdelivr}{origem}.min.json",
      f"{base_cloudflare}{origem}.min.json",
  ]

  # Inicializando variáveis para armazenar os dados da resposta e o último erro ocorrido
  dados = None # variável para armazenar os dados da resposta da API, quem vem no formato JSON (dicionário Python)
  ultimo_erro = None # variável para armazenar o último erro ocorrido durante as tentativas de requisição

  # Tentando obter a cotação da moeda de origem a partir das URLs fornecidas
  for url in urls:
    try:
      resposta = requests.get(url, timeout=5) # timeout de 5 segundos para a requisição
      resposta.raise_for_status() # levanta uma exceção se a resposta HTTP indicar um erro, 
                                  # se a resposta for bem-sucedida, o código continua
      dados = resposta.json() # parse a resposta JSON para um dicionário Python
      break # se a requisição for bem-sucedida, sai do loop
    except requests.RequestException as e: # captura qualquer exceção relacionada à requisição HTTP, como falha de conexão, timeout, etc.
      ultimo_erro = e # armazena o último erro ocorrido 
      continue # continua para a próxima URL na lista, sem interromper o loop, caso haja mais URLs para tentar

  if not dados: # se não foi possível obter os dados da cotação de nenhuma das URLs, levanta uma exceção de conexão
    raise ConnectionError( # levanta uma exceção de conexão, indicando que não foi possível obter a cotação
        f"Não foi possível obter a cotação. Detalhe técnico: {ultimo_erro}"
    )

  taxa = dados.get(origem, {}).get(destino) # obtendo a taxa de câmbio da moeda de origem para a moeda de destino,
                                             # se a taxa não for encontrada, retorna None
  if taxa is None: # se a taxa de câmbio não for encontrada, levanta uma exceção de valor 
    raise ValueError(f"Cotação de '{origem}' para '{destino}' não encontrada.")

  return valor * taxa # retorna o valor convertido para a moeda de destino, multiplicando o valor original pela taxa de câmbio obtida


# --- Exemplos de uso ---
# vamos testar a função converter_moeda com alguns exemplos de uso, 
# convertendo valores entre Dólar Americano (USD) e Real Brasileiro (BRL)
# usaremos o if __name__ == "__main__": para garantir que o código de teste só será 
# executado quando o script for executado diretamente, e não quando for importado como módulo em outro script.
if __name__ == "__main__":
  try:
    dolares = 100.0
    reais = converter_moeda(dolares, "usd", "brl")
    print(f"US$ {dolares:.2f} equivalem a R$ {reais:.2f}")

    valor_em_reais = 500.0
    valor_em_dolares = converter_moeda(valor_em_reais, "brl", "usd")
    print(f"R$ {valor_em_reais:.2f} equivalem a US$ {valor_em_dolares:.2f}")

  except Exception as erro: # captura qualquer exceção que ocorra durante a execução do código de teste,
                          # como falha de conexão, taxa de câmbio não encontrada, etc.
    print(f"Erro: {erro}")
