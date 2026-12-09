# Como funciona a montagem da URL da Exchange API

As URLs dessa API funcionam como um caminho direto para arquivos JSON estáticos hospedados em redes de distribuição (CDNs), seguindo uma estrutura fixa de versão, data e moeda base.

## 1. URL Principal (`jsDelivr`)

Quando o código monta a string para converter a partir do dólar (`usd`), o endereço final gerado segue esta estrutura:

`https://jsdelivr.net`

| Parte da URL | O que significa |
| :--- | :--- |
| `https://jsdelivr.net` | Servidor CDN gratuito que distribui pacotes publicados no NPM diretamente via requisição HTTP. |
| `@fawazahmed0/currency-api` | Nome do pacote onde o criador da API hospeda os arquivos de cotação. |
| `@latest` | Define a **data** da cotação. Usar `latest` busca a mais recente, mas pode ser substituído por uma data no formato `AAAA-MM-DD` (ex: `@2026-12-08`). |
| `/v1/currencies/` | Indica a versão da API (`v1`) e o diretório onde ficam os arquivos separados por moeda base. |
| `usd.min.json` | O arquivo final: `usd` é a moeda de origem em minúsculo, `.min` indica que o JSON está minificado (mais leve) e `.json` é o formato dos dados. |

## 2. URL de Fallback (`Cloudflare`)

Caso o servidor principal (`jsDelivr`) fique fora do ar, o código utiliza um endereço alternativo hospedado na Cloudflare:

`https://pages.dev`

* **Subdomínio dinâmico (`latest.currency-api.pages.dev`):** Diferente do `jsDelivr`, na Cloudflare a data vai logo no início do endereço (`latest.` ou `2026-12-08.`).
* **Caminho final (`/v1/currencies/usd.min.json`):** Mantém exatamente a mesma estrutura de pastas e nome de arquivo da URL principal.
