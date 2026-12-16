# Perfil profissional: Guilherme Brandão

> Diagnóstico concluído em 16/12/2026. Cada fato tem fonte. Nada aqui é inventado.
> Fontes: **CV** = os 5 currículos enviados em 16/12/2026 (Geral/Consultor, Inovação, Dev, IA, Implementação) · **GH** = README do GitHub · **PL** = planilha "Vagas abertas — Guilherme Brandão (dez 2026)" · **E** = entrevista.

## Contato (CV)
- São Paulo – SP · (11) 95404-1701 · guilhermehenrique0809@gmail.com
- linkedin.com/in/guilhermebrandao8 · github.com/gui-brandao (GH)

## Experiência (CV)
### Consultor de Inovação: Parque Tecnológico de Santo André, Incubadora Savoya (Santo André – SP · mar/2026 – atual)
- Modelo de dados operacional da incubadora no Zoho CRM, desenhado do zero: Pessoas, Empresas e Interações, alimentadas por mais de 15 módulos de entrada (site, Google Forms, agendamentos via API). Em ago/2026: cerca de 1.000 pessoas, 450 empresas e 1.500 interações.
- Função de integração reutilizável (Deluge + API REST): vincula os módulos de entrada às entidades centrais, com deduplicação por e-mail e CNPJ normalizados, status de processamento e campos de auditoria.
- Integrações via API: formulários do site, Google Forms, Zoho Bookings, e-mails do Gmail; Zoho CRM ↔ Zoho Projects (cria o projeto e devolve o link ao registro de origem).
- Agente de IA para a triagem do edital de incubação de 2026: lê diariamente as respostas do formulário, os pitches e os sites, avalia pelo KTH Innovation Readiness Level e gera relatórios individuais e uma planilha comparativa para um comitê de 6 avaliadores.
- Skills e prompts reutilizáveis para a equipe (diagnóstico de maturidade de startups, planejamento de projetos).
- Régua de maturidade e indicadores de impacto (ex.: empregos impactados) definidos com a gestão; relatórios de atendimento extraídos do CRM, usados na prestação de contas a órgãos de controle.
- Auditoria do CRM em modo somente leitura, com diagnóstico padronizado (confirmado / informado / inferência a validar / recomendação), plano de correção, manuais e apresentação à diretoria; passou a gestão de módulos para a equipe de Parcerias.
- Projeto de padronização do CRM em 3 fases (entrevista, diagnóstico, produção), com plano aprovado pela gestão.
- Implantação do Zoho CRM para as equipes internas: requisitos, módulos, fluxos, perfis, automações, treinamento e transição.
- Manuais em linguagem simples para gestores não técnicos; alinhou com o desenvolvedor os campos de uma nova tela de registro de atividades.
- Painel web da incubadora (Vercel, com Google Sheets como base), integrado ao quadro de tarefas.
- Programas: estruturou o edital de incubação de 2026 (formulário, critérios, comitê), organizou o onboarding presencial, planejou e facilitou oficinas (série aberta ao ecossistema; "Jovens Inovadores: Da Ideia ao Pitch") com Design Thinking e Lean Startup.
- Segmentação de público no CRM para a divulgação das oficinas.
- Acompanha startups incubadas: diagnóstico 360° (KTH IRL), mentorias, cronogramas, relatório por empresa; parcerias com setor público, empresas e academia.

### Desenvolvedor (Front-End / SEO Técnico): Grupo Ideal Trends (São Paulo – SP · out/2022 – mar/2026)
- Aplicações web em JavaScript (ES6+), PHP, jQuery e SQL; refatoração para desempenho e manutenção.
- Integração do Salesforce com aplicações internas via APIs REST.
- Workflows no n8n e automações com IA que eliminaram etapas manuais.
- Core Web Vitals, Google Analytics, Search Console; time ágil, Git.

### Assistente Administrativo (Aprendiz): Sociedade Instrução e Socorros (São Paulo – SP · mar/2021 – jun/2022)
- Digitalização de documentos, lançamentos contábeis em planilhas, apoio à prestação de contas à prefeitura.

## Projetos
- Sistema de ponto eletrônico: React/Vite, Tailwind, Supabase (PostgreSQL), funções RPC, banco de horas, aprovação pelo gestor, exportação CSV (CV, GH).
- Dashboard financeiro: HTML + Chart.js (CV).
- No GitHub (GH): Agente de Fomento, MoneyX (FINBOT), Ponto Digital Sync8 (Next.js + Prisma), Portal de Editais, Jornada de Incubação, Painel Consolidado de Indicadores. Em desenvolvimento: plataforma de leads B2B, API de dados do INPI.

## Agente de Fomento AI (verificado no código: repo gui-brandao/mentor-fomento-ai, último commit 30/10/2026; deploy na Vercel)
- **Stack:** Next.js 16 (App Router), React 19, TypeScript, Tailwind 4, Zod, unpdf (PDF), mammoth (DOCX), react-markdown, Vitest (testes unitários).
- **LLMs:** cadeia de fallback Gemini → Cerebras → Groq (API compatível com OpenAI) e modo determinístico sem IA.
- **Recuperação + geração (RAG sem banco vetorial):**
  - Coleta editais de fontes oficiais (Finep via API, FAPESP, CNPq, BNDES) para um cache local (26 editais no repositório).
  - Ranqueia por score ponderado (setor, estágio, tipo de recurso, faixa de valor, aderência estratégica).
  - Envia ao LLM só o contexto recuperado e exige citação literal do edital.
- **Documentos:** análise de aderência de 1 a 10 PDFs de edital contra o perfil ou documento do projeto (PDF/DOCX); corte por relevância de palavra-chave; pontuação de 0 a 100 e veredito.
- **Modo Proposta (9 tarefas):** a IA escreve blocos de cálculo e de campo, e um parser próprio (sem eval) faz as contas e a contagem de caracteres.
- **Perfil:** extração de 19 campos estruturados de texto livre ou documento, marcando contradições.
- **Segurança:** login com cookie HMAC, rate limit, endpoints administrativos com token.
- **NÃO encontrado no código (não citar sem confirmação):**
  - Embeddings ou banco vetorial.
  - Atualização automática agendada: o refresh é um endpoint administrativo chamado manualmente e não há cron no repositório.
  - Aprendizado com as conversas: o feedback vai para logs/webhook e os perfis ficam no localStorage.

## Competências declaradas (CV/GH)
- Linguagens: JavaScript (ES6+), TypeScript (GH), Node.js, PHP, Python (scripts, JSON, HTTP), SQL (PostgreSQL/Supabase, MySQL)
- Front: React, Next.js, Vue.js, HTML5, CSS3, Tailwind
- IA: agentes, instruções de sistema, prompts, skills, saídas estruturadas (JSON/Zod), agentes agendados, Claude, OpenAI, Gemini, NotebookLM; tokens, janela de contexto, function calling
- Automação/integração: n8n, webhooks, APIs REST, Zoho CRM (Deluge, regras de fluxo), Zoho Projects, Salesforce
- Infra: Docker, Linux, Git/GitHub, Vercel
- Métodos: Design Thinking, Lean Startup, ágil/Kanban, KTH IRL
- Ferramentas: Trello, Google Workspace, Google Analytics, Search Console

## Formação e cursos (CV)
- Tecnólogo em Análise e Desenvolvimento de Sistemas, Universidade Cruzeiro do Sul, 2024–2025
- Cursos: Indústria 5.0 (Poli-USP) · Python para Ciência de Dados (USP) · Python e Data Science (Udemy) · Bootcamp Santander Fullstack Developer (DIO) · JavaScript com Node.js (Udemy) · Computação em Nuvem (CIEE) · Perícia Forense Computacional (Cruzeiro do Sul)

## Idiomas (CV)
- Português nativo · Inglês intermediário

## Outros (E, 16/12/2026)
- CNH categoria B: confirmada.
- Viagens: aceita com gosto.

## Lacunas conhecidas (PL, pelas vagas já analisadas)
- Python de produção (FastAPI/Django), RAG/bancos vetoriais, LangChain, nuvem (AWS/Azure/GCP), CI/CD
- Power BI/Looker, Excel avançado, stack Microsoft (Power Automate, Copilot Studio)
- Machine learning (TensorFlow/PyTorch)
- Lei do Bem / Finep / submissão de propostas a agências de fomento
- Onboarding técnico de SaaS com clientes externos

## Versões de currículo existentes (CV)
1. Consultor de Inovação · Automação, Dados e IA Aplicada (geral)
2. Analista de Inovação · Programas, Eventos e IA Aplicada a Processos
3. Desenvolvedor · Node.js, Python, APIs REST e IA Generativa
4. Analista de IA · Agentes, LLMs, Python, SQL e Automação
5. Analista de Implementação e Integrações · APIs REST, CRM e Projetos Técnicos

## Localização e modelo (E, 16/12/2026)
- Mora em São Paulo – SP. Quer migrar para o Paraná ou Santa Catarina e está disposto a se mudar.
- PR/SC: aceita (modelo a detalhar, ver pendências).
- Grande ABC (São Caetano do Sul, Santo André e região): muito interesse.
- SP capital: prefere remoto ou híbrido com poucos dias presenciais por semana.
- Remoto (qualquer lugar): aceito.

## Remuneração (E, 16/12/2026)
- Hoje: R$ 4.500/mês (mora com a mãe).
- **CLT:** mínimo de R$ 6.000 brutos/mês, ou mais conforme o mercado para a experiência dele.
- **Mudança de cidade:** o salário precisa cobrir o custo de vida do novo lugar morando sozinho. Avaliar vaga por vaga (custo de vida da cidade e benefícios).
- **PJ:** aceita, desde que compense a falta de férias, 13º, FGTS e benefícios. Cálculo de equivalência (estimativa, premissas abaixo):
  - CLT R$ 6.000/mês por ano = 13 salários (78.000) + 1/3 de férias (2.000) + FGTS 8% (6.400) = **R$ 86.400/ano**.
  - PJ trabalhando 11 meses (1 mês de folga sem receber), com ~6% de imposto (Simples Nacional, Anexo III com fator R) e ~R$ 3.000/ano de contador.
  - **Sem repor benefícios:** PJ ≥ **R$ 8.000/mês**.
  - **Repondo ~R$ 1.000/mês de benefícios** (VR/VA, plano de saúde; valor estimado, depende da vaga): PJ ≥ **R$ 9.000/mês**.
  - Regra prática: PJ ≈ 1,35 a 1,5 × o salário CLT equivalente.
- **Pretensão confirmada pelo Guilherme (16/12/2026):** CLT **R$ 6.500 a R$ 8.000**; PJ **R$ 7.000 a R$ 9.000**. Em formulário com campo único: CLT R$ 7.000 e PJ R$ 8.500 (meio da faixa); se a faixa da vaga for maior, usar a da vaga.

## Filtros: aceita / não aceita (E, 16/12/2026)
- ❌ Presencial 5x/semana em SP capital, **exceto** com salário ≥ R$ 8.000/mês.
- ❌ Vendas / meta comercial: não tem experiência nem interesse.
- ❌ Trabalho aos fins de semana.
- ✅ Viagens: aceita com gosto.
- ✅ Trainee: aceita.
- ⭐ Setor de maior interesse: tecnologia.

## Python (E, 16/12/2026)
- Automação de rotinas; scripts que leem arquivos e fazem conversões; APIs conectadas com FastAPI.
- Nas palavras dele: "tenho exp com python em automacoes de rotinas, scripts q leem arquivos, que fazem conversoes, apis conectadas com fast api".
- RAG: declarou o projeto Agente de Fomento AI como RAG (E). Verificado no código (repo gui-brandao/mentor-fomento-ai, ver seção Agente de Fomento).
- Não declarou: Django, LangChain, testes automatizados em Python. Não citar.

## Inglês (E, 16/12/2026)
- Intermediário: lê documentação técnica sem tradutor e escreve e-mails e mensagens.
- Faz reunião ou entrevista em inglês; ainda tem alguma dificuldade na entrevista, mas topa fazer.
- Vagas com "inglês intermediário" ou "avançado desejável": ok. Com "inglês fluente/avançado obrigatório" para conversação diária: risco; marcar e perguntar.

## Cargos aprovados (E, 16/12/2026)
- A. Automação e IA: (1) Analista de Automação / Automação com IA · Automation Analyst / AI Automation Analyst; (2) Analista de IA Jr / Engenheiro(a) de IA Jr (Agentes) · AI Analyst / Junior AI Engineer
- B. Implementação e CRM: (3) Analista de Implementação / Integrações · Implementation / Integration Analyst / Onboarding Specialist; (4) Analista / Consultor(a) de CRM operacional · CRM Analyst / CRM Consultant / Zoho-Salesforce Administrator
- C. Inovação e Fomento: (5) Analista de Inovação · Innovation (Program) Analyst; (6) Consultor(a) Jr de Fomento / Incentivos · Junior Grants / R&D Incentives Consultant
- D. Desenvolvimento: (7) Dev Full-Stack / Back-end Jr-Pleno (JS/Node, React) · Junior/Mid Full-Stack / Node.js Developer
- Nível: júnior a pleno; trainee aceito.

## Status
- Diagnóstico concluído em 16/12/2026.

- **Disponibilidade para início (E, 16/12/2026):** 30 dias.
