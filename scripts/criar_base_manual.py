import json
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")

BASE_MANUAL = {
    "receitas": {
        "url": "https://transparencia.matadesaojoao.ba.gov.br/receitas",
        "caminho": "/receitas",
        "status": "manual",
        "conteudo": """Receitas do Município de Mata de São João
        
O município de Mata de São João registra suas receitas no Portal da Transparência, 
permitindo que qualquer cidadão consulte como o dinheiro público é arrecadado.

Principais fontes de receita do município:
- FPM (Fundo de Participação dos Municípios): repasse federal calculado com base na população e renda per capita do município.
- ICMS (Imposto sobre Circulação de Mercadorias e Serviços): parcela do imposto estadual repassada ao município.
- ISS (Imposto Sobre Serviços): imposto municipal cobrado sobre prestação de serviços.
- IPTU (Imposto Predial e Territorial Urbano): imposto sobre propriedades urbanas.
- Transferências da União e do Estado: recursos para saúde, educação e assistência social.
- Royalties do petróleo: Mata de São João recebe royalties por estar na área de produção petrolífera do litoral baiano.

Como consultar:
Acesse a seção Receitas no portal, selecione o ano desejado e utilize os filtros disponíveis 
para visualizar receitas por categoria, fonte ou período.

Para consultar: https://transparencia.matadesaojoao.ba.gov.br/receitas
"""
    },
    "despesas": {
        "url": "https://transparencia.matadesaojoao.ba.gov.br/despesas",
        "caminho": "/despesas",
        "status": "manual",
        "conteudo": """Despesas do Município de Mata de São João

O portal de transparência publica todas as despesas realizadas pelo município, 
seguindo as exigências da Lei de Responsabilidade Fiscal e da Lei de Acesso à Informação.

Como as despesas são classificadas:
- Por secretaria: Saúde, Educação, Infraestrutura, Administração, entre outras.
- Por elemento de despesa: pessoal, material de consumo, serviços de terceiros, obras, etc.
- Por fonte de recurso: próprios do município, transferências federais ou estaduais.
- Por função: área de atuação como saúde, educação, segurança, urbanismo.

Estágios da despesa pública:
1. Empenho: reserva do valor no orçamento para uma finalidade.
2. Liquidação: confirmação de que o serviço ou produto foi entregue.
3. Pagamento: transferência efetiva do recurso ao fornecedor ou servidor.

Como consultar:
Acesse a seção Despesas no portal, filtre por ano, secretaria ou tipo de despesa.

Para consultar: https://transparencia.matadesaojoao.ba.gov.br/despesas
"""
    },
    "obras": {
        "url": "https://transparencia.matadesaojoao.ba.gov.br/obras",
        "caminho": "/obras",
        "status": "manual",
        "conteudo": """Obras e Investimentos de Mata de São João

O município publica informações sobre obras contratadas, em andamento e concluídas.

Informações disponíveis sobre cada obra:
- Descrição e localização da obra
- Valor contratado e empresa responsável
- Percentual de execução física e financeira
- Fonte de recurso (próprio, federal ou estadual)
- Prazo de execução

Tipos de obras realizadas pelo município:
- Pavimentação e recuperação de vias
- Construção e reforma de escolas e creches
- Unidades de saúde e postos médicos
- Praças e equipamentos de lazer
- Sistemas de saneamento básico

Para acompanhar obras paralisadas, acesse a seção específica no portal.

Para consultar: https://transparencia.matadesaojoao.ba.gov.br/obras
"""
    },
    "esic": {
        "url": "https://transparencia.matadesaojoao.ba.gov.br/esic",
        "caminho": "/esic",
        "status": "manual",
        "conteudo": """e-SIC — Sistema Eletrônico de Informação ao Cidadão de Mata de São João

O e-SIC é o canal oficial para que qualquer cidadão possa solicitar informações 
ao município de Mata de São João, garantido pela Lei de Acesso à Informação (Lei nº 12.527/2011).

Como funciona:
1. O cidadão registra um pedido de informação pelo portal.
2. O município tem até 20 dias para responder, prorrogáveis por mais 10 dias.
3. A resposta é enviada pelo próprio sistema.
4. Em caso de negativa, o cidadão pode apresentar recurso.

Quem pode usar:
Qualquer pessoa física ou jurídica, sem necessidade de justificar o motivo do pedido.

Informações que podem ser solicitadas:
- Dados sobre contratos, licitações e fornecedores
- Salários e quadro de servidores
- Gastos com obras e serviços
- Qualquer informação produzida ou custodiada pelo município

O que NÃO pode ser solicitado:
- Informações sigilosas classificadas por lei
- Dados pessoais de terceiros protegidos por privacidade

Para registrar uma solicitação: https://transparencia.matadesaojoao.ba.gov.br/esic
"""
    },
    "divida-ativa": {
        "url": "https://transparencia.matadesaojoao.ba.gov.br/divida-ativa",
        "caminho": "/divida-ativa",
        "status": "manual",
        "conteudo": """Dívida Ativa do Município de Mata de São João

A dívida ativa municipal é o conjunto de créditos do município não pagos 
nos prazos previstos, inscritos formalmente para cobrança.

O que compõe a dívida ativa:
- IPTU não pago
- ISS não recolhido por prestadores de serviços
- Taxas municipais em atraso
- Multas administrativas não quitadas

Como funciona a cobrança:
1. O débito vence e não é pago.
2. O município inscreve o débito na dívida ativa.
3. É emitida a Certidão de Dívida Ativa (CDA).
4. O município pode cobrar judicialmente via execução fiscal.

O contribuinte pode regularizar sua situação pagando o débito ou 
solicitando parcelamento junto à Secretaria de Finanças do município.

Para consultar: https://transparencia.matadesaojoao.ba.gov.br/divida-ativa
"""
    },
    "conselhos": {
        "url": "https://transparencia.matadesaojoao.ba.gov.br/conselhos",
        "caminho": "/conselhos",
        "status": "manual",
        "conteudo": """Conselhos Municipais de Mata de São João

Os conselhos municipais são órgãos de participação popular que fiscalizam 
e deliberam sobre políticas públicas em diversas áreas.

Principais conselhos do município:
- Conselho Municipal de Saúde (CMS): fiscaliza ações e gastos da saúde pública.
- Conselho Municipal de Educação (CME): acompanha as políticas educacionais.
- Conselho de Assistência Social (CMAS): supervisiona programas sociais.
- Conselho Tutelar: defende os direitos de crianças e adolescentes.
- Conselho Municipal de Meio Ambiente: acompanha questões ambientais.

Como participar:
Os conselhos são compostos por representantes do poder público e da sociedade civil.
As reuniões são abertas ao público e as deliberações são publicadas em ata.

Para consultar composição e atas: https://transparencia.matadesaojoao.ba.gov.br/conselhos
"""
    },
    "educacao": {
        "url": "https://transparencia.matadesaojoao.ba.gov.br/educacao",
        "caminho": "/educacao",
        "status": "manual",
        "conteudo": """Educação — Transparência de Mata de São João

O município publica dados sobre investimentos e ações na área de educação,
seguindo as exigências do FUNDEB e da legislação federal.

Informações disponíveis:
- Gastos com educação por fonte de recurso
- Número de alunos matriculados na rede municipal
- Obras em escolas e creches
- Programas federais como PNAE (merenda escolar) e PNATE (transporte escolar)

Índice Mínimo de Aplicação em Educação:
A Constituição Federal exige que municípios apliquem no mínimo 25% 
de suas receitas de impostos em educação. O portal publica o percentual 
aplicado pelo município de Mata de São João.

Para consultar: https://transparencia.matadesaojoao.ba.gov.br/educacao
"""
    },
    "saude": {
        "url": "https://transparencia.matadesaojoao.ba.gov.br/saude",
        "caminho": "/saude",
        "status": "manual",
        "conteudo": """Saúde — Transparência de Mata de São João

O município publica informações sobre gastos e ações na área de saúde pública.

Informações disponíveis:
- Gastos com saúde por programa e ação
- Transferências federais do SUS recebidas
- Obras em unidades de saúde
- Programas de atenção básica e especializada

Índice Mínimo de Aplicação em Saúde:
A lei exige que municípios apliquem no mínimo 15% de suas receitas em saúde.
O portal publica o percentual aplicado por Mata de São João.

Unidades de saúde do município:
- Unidades Básicas de Saúde (UBS)
- Centro de Especialidades
- Serviços de urgência e emergência

Para consultar: https://transparencia.matadesaojoao.ba.gov.br/saude
"""
    },
}


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    criados = 0
    for nome, conteudo in BASE_MANUAL.items():
        caminho_arquivo = os.path.join(OUTPUT_DIR, f"{nome}.json")
        with open(caminho_arquivo, "w", encoding="utf-8") as f:
            json.dump(conteudo, f, ensure_ascii=False, indent=2)
        print(f"Criado: {nome}.json")
        criados += 1
    print(f"\n{criados} arquivos de base manual criados com sucesso.")


if __name__ == "__main__":
    main()