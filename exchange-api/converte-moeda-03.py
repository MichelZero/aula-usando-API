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


def exibir_principais_moedas():
  """
    Exibe uma lista formatada com as 10 principais moedas para referência do usuário.
    """
  principais_moedas = {
      "BRL": "Real Brasileiro",
      "USD": "Dólar Americano",
      "EUR": "Euro",
      "GBP": "Libra Esterlina",
      "JPY": "Iene Japonês",
      "CAD": "Dólar Canadense",
      "AUD": "Dólar Australiano",
      "CHF": "Franco Suíço",
      "CNY": "Yuan Chinês",
      "ARS": "Peso Argentino",
  }

  print("=" * 40)
  print("        10 PRINCIPAIS MOEDAS")
  print("=" * 40)
  for sigla, nome in principais_moedas.items():
    print(f"  {sigla:<5} - {nome}")
  print("=" * 40)
  print("Dica: Você também pode digitar qualquer")
  print("outra sigla suportada (ex: BTC, CLP, MXN).\n")


def iniciar_conversor():
  """
    Controla a interação com o usuário no terminal.
    """
  exibir_principais_moedas()

  try:
    # Aceita tanto ponto quanto vírgula na digitação do valor
    entrada_valor = (
        input("Digite o valor que deseja converter: ").strip().replace(",", ".")
    )
    valor = float(entrada_valor)

    moeda_origem = input("Digite a sigla da moeda de ORIGEM (ex: USD): ").strip()
    moeda_destino = input(
        "Digite a sigla da moeda de DESTINO (ex: BRL): "
    ).strip()

    print("\nBuscando cotação atual...")
    resultado = converter_moeda(valor, moeda_origem, moeda_destino)

    print("-" * 40)
    print(
        f"Resultado: {valor:.2f} {moeda_origem.upper()} = {resultado:.2f} {moeda_destino.upper()}"
    )
    print("-" * 40)

  except ValueError as erro:
    print(f"\nErro nos dados informados: {erro}")
  except Exception as erro:
    print(f"\nOcorreu um erro inesperado: {erro}")


if __name__ == "__main__":
  iniciar_conversor()
