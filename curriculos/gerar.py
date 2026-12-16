"""Gera os 4 currículos (HTML) a partir de fatos do perfil.md. Rodar: python3 curriculos/gerar.py"""
import html, pathlib

OUT = pathlib.Path(__file__).parent

CONTATO = ("São Paulo – SP · disponível para mudança (PR e SC) · CNH B · disponível para viagens<br>"
           "(11) 95404-1701 · guilhermehenrique0809@gmail.com · linkedin.com/in/guilhermebrandao8 · github.com/gui-brandao")

FORMACAO = "Tecnólogo em Análise e Desenvolvimento de Sistemas — Universidade Cruzeiro do Sul · 2024 – 2025"
CURSOS = ("Indústria 5.0 (Escola Politécnica da USP) · Python para Ciência de Dados (USP) · Python e Data Science (Udemy) · "
          "Bootcamp Santander Fullstack Developer (DIO) · JavaScript com Node.js (Udemy) · Computação em Nuvem (CIEE) · "
          "Perícia Forense Computacional (Cruzeiro do Sul)")
IDIOMAS = "Português (nativo) · Inglês (intermediário: leitura de documentação técnica, escrita e reuniões)"

AGENTE_FOMENTO = ("<b>Agente de Fomento AI</b>: assistente de editais de fomento com RAG sobre uma base própria: coleta chamadas de "
                  "fontes oficiais (Finep, FAPESP, CNPq, BNDES), ranqueia por score ponderado e envia ao LLM só o contexto "
                  "recuperado, com citação literal do edital; analisa PDFs de editais e dá nota de aderência de 0 a 100. "
                  "Next.js, TypeScript, Zod, Gemini/Groq/Cerebras com fallback, Vitest, deploy na Vercel.")
PONTO = ("<b>Sistema de ponto eletrônico</b>: React/Vite, Tailwind e Supabase (PostgreSQL), com funções no banco (RPC) para "
         "registro de ponto, banco de horas, fluxo de aprovação pelo gestor e exportação em CSV.")
DASH = "<b>Dashboard financeiro interativo</b>: HTML e Chart.js, com fluxo de caixa, receitas, despesas, KPIs e alertas."

PARQUE = ("Consultor de Inovação", "Parque Tecnológico de Santo André — Incubadora Savoya", "Santo André – SP · mar/2026 – atual")
IDEAL = ("Desenvolvedor (Front-End / SEO Técnico)", "Grupo Ideal Trends", "São Paulo – SP · out/2022 – mar/2026")
SIS = ("Assistente Administrativo (Aprendiz)", "Sociedade Instrução e Socorros", "São Paulo – SP · mar/2021 – jun/2022")
SIS_B = ["Digitalizei e organizei documentos, controlei lançamentos contábeis em planilhas e apoiei a prestação de contas à prefeitura."]

I_SF = "Integrei o Salesforce a aplicações internas via APIs REST, automatizando o fluxo de dados entre o CRM e os sistemas da empresa."
I_N8N = "Criei workflows no n8n e automações com IA que eliminaram etapas manuais de processos operacionais."
I_WEB = "Desenvolvi e mantive aplicações web em JavaScript (ES6+), PHP, jQuery e SQL; refatorei código para melhorar desempenho e manutenção."
I_CWV = "Melhorei indicadores de Core Web Vitals e monitorei o desempenho com Google Analytics e Search Console, em time ágil com versionamento em Git."

P_TRIAGEM = ("Construí um agente de IA para a triagem do edital de incubação de 2026: com instruções de sistema e um prompt padrão, ele lê "
             "diariamente as respostas do formulário, os pitches e os sites, avalia cada proposta pelo framework KTH Innovation Readiness "
             "Level e gera relatórios individuais e uma planilha comparativa para um comitê de seis avaliadores.")
P_SKILLS = ("Criei skills e prompts reutilizáveis para tarefas recorrentes da equipe, como o diagnóstico de maturidade de startups e o "
            "planejamento de projetos, padronizando a saída dos agentes.")
P_FUNC = ("Criei uma função de integração reutilizável (Deluge + API REST) que vincula todos os módulos de entrada do CRM às entidades "
          "centrais, com deduplicação por e-mail e CNPJ normalizados e campos de status para acompanhar cada execução.")
P_INTEG = ("Integrei via API as entradas do CRM (formulários do site, Google Forms, agendamentos via Zoho Bookings e e-mails do Gmail) e "
           "conectei Zoho CRM e Zoho Projects por uma função que cria o projeto e devolve o link ao registro de origem.")
P_MODELO = ("Desenhei do zero o modelo de dados da incubadora no Zoho CRM (Pessoas, Empresas e Interações, alimentadas por mais de 15 "
            "módulos de entrada); em ago/2026 a base reunia cerca de 1.000 pessoas, 450 empresas e 1.500 interações.")
P_PAINEL = "Desenvolvi o painel web da incubadora (Vercel, com Google Sheets como base de dados), integrado ao quadro de tarefas da equipe."
P_MANUAIS = "Escrevi manuais e guias de uso para que outras equipes consigam usar e manter as ferramentas."

CVS = {
    "A_Automacao_IA": dict(
        titulo="Analista de Automação e IA · Agentes, LLMs, Python, n8n e APIs",
        resumo=[
            "Profissional de tecnologia com mais de 4 anos em desenvolvimento, integrações e automação, hoje construindo agentes de IA "
            "aplicados a processos reais no Parque Tecnológico de Santo André. Escrevo instruções de sistema, skills e prompts para "
            "agentes, conecto LLMs a dados e sistemas via APIs REST e webhooks e coloco as automações em rotina agendada.",
            "Trabalho com Python (automação de rotinas, leitura e conversão de arquivos, APIs com FastAPI), JavaScript/TypeScript e "
            "Node.js, SQL (PostgreSQL e MySQL), Docker, Linux, Git e n8n. Desenvolvi um projeto próprio com RAG para editais de fomento.",
        ],
        competencias=[
            "<b>Agentes e LLMs:</b> instruções de sistema, skills e prompts, saídas estruturadas (JSON, Zod), agentes agendados, RAG, "
            "cadeia de fallback entre provedores; Claude, OpenAI, Gemini, Groq, Cerebras; tokens, janela de contexto e function calling",
            "<b>Programação:</b> Python (automação de rotinas, scripts de leitura e conversão de arquivos, APIs com FastAPI), "
            "JavaScript (ES6+), TypeScript, Node.js, PHP",
            "<b>Automação e integrações:</b> n8n, webhooks, APIs REST, Zoho CRM (Deluge), Zoho Projects, Salesforce",
            "<b>Dados:</b> SQL em PostgreSQL (Supabase) e MySQL; Google Sheets",
            "<b>Infraestrutura e qualidade:</b> Docker, Linux, Git/GitHub, Vercel, Vitest",
            "<b>Documentação:</b> guias de uso, manuais e padronização de processos para outras equipes",
        ],
        exp=[(PARQUE, [P_TRIAGEM, P_SKILLS, P_FUNC, P_INTEG, P_MODELO, P_PAINEL]),
             (IDEAL, [I_N8N, I_SF, I_WEB, I_CWV]),
             (SIS, SIS_B)],
        projetos=[AGENTE_FOMENTO, PONTO, DASH],
    ),
    "B_Implementacao_CRM": dict(
        titulo="Analista de Implementação, Integrações e CRM · APIs REST, Zoho e Salesforce",
        resumo=[
            "Profissional de tecnologia com mais de 4 anos em integrações via API REST e implantação de sistemas. No Parque Tecnológico "
            "de Santo André, conduzi de ponta a ponta a implantação do Zoho CRM para as equipes internas: levantamento de requisitos, "
            "desenho dos fluxos, integrações, treinamento e transição para as áreas.",
            "Leio documentação técnica, transformo necessidades de negócio em requisitos e conduzo reuniões com a diretoria e com "
            "desenvolvedores. Escrevo manuais em linguagem didática e acompanho vários projetos ao mesmo tempo. Antes, como "
            "desenvolvedor, integrei o Salesforce a sistemas internos.",
        ],
        competencias=[
            "<b>Integrações:</b> APIs REST, JSON, webhooks, autenticação por tokens, leitura de documentação de APIs, fluxos entre "
            "plataformas (Zoho, Salesforce, Google Workspace, formulários web)",
            "<b>Implantação e projeto técnico:</b> levantamento de requisitos, diagnóstico técnico padronizado, cronograma e marcos, "
            "escopo e responsabilidades, treinamento e transição",
            "<b>CRM:</b> Zoho CRM (módulos, perfis, regras de fluxo, funções Deluge, relatórios), Zoho Projects, integração com Salesforce; "
            "modelagem de dados, deduplicação e qualidade de dados",
            "<b>Documentação:</b> manuais de uso, guias de configuração, padronização de vocabulário entre áreas",
            "<b>Base técnica:</b> JavaScript/TypeScript, Node.js, PHP, Python, SQL, Git, Docker, Linux; automação com n8n e IA",
            "<b>Comunicação:</b> reuniões com decisores e equipes técnicas, apresentações executivas, linguagem simples para públicos não técnicos",
        ],
        exp=[(PARQUE, [
            "Conduzi a implantação do Zoho CRM para as equipes internas, do levantamento de requisitos à transição: desenhei módulos e "
            "fluxos, configurei perfis e automações e treinei os usuários. A base reúne cerca de 1.000 pessoas, 450 empresas e 1.500 interações.",
            P_INTEG, P_FUNC,
            "Organizei o projeto de padronização do CRM em três fases (entrevista, diagnóstico e produção), com plano de trabalho aprovado "
            "pela gestão e lista de ações por responsável e prazo após cada reunião com as áreas.",
            "Fiz um diagnóstico técnico padronizado do CRM, classificando cada achado (confirmado, informado, inferência a validar ou "
            "recomendação), e transformei o resultado em plano de correção.",
            "Escrevi manuais de uso e de criação de módulos em linguagem simples para gestores não técnicos e apresentei a estrutura à "
            "diretoria, navegando ao vivo pela ferramenta; alinhei com o desenvolvedor os campos de uma nova tela de registro de atividades.",
            "Construí um fluxo de triagem com IA para o edital de incubação de 2026, com relatórios e planilha comparativa para o comitê de avaliação.",
        ]), (IDEAL, [I_SF, I_WEB, I_N8N, I_CWV]), (SIS, SIS_B)],
        projetos=[AGENTE_FOMENTO, PONTO],
    ),
    "C_Inovacao_Fomento": dict(
        titulo="Analista de Inovação e Fomento · Programas, Editais, Startups e IA Aplicada",
        resumo=[
            "Consultor de inovação na Incubadora Savoya, do Parque Tecnológico de Santo André, onde executo programas de inovação de ponta "
            "a ponta: edital de seleção, oficinas, onboarding, mentorias e acompanhamento de startups, com cronogramas, indicadores e "
            "relatórios usados na prestação de contas.",
            "Planejo e facilito oficinas com Design Thinking, Lean Startup e métodos ágeis e trabalho com gestão, TI, parcerias e diretoria. "
            "Tenho base técnica como desenvolvedor: criei um assistente de editais de fomento com IA que lê fontes oficiais (Finep, FAPESP, "
            "CNPq, BNDES). Concluí o curso de Indústria 5.0 da Escola Politécnica da USP.",
        ],
        competencias=[
            "<b>Programas de inovação:</b> editais e chamadas, programas para startups, trilhas formativas, mentorias, acompanhamento de participantes",
            "<b>Fomento:</b> leitura e análise de editais (elegibilidade, critérios, aderência), fontes oficiais (Finep, FAPESP, CNPq, BNDES)",
            "<b>Eventos:</b> planejamento e execução de oficinas, workshops e encontros presenciais, divulgação e segmentação de público",
            "<b>Métodos:</b> Design Thinking, Lean Startup, metodologias ágeis (Kanban), diagnóstico de maturidade (KTH IRL)",
            "<b>Indicadores:</b> réguas de maturidade, indicadores de impacto, relatórios para gestão e órgãos de controle",
            "<b>IA e ferramentas:</b> agentes e automações com IA (Claude, NotebookLM), n8n, Zoho CRM e Zoho Projects, Trello, Google Workspace",
        ],
        exp=[(PARQUE, [
            "Executo os programas da incubadora: estruturei o edital de incubação de 2026 (formulário, critérios e avaliação por um comitê "
            "de seis avaliadores) e organizei o onboarding presencial das startups selecionadas.",
            "Planejei e facilitei oficinas e programas de empreendedorismo (ex.: série de oficinas abertas ao ecossistema e Jovens "
            "Inovadores: Da Ideia ao Pitch), com dinâmicas de ideação e prototipação baseadas em Design Thinking e Lean Startup.",
            "Acompanho as startups incubadas com diagnóstico de maturidade 360° (KTH Innovation Readiness Level), mentorias, cronogramas "
            "e relatório para cada empresa; apoio parcerias com setor público, empresas e academia.",
            "Defini com a gestão a régua de maturidade e indicadores de impacto (ex.: empregos impactados nas empresas atendidas) e "
            "estruturei os relatórios de atendimento extraídos do CRM, usados na prestação de contas a órgãos de controle.",
            "Organizei o pipeline de startups e atendimentos no Zoho CRM e no Zoho Projects, com quadros Kanban, status e histórico; a "
            "base reúne cerca de 1.000 pessoas, 450 empresas e 1.500 interações.",
            "Estruturei no CRM a segmentação de público para a divulgação das oficinas, com regras para atingir apenas contatos elegíveis.",
            "Apliquei IA para automatizar processos da equipe: um agente faz a triagem das inscrições do edital e gera relatórios e "
            "planilha comparativa para o comitê.",
            "Apresentei à diretoria a estrutura do CRM e a passagem de módulos para a equipe de Parcerias.",
        ]), (IDEAL, [I_N8N, I_SF, I_WEB]), (SIS, SIS_B)],
        projetos=[AGENTE_FOMENTO],
    ),
    "D_Desenvolvimento": dict(
        titulo="Desenvolvedor Full-Stack · Node.js, TypeScript, React, Python e IA Generativa",
        resumo=[
            "Desenvolvedor com 3,5 anos em aplicações web (JavaScript, PHP e SQL) e, desde 2026, construindo integrações, automações e "
            "agentes de IA no Parque Tecnológico de Santo André.",
            "Trabalho com Node.js, TypeScript, React/Next.js, Python (automação, scripts de arquivos, APIs com FastAPI), APIs REST, SQL "
            "(PostgreSQL e MySQL), Git, Docker e Linux. Em projetos próprios, construí um assistente com RAG e um sistema de ponto com "
            "Supabase. Escrevo código e documentação pensando em quem vai manter depois.",
        ],
        competencias=[
            "<b>Back-end e integrações:</b> Node.js, Python (FastAPI), PHP, APIs REST, webhooks, JSON, Zod; Zoho CRM (Deluge), Salesforce",
            "<b>Front-end:</b> JavaScript (ES6+), TypeScript, React, Next.js, Vue.js, HTML5, CSS3, Tailwind",
            "<b>IA generativa:</b> agentes, prompts e skills, RAG, processamento de documentos (PDF/DOCX), saídas estruturadas, "
            "fallback entre provedores (Claude, OpenAI, Gemini, Groq, Cerebras)",
            "<b>Dados:</b> SQL em PostgreSQL (Supabase, Prisma) e MySQL; Google Sheets",
            "<b>Ferramentas:</b> Git, GitHub, Docker, Linux, Vercel, Vitest, n8n; metodologias ágeis",
        ],
        exp=[(PARQUE, [
            "Construí um agente de IA que processa as inscrições do edital de incubação de 2026: lê formulários, pitches e sites, avalia "
            "cada proposta pelo framework KTH Innovation Readiness Level e gera relatórios individuais e uma planilha comparativa para "
            "um comitê de seis avaliadores.",
            P_FUNC, P_INTEG, P_MODELO, P_PAINEL,
        ]), (IDEAL, [I_WEB, I_SF, I_N8N, I_CWV]), (SIS, SIS_B)],
        projetos=[AGENTE_FOMENTO, PONTO, DASH],
    ),
}

CSS = """
@page { size: A4; margin: 14mm 15mm; }
body { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 9.6pt; color: #1c1c1c; line-height: 1.38; }
h1 { font-size: 20pt; margin: 0; }
.tit { font-size: 11pt; color: #2b4c7e; margin: 2px 0 4px; font-weight: 600; }
.ct { font-size: 8.6pt; color: #444; margin-bottom: 8px; }
h2 { font-size: 10pt; letter-spacing: .06em; color: #2b4c7e; border-bottom: 1px solid #c9d3e3; padding-bottom: 2px; margin: 11px 0 5px; }
p { margin: 0 0 5px; }
ul { margin: 2px 0 6px 16px; padding: 0; }
li { margin-bottom: 2.5px; }
.job { display: flex; justify-content: space-between; font-weight: 600; margin-top: 6px; break-after: avoid; }
.job span { font-weight: 400; color: #555; font-size: 8.8pt; }
.org { font-style: italic; color: #333; margin-bottom: 1px; }
li, .job { break-inside: avoid; }
"""

def li(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

for key, cv in CVS.items():
    exp_html = ""
    for (cargo, org, quando), bullets in cv["exp"]:
        exp_html += f'<div class="job">{cargo}<span>{quando}</span></div><div class="org">{org}</div>{li(bullets)}'
    doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Guilherme Brandão — {html.escape(cv['titulo'])}</title>
<style>{CSS}</style></head><body>
<h1>Guilherme Brandão</h1><div class="tit">{cv['titulo']}</div><div class="ct">{CONTATO}</div>
<h2>RESUMO</h2>{''.join(f'<p>{p}</p>' for p in cv['resumo'])}
<h2>COMPETÊNCIAS</h2>{li(cv['competencias'])}
<h2>EXPERIÊNCIA PROFISSIONAL</h2>{exp_html}
<h2>PROJETOS</h2>{li(cv['projetos'])}
<h2>FORMAÇÃO</h2><p>{FORMACAO}</p>
<h2>CURSOS</h2><p>{CURSOS}</p>
<h2>IDIOMAS</h2><p>{IDIOMAS}</p>
</body></html>"""
    (OUT / f"Guilherme_Brandao_CV_{key}.html").write_text(doc, encoding="utf-8")
    print("ok", key)
