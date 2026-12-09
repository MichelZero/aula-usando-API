# autor: Michel
# data: 09/12/2026

import requests


def _fazer_requisicao(endpoint: str) -> dict:
  """
    Função auxiliar interna para buscar dados na API com fallback automático.
    """
  base_jsdelivr = (
      "https://" + "cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/"
  )
  base_cloudflare = "https://" + "latest.currency-api.pages.dev/v1/"

  urls = [
      f"{base_jsdelivr}{endpoint}",
      f"{base_cloudflare}{endpoint}",
  ]

  ultimo_erro = None
  for url in urls:
    try:
      resposta = requests.get(url, timeout=5)
      resposta.raise_for_status()
      return resposta.json()
    except requests.RequestException as e:
      ultimo_erro = e
      continue

  raise ConnectionError(
      f"Não foi possível conectar à API. Detalhe técnico: {ultimo_erro}"
  )


def listar_moedas_disponiveis() -> dict:
  """
    Retorna um dicionário com todas as siglas e nomes completos das moedas suportadas.
    Ex: {'usd': 'US Dollar', 'brl': 'Brazilian Real', ...}
    """
  return _fazer_requisicao("currencies.min.json")


def converter_moeda(valor: float, moeda_origem: str, moeda_destino: str) -> float:
  """
    Converte um valor entre quaisquer duas moedas suportadas pela API.
    """
  if valor < 0:
    raise ValueError("O valor para conversão não pode ser negativo.")

  origem = moeda_origem.lower().strip()
  destino = moeda_destino.lower().strip()

  if not origem or not destino:
    raise ValueError("As siglas das moedas de origem e destino são obrigatórias.")

  # Se as moedas forem iguais, retorna o próprio valor sem gastar requisição
  if origem == destino:
    return float(valor)

  try:
    dados = _fazer_requisicao(f"currencies/{origem}.min.json")
  except ConnectionError:
    raise ValueError(
        f"Moeda de origem '{origem.upper()}' inválida ou erro de conexão."
    )

  taxa = dados.get(origem, {}).get(destino)
  if taxa is None:
    raise ValueError(
        f"Moeda de destino '{destino.upper()}' não encontrada para '{origem.upper()}'."
    )

  return valor * taxa


# --- Exemplos de uso com várias moedas ---
if __name__ == "__main__":
  try:
    # 1. Euro (EUR) para Real (BRL)
    print(f"100 EUR -> {converter_moeda(100, 'eur', 'brl'):.2f} BRL")

    # 2. Libra Esterlina (GBP) para Iene Japonês (JPY)
    print(f"50 GBP -> {converter_moeda(50, 'gbp', 'jpy'):.2f} JPY")

    # 3. Bitcoin (BTC) para Dólar (USD)
    print(f"0.05 BTC -> {converter_moeda(0.05, 'btc', 'usd'):.2f} USD")

    # 4. Consultar o nome oficial de algumas siglas disponíveis
    moedas = listar_moedas_disponiveis()
    print(f"\nTotal de moedas suportadas: {len(moedas)}")
    print(f"Sigla 'ars' significa: {moedas.get('ars')}")

  except Exception as erro:
    print(f"Erro: {erro}")
