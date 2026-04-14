import json
import os
import time
from playwright.sync_api import sync_playwright

BASE_URL = "https://transparencia.matadesaojoao.ba.gov.br"

PAGINAS = [
    "/homepage",
    "/receitas",
    "/despesas",
    "/licitacoes",
    "/contratos",
    "/servidores",
    "/obras",
    "/esic",
    "/diarias-por-cargos",
    "/diarias-e-passagens",
    "/obras-paralisadas",
    "/ppa",
    "/ldo",
    "/loa",
    "/julgamento-de-contas",
    "/rga",
    "/editais-de-licitacoes",
    "/plano-de-contratacao-anual",
    "/rreo",
    "/ouvidoria",
    "/medicamentos",
    "/regulacao",
    "/saude",
    "/creche",
    "/educacao",
    "/perguntas-frequentes",
    "/audiencias-publicas",
    "/divida-ativa",
    "/transferencias-recebidas",
    "/conselhos",
    "/transferencias-constitucionais",
    "/transferencias-estaduais",
    "/estagiarios",
    "/lei-e-atos-normativos",
    "/estrutura-organizacional",
]

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")


def limpar_texto(texto: str) -> str:
    linhas = [linha.strip() for linha in texto.splitlines()]
    linhas = [linha for linha in linhas if linha]
    return "\n".join(linhas)


def scrape_pagina(page, caminho: str) -> dict:
    url = BASE_URL + caminho
    print(f"Coletando: {url}")
    try:
        page.goto(url, timeout=30000)
        page.wait_for_load_state("networkidle", timeout=20000)
        time.sleep(2)

        texto = page.inner_text("body")
        texto_limpo = limpar_texto(texto)

        print(f"  {len(texto_limpo)} caracteres coletados")
        return {
            "url": url,
            "caminho": caminho,
            "status": "sucesso",
            "conteudo": texto_limpo,
        }

    except Exception as e:
        print(f"  Erro: {e}")
        return {
            "url": url,
            "caminho": caminho,
            "status": "erro",
            "conteudo": "",
            "erro": str(e),
        }


def salvar_resultado(resultado: dict):
    nome = resultado["caminho"].strip("/").replace("/", "_") or "home"
    caminho_arquivo = os.path.join(OUTPUT_DIR, f"{nome}.json")
    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Iniciando coleta de {len(PAGINAS)} páginas com Playwright...\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        resultados = []
        for caminho in PAGINAS:
            resultado = scrape_pagina(page, caminho)
            salvar_resultado(resultado)
            resultados.append(resultado)

        browser.close()

    sucesso = sum(1 for r in resultados if r["status"] == "sucesso")
    print(f"\nColeta finalizada: {sucesso}/{len(PAGINAS)} páginas coletadas.")


if __name__ == "__main__":
    main()