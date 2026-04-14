import json

for nome in ['licitacoes', 'receitas']:
    with open(f'data/raw/{nome}.json', encoding='utf-8') as f:
        d = json.load(f)
    print(f'=== {nome.upper()} ({len(d["conteudo"])} chars) ===')
    print(d['conteudo'][:600])
    print()