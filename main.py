import streamlit as st
import base64
import re
import plotly.graph_objects as go
from app.chain import criar_chain, perguntar

st.set_page_config(
    page_title="Portal da Transparência — Mata de São João",
    page_icon="🏛️",
    layout="wide",
)

def get_image_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def formatar_resposta(texto: str) -> str:
    texto = re.sub(
        r'\[([^\]]+)\]\((https?://[^\)]+)\)',
        r'<a href="\2" target="_blank">\1</a>',
        texto
    )
    texto = re.sub(
        r'(?<!["\'>])(https?://[^\s<>"\']+)',
        r'<a href="\1" target="_blank">\1</a>',
        texto
    )
    return texto

brasao_b64 = get_image_base64("assets/brasao.png")
hero_b64 = get_image_base64("assets/hero.png")
HERO_URL = f"data:image/png;base64,{hero_b64}"

CARDS = [
    {"icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 12h.01M18 12h.01"/></svg>""", "label": "Receitas", "url": "https://transparencia.matadesaojoao.ba.gov.br/receitas"},
    {"icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="2"/><line x1="2" y1="10" x2="22" y2="10"/></svg>""", "label": "Despesas", "url": "https://transparencia.matadesaojoao.ba.gov.br/despesa"},
    {"icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="16" y2="17"/></svg>""", "label": "Licitações", "url": "https://transparencia.matadesaojoao.ba.gov.br/licitacoes"},
    {"icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M17 3a2.828 2.828 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5L17 3z"/></svg>""", "label": "Contratos", "url": "https://transparencia.matadesaojoao.ba.gov.br/contratos"},
    {"icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>""", "label": "Servidores", "url": "https://transparencia.matadesaojoao.ba.gov.br/servidores"},
    {"icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="2 20 22 20 12 4 2 20"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>""", "label": "Obras", "url": "https://transparencia.matadesaojoao.ba.gov.br/obras"},
    {"icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>""", "label": "e-SIC", "url": "https://transparencia.matadesaojoao.ba.gov.br/esic"},
    {"icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>""", "label": "Ouvidoria", "url": "https://transparencia.matadesaojoao.ba.gov.br/ouvidoria"},
]

SUGESTOES = [
    "Como consulto as despesas?",
    "Onde vejo licitações abertas?",
    "Como acompanhar obras?",
]

st.markdown(f"""
<style>
* {{ box-sizing: border-box; }}
.portal-header {{
    background: #1a2f6e;
    padding: 14px 32px;
    display: flex;
    align-items: center;
    gap: 16px;
    margin: -1rem -1rem 0 -1rem;
}}
.portal-header .header-text p:first-child {{
    color: rgba(255,255,255,0.95);
    font-size: 15px;
    font-weight: 600;
    margin: 0 0 2px 0;
}}
.portal-header .header-text p:last-child {{
    color: rgba(255,255,255,0.65);
    font-size: 12px;
    margin: 0;
}}
.hero-banner {{
    background: linear-gradient(rgba(10,20,80,0.72), rgba(10,20,80,0.72)),
                url('{HERO_URL}') center/cover no-repeat;
    padding: 52px 32px;
    margin: 0 -1rem;
    text-align: center;
}}
.hero-banner h2 {{
    color: #fff;
    font-size: 28px;
    font-weight: 700;
    margin: 0 0 6px 0;
    text-transform: uppercase;
    letter-spacing: 1px;
}}
.hero-banner p {{
    color: rgba(255,255,255,0.8);
    font-size: 15px;
    margin: 0;
}}
.search-bar {{
    background: #1e3a8a;
    padding: 20px 32px;
    margin: 0 -1rem;
    display: flex;
    justify-content: center;
}}
.cards-row {{
    background: #1e3a8a;
    padding: 0 32px 24px;
    margin: 0 -1rem;
    display: flex;
    gap: 12px;
    justify-content: center;
    flex-wrap: wrap;
}}
.portal-card {{
    background: #162d6e;
    border-radius: 12px;
    padding: 18px 14px;
    text-align: center;
    width: 110px;
    cursor: pointer;
    text-decoration: none;
    display: block;
}}
.portal-card:hover {{ background: #0f2055; }}
.portal-card .card-icon {{ display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; margin: 0 auto 8px; }}
.portal-card .card-icon svg {{ width: 28px; height: 28px; }}
.portal-card .card-label {{ color: #fff; font-size: 12px; font-weight: 500; display: block; }}
.mari-panel {{
    background: #f0f4ff;
    border-radius: 16px;
    border: 1.5px solid #c7d4f5;
    overflow: hidden;
    height: 100%;
}}
.mari-header {{
    background: #1a2f6e;
    padding: 14px 16px;
    display: flex;
    align-items: center;
    gap: 10px;
}}
.mari-avatar {{
    width: 38px; height: 38px;
    border-radius: 50%;
    background: #f0c040;
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0;
}}
.mari-header-info strong {{ color: #fff; font-size: 13px; display: block; }}
.mari-header-info span {{ color: rgba(255,255,255,0.65); font-size: 11px; }}
.online-dot {{
    width: 8px; height: 8px;
    border-radius: 50%;
    background: #22c55e;
    margin-left: auto;
    flex-shrink: 0;
}}
.msg-bot {{
    background: #fff;
    border-left: 3px solid #1a2f6e;
    padding: 10px 14px;
    border-radius: 0 8px 8px 0;
    margin: 8px 0;
    font-size: 14px;
}}
.msg-user {{
    background: #e8eeff;
    border-left: 3px solid #f0c040;
    padding: 10px 14px;
    border-radius: 0 8px 8px 0;
    margin: 8px 0;
    font-size: 14px;
}}
.msg-name {{ font-size: 10px; font-weight: 600; color: #1a2f6e; margin-bottom: 3px; }}
#MainMenu {{visibility: hidden;}}
footer {{visibility: hidden;}}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(f"""
<div class="portal-header">
    <img src="data:image/png;base64,{brasao_b64}"
         style="height:64px;width:auto;object-fit:contain;flex-shrink:0;">
    <div class="header-text">
        <p>Portal da Transparência</p>
        <p>Prefeitura Municipal de Mata de São João - BA</p>
    </div>
</div>
""", unsafe_allow_html=True)

# Hero
st.markdown("""
<div class="hero-banner">
    <h2>Transparência &amp; Compromisso</h2>
    <p>Acesso livre e gratuito às informações públicas do município</p>
</div>
""", unsafe_allow_html=True)

# Busca
st.markdown("""
<div class="search-bar">
    <form style="display:flex;gap:10px;width:100%;max-width:700px;" onsubmit="return false;">
        <input type="text" placeholder="O que você procura?"
               style="flex:1;padding:12px 20px;border-radius:30px;border:none;font-size:15px;outline:none;">
        <button style="background:#fff;color:#1a2f6e;border:none;border-radius:30px;
                       padding:12px 28px;font-size:15px;font-weight:600;cursor:pointer;">
            Buscar
        </button>
    </form>
</div>
""", unsafe_allow_html=True)

# Cards
cards_html = '<div class="cards-row">'
for card in CARDS:
    cards_html += f"""
    <a class="portal-card" href="{card['url']}" target="_blank">
        <span class="card-icon">{card['icon']}</span>
        <span class="card-label">{card['label']}</span>
    </a>"""
cards_html += "</div>"
st.markdown(cards_html, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Session state
for key, val in {
    "etapa": "boas_vindas",
    "nome": "",
    "historico": [],
    "chain": None,
}.items():
    if key not in st.session_state:
        st.session_state[key] = val

def resetar_conversa():
    st.session_state.etapa = "boas_vindas"
    st.session_state.nome = ""
    st.session_state.historico = []
    st.session_state.chain = None

# Layout principal — painel + Mari lado a lado
col_painel, col_mari = st.columns([2.2, 0.8], vertical_alignment="top")

with col_painel:
    st.markdown("### 📊 Painel de Indicadores Financeiros")
    st.caption("Fonte: Portal da Transparência de Mata de São João")

    tab1, tab2 = st.tabs(["2025 — Ano completo", "2026 — Janeiro a Março"])

    with tab1:
        c1, c2, c3 = st.columns(3)
        c1.metric("Receita Arrecadada", "R$ 461,9 Mi", "+3,2% acima do previsto")
        c2.metric("Despesa Liquidada", "R$ 417,1 Mi", "")
        c3.metric("Despesa Paga", "R$ 3,22 Bi", "")

        fig1 = go.Figure()
        fig1.add_trace(go.Bar(name="Prevista", x=["Receita"], y=[447567030], marker_color="#f0a500"))
        fig1.add_trace(go.Bar(name="Arrecadada", x=["Receita"], y=[461950806], marker_color="#22c55e"))
        fig1.update_layout(title="Receita 2025", barmode="group",
                           plot_bgcolor="white", paper_bgcolor="white",
                           height=260, margin=dict(t=40, b=20, l=20, r=20))

        fig2 = go.Figure()
        fig2.add_trace(go.Bar(name="Empenhado", x=["Despesa"], y=[3693778307], marker_color="#f0a500"))
        fig2.add_trace(go.Bar(name="Liquidado", x=["Despesa"], y=[417081073], marker_color="#3b82f6"))
        fig2.add_trace(go.Bar(name="Pago", x=["Despesa"], y=[3223678520], marker_color="#22c55e"))
        fig2.update_layout(title="Despesa 2025", barmode="group",
                           plot_bgcolor="white", paper_bgcolor="white",
                           height=260, margin=dict(t=40, b=20, l=20, r=20))

        g1, g2 = st.columns(2)
        with g1:
            st.plotly_chart(fig1, use_container_width=True)
        with g2:
            st.plotly_chart(fig2, use_container_width=True)

    with tab2:
        c1, c2, c3 = st.columns(3)
        c1.metric("Receita Arrecadada", "R$ 132,9 Mi", "de R$ 522,8 Mi previstos")
        c2.metric("Despesa Liquidada", "R$ 3,9 Mi", "")
        c3.metric("Despesa Paga", "R$ 5,0 Mi", "")

        fig3 = go.Figure()
        fig3.add_trace(go.Bar(name="Prevista", x=["Receita"], y=[522835464], marker_color="#f0a500"))
        fig3.add_trace(go.Bar(name="Arrecadada", x=["Receita"], y=[132946302], marker_color="#22c55e"))
        fig3.update_layout(title="Receita 2026 (jan-mar)", barmode="group",
                           plot_bgcolor="white", paper_bgcolor="white",
                           height=260, margin=dict(t=40, b=20, l=20, r=20))

        fig4 = go.Figure()
        fig4.add_trace(go.Bar(name="Empenhado", x=["Despesa"], y=[48157156], marker_color="#f0a500"))
        fig4.add_trace(go.Bar(name="Liquidado", x=["Despesa"], y=[3979340], marker_color="#3b82f6"))
        fig4.add_trace(go.Bar(name="Pago", x=["Despesa"], y=[5052405], marker_color="#22c55e"))
        fig4.update_layout(title="Despesa 2026 (jan-mar)", barmode="group",
                           plot_bgcolor="white", paper_bgcolor="white",
                           height=260, margin=dict(t=40, b=20, l=20, r=20))

        g3, g4 = st.columns(2)
        with g3:
            st.plotly_chart(fig3, use_container_width=True)
        with g4:
            st.plotly_chart(fig4, use_container_width=True)

with col_mari:
    st.markdown("""
    <div style="padding-top: 140px;">
    <div class="mari-header">
        <div class="mari-avatar">
            <svg viewBox="0 0 20 20" fill="none" style="width:20px;height:20px;">
                <circle cx="10" cy="7" r="3.5" fill="#1a2f6e"/>
                <path d="M3 18c0-3.87 3.13-7 7-7s7 3.13 7 7" stroke="#1a2f6e" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
        </div>
        <div class="mari-header-info">
            <strong>Mari — Assistente Virtual</strong>
            <span>Portal da Transparência</span>
        </div>
        <div class="online-dot"></div>
    </div>
    </div>
    """, unsafe_allow_html=True)

    # Histórico de mensagens
    if st.session_state.etapa == "boas_vindas":
        st.markdown("""
        <div class="msg-bot">
            <div class="msg-name">Mari</div>
            Olá! Seja muito bem-vindo(a) ao Portal da Transparência de Mata de São João. 😊<br><br>
            Sou a <strong>Mari</strong>, sua assistente virtual. Estou aqui para ajudar você a
            encontrar informações sobre receitas, despesas, licitações, contratos e muito mais.<br><br>
            Antes de começarmos, como posso te chamar?
        </div>
        """, unsafe_allow_html=True)

        with st.form("form_nome", clear_on_submit=True):
            nome_input = st.text_input("Seu nome:", placeholder="Digite seu nome aqui...")
            submitted = st.form_submit_button("Começar conversa →", use_container_width=True)
            if submitted and nome_input.strip():
                st.session_state.nome = nome_input.strip().split()[0].capitalize()
                st.session_state.etapa = "chat"
                with st.spinner("Iniciando Mari..."):
                    st.session_state.chain = criar_chain(
                        nome_usuario=st.session_state.nome
                    )
                st.session_state.historico.append({
                    "role": "bot",
                    "content": f"Que nome lindo, {st.session_state.nome}! 😊 Fico feliz em te atender. Em que posso ajudar você hoje?"
                })
                st.rerun()

    elif st.session_state.etapa == "chat":
        # Botão nova conversa
        if st.button("🔄 Nova conversa", use_container_width=True):
            resetar_conversa()
            st.rerun()

        for msg in st.session_state.historico:
            if msg["role"] == "bot":
                st.markdown(f"""
                <div class="msg-bot">
                    <div class="msg-name">Mari</div>
                    {formatar_resposta(msg["content"])}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="msg-user">
                    <div class="msg-name" style="color:#b8860b;">{st.session_state.nome}</div>
                    {msg["content"]}
                </div>
                """, unsafe_allow_html=True)

        st.markdown("**💡 Perguntas rápidas:**")
        for i, sugestao in enumerate(SUGESTOES):
            if st.button(sugestao, key=f"sug_{i}", use_container_width=True):
                st.session_state.historico.append({"role": "user", "content": sugestao})
                with st.spinner("Mari está digitando..."):
                    resposta = perguntar(st.session_state.chain, sugestao)
                st.session_state.historico.append({"role": "bot", "content": resposta})
                st.rerun()

        st.markdown("---")
        with st.form("form_chat", clear_on_submit=True):
            pergunta = st.text_input(
                "Sua pergunta:",
                placeholder="Digite sua dúvida...",
            )
            enviar = st.form_submit_button("Enviar →", use_container_width=True)
            if enviar and pergunta.strip():
                st.session_state.historico.append({"role": "user", "content": pergunta.strip()})
                with st.spinner("Mari está digitando..."):
                    resposta = perguntar(st.session_state.chain, pergunta.strip())
                st.session_state.historico.append({"role": "bot", "content": resposta})
                st.rerun()

# Rodapé
with open("assets/rodape.html", encoding="utf-8") as f:
    rodape_html = f.read()
st.markdown(rodape_html, unsafe_allow_html=True)