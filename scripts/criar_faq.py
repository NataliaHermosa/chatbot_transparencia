import json
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")

FAQ = {
    "url": "https://transparencia.matadesaojoao.ba.gov.br/perguntas-frequentes",
    "caminho": "/faq-manual",
    "status": "manual",
    "conteudo": """FAQ — Perguntas Frequentes sobre o Portal da Transparência de Mata de São João

SOBRE O PORTAL

Pergunta: O que é o Portal da Transparência de Mata de São João?
Resposta: O Portal da Transparência é o canal oficial da Prefeitura Municipal de Mata de São João para divulgação de informações públicas sobre a gestão municipal. Nele você encontra dados sobre receitas, despesas, licitações, contratos, servidores, obras e muito mais. Acesse: https://transparencia.matadesaojoao.ba.gov.br

Pergunta: Quem pode acessar o Portal da Transparência?
Resposta: Qualquer cidadão pode acessar o portal gratuitamente, sem necessidade de cadastro ou identificação. O acesso é livre e irrestrito, garantido pela Lei de Acesso à Informação (Lei nº 12.527/2011).

Pergunta: O portal é atualizado com que frequência?
Resposta: Os dados do portal são atualizados regularmente. Receitas e despesas são atualizadas mensalmente. Licitações e contratos são publicados assim que formalizados. O portal indica a data da última atualização em cada seção.

SOBRE A LEI DE ACESSO À INFORMAÇÃO

Pergunta: O que é a Lei de Acesso à Informação?
Resposta: A Lei de Acesso à Informação (LAI), Lei Federal nº 12.527/2011, garante a todo cidadão o direito de solicitar e receber informações públicas dos órgãos e entidades do governo. Ela obriga o poder público a divulgar informações de forma proativa e a responder pedidos de informação em até 20 dias. Consulte o texto completo em: https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm

Pergunta: Quais informações o município é obrigado a divulgar?
Resposta: O município é obrigado a divulgar: receitas e despesas, licitações e contratos, remuneração de servidores, obras e investimentos, programas e ações governamentais, respostas a pedidos de acesso à informação, e relatórios de gestão fiscal como o RREO e o RGF.

Pergunta: Existe prazo para o município responder pedidos de informação?
Resposta: Sim. O município tem até 20 dias corridos para responder, podendo prorrogar por mais 10 dias mediante justificativa. Em caso de negativa, o cidadão pode apresentar recurso em até 10 dias.

SOBRE RECEITAS

Pergunta: O que são as receitas municipais?
Resposta: Receitas municipais são todos os recursos financeiros arrecadados pelo município para custear seus serviços e investimentos. As principais fontes são: FPM (Fundo de Participação dos Municípios), ICMS, ISS, IPTU, royalties do petróleo e transferências federais e estaduais para saúde e educação.

Pergunta: O que é o FPM?
Resposta: O FPM (Fundo de Participação dos Municípios) é um repasse federal obrigatório calculado com base na população e renda per capita do município. É uma das principais fontes de receita de Mata de São João.

Pergunta: Como consultar as receitas do município?
Resposta: Acesse a seção de Receitas no portal, selecione o ano e utilize os filtros disponíveis. Você pode consultar por categoria, fonte ou período. Link direto: https://transparencia.matadesaojoao.ba.gov.br/receitas

Pergunta: O município de Mata de São João recebe royalties do petróleo?
Resposta: Sim. Mata de São João recebe royalties por estar localizada na área de produção petrolífera do litoral baiano. Esses recursos são registrados como receita e podem ser consultados no portal na seção de receitas.

SOBRE DESPESAS

Pergunta: O que é a despesa pública?
Resposta: A despesa pública é o conjunto de dispêndios realizados para o funcionamento e manutenção dos serviços públicos prestados à sociedade. Inclui pagamento de servidores, compra de materiais, contratação de serviços, obras e investimentos.

Pergunta: Quais são os estágios da despesa pública?
Resposta: A despesa pública passa por três estágios: 1) Empenho: reserva do valor no orçamento para uma finalidade específica. 2) Liquidação: confirmação de que o serviço ou produto foi entregue conforme contratado. 3) Pagamento: transferência efetiva do recurso ao fornecedor ou servidor.

Pergunta: Como consultar as despesas do município?
Resposta: Acesse a seção de Despesas no portal e utilize os filtros por ano, secretaria, elemento de despesa ou credor. Link direto: https://transparencia.matadesaojoao.ba.gov.br/despesa

Pergunta: O município aplica o mínimo obrigatório em saúde e educação?
Resposta: A Constituição Federal exige que municípios apliquem no mínimo 15% das receitas em saúde e 25% em educação. O portal publica os percentuais aplicados por Mata de São João nos relatórios de gestão fiscal.

SOBRE LICITAÇÕES

Pergunta: O que é uma licitação?
Resposta: Licitação é o processo legal obrigatório para que o poder público contrate obras, serviços ou compre materiais. O objetivo é garantir transparência, competitividade e economicidade nas contratações públicas.

Pergunta: Quais são as modalidades de licitação?
Resposta: As principais modalidades são: Pregão (mais comum para compras e serviços), Concorrência (para contratos de maior valor), Tomada de Preços, Convite e Dispensa de Licitação (para valores baixos ou situações específicas previstas em lei).

Pergunta: Como consultar as licitações de Mata de São João?
Resposta: Acesse a seção de Licitações no portal para ver todos os processos licitatórios, editais, resultados e atas. Link direto: https://transparencia.matadesaojoao.ba.gov.br/licitacoes

Pergunta: Como participar de uma licitação do município?
Resposta: Acesse o portal, baixe o edital da licitação desejada, verifique os requisitos de habilitação e siga as instruções para envio da proposta. Em caso de dúvidas, entre em contato com a Secretaria de Administração pelo e-SIC.

SOBRE CONTRATOS

Pergunta: Como consultar os contratos do município?
Resposta: Acesse a seção de Contratos no portal para ver todos os contratos e convênios firmados pelo município, incluindo objeto, valor, prazo e empresa contratada. Link direto: https://transparencia.matadesaojoao.ba.gov.br/contratos

Pergunta: O que é um convênio?
Resposta: Convênio é um acordo entre o município e o governo federal ou estadual para execução de programas e projetos de interesse comum, geralmente com repasse de recursos. Os convênios são publicados na seção de Contratos do portal.

SOBRE SERVIDORES

Pergunta: Como consultar a remuneração dos servidores?
Resposta: Acesse a seção de Servidores no portal para consultar o quadro de pessoal e as remunerações por cargo e secretaria. Link direto: https://transparencia.matadesaojoao.ba.gov.br/servidores

Pergunta: O que são diárias e passagens?
Resposta: Diárias são valores pagos a servidores para cobrir despesas de alimentação e hospedagem em viagens a serviço. Passagens são os custos de transporte. Ambas são publicadas no portal na seção de Diárias e Passagens.

SOBRE OBRAS

Pergunta: Como acompanhar as obras do município?
Resposta: Acesse a seção de Obras no portal para ver todas as obras contratadas, em andamento e concluídas, com informações sobre localização, valor, empresa responsável e percentual de execução. Link direto: https://transparencia.matadesaojoao.ba.gov.br/obras

Pergunta: O que são obras paralisadas?
Resposta: Obras paralisadas são aquelas que tiveram sua execução interrompida por qualquer motivo. O município é obrigado a publicar essas informações no portal. Consulte em: https://transparencia.matadesaojoao.ba.gov.br/obras-paralisadas

SOBRE O e-SIC

Pergunta: O que é o e-SIC?
Resposta: O e-SIC (Sistema Eletrônico de Informação ao Cidadão) é o canal oficial para solicitar informações ao município que não estejam disponíveis no portal. Qualquer cidadão pode registrar um pedido sem precisar justificar o motivo. Acesse: https://transparencia.matadesaojoao.ba.gov.br/esic

Pergunta: Como fazer um pedido de informação pelo e-SIC?
Resposta: Acesse o e-SIC no portal, preencha o formulário com sua solicitação e aguarde a resposta em até 20 dias. Você receberá um número de protocolo para acompanhar o andamento do pedido.

SOBRE RELATÓRIOS FISCAIS

Pergunta: O que é o RREO?
Resposta: O RREO (Relatório Resumido de Execução Orçamentária) é um relatório bimestral obrigatório que demonstra a execução do orçamento municipal, comparando receitas previstas com as arrecadadas e despesas fixadas com as executadas. Consulte em: https://transparencia.matadesaojoao.ba.gov.br/rreo

Pergunta: O que é o RGF?
Resposta: O RGF (Relatório de Gestão Fiscal) é um relatório quadrimestral que demonstra o cumprimento dos limites estabelecidos pela Lei de Responsabilidade Fiscal, incluindo gastos com pessoal e dívida pública.

Pergunta: O que é o PPA?
Resposta: O PPA (Plano Plurianual) é o instrumento de planejamento governamental que estabelece as diretrizes, objetivos e metas da administração municipal para um período de quatro anos. Consulte em: https://transparencia.matadesaojoao.ba.gov.br/ppa

Pergunta: O que é a LDO?
Resposta: A LDO (Lei de Diretrizes Orçamentárias) estabelece as metas e prioridades para o exercício financeiro seguinte, orientando a elaboração do orçamento anual. Consulte em: https://transparencia.matadesaojoao.ba.gov.br/ldo

Pergunta: O que é a LOA?
Resposta: A LOA (Lei Orçamentária Anual) é o orçamento do município, que estima as receitas e fixa as despesas para o exercício financeiro. Consulte em: https://transparencia.matadesaojoao.ba.gov.br/loa

SOBRE A OUVIDORIA

Pergunta: Qual a diferença entre o e-SIC e a Ouvidoria?
Resposta: O e-SIC é para pedidos de acesso a informações públicas específicas. A Ouvidoria é o canal para registrar reclamações, sugestões, elogios e denúncias sobre os serviços municipais. Acesse a Ouvidoria em: https://transparencia.matadesaojoao.ba.gov.br/ouvidoria
"""
}

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    caminho = os.path.join(OUTPUT_DIR, "faq.json")
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(FAQ, f, ensure_ascii=False, indent=2)
    print(f"FAQ criado com sucesso em: {caminho}")
    print(f"Total de caracteres: {len(FAQ['conteudo'])}")

if __name__ == "__main__":
    main()