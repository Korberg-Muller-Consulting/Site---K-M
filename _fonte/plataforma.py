# Conteúdo da página da plataforma K&M Gestão (/plataforma/).
# Textos em HTML seguro (use &amp; para "&").

NAME = "K&amp;M Gestão"

TITLE = "K&amp;M Gestão: plataforma com IA para PMEs | Korberg &amp; Müller"
DESC = ("Plataforma de gestão com IA da Korberg & Müller para PMEs: planejamento, CRM, tarefas, projetos, "
        "pessoas, processos e financeiro em um só lugar.")
H1 = "K&amp;M Gestão: plataforma de gestão com IA para PMEs"
OFFER = "Estratégia, vendas, execução e pessoas em um só lugar."
LEDE = ("A plataforma que usamos na Korberg &amp; Müller e nos projetos com clientes, agora disponível para empresas de todo o Brasil: "
        "planejamento, CRM, tarefas, processos, pessoas, financeiro e especialistas de IA conectados ao contexto do seu negócio.")

INTRO_H = "Por que uma plataforma única"
INTRO = [
  "Em muitas pequenas e médias empresas, o planejamento fica numa apresentação, as vendas numa planilha, as tarefas num aplicativo e os processos na cabeça de quem os executa. A liderança passa a semana juntando informação em vez de decidir.",
  "A K&amp;M Gestão reúne tudo isso em um só ambiente, organizado do jeito que as grandes consultorias estruturam a gestão: da estratégia aos indicadores, das oportunidades de venda às tarefas do dia, das pessoas aos processos. Cada área enxerga o que precisa, e a diretoria enxerga o todo.",
]

# (título, texto) — módulos realmente disponíveis na plataforma
MODULES = [
  ("Estratégia e indicadores", "Missão, visão e valores, análise SWOT, objetivos nas quatro perspectivas do Balanced Scorecard e indicadores com metas, lançamentos e alertas."),
  ("Vendas e CRM", "Vários funis com etapas editáveis, visão em quadro, lista e calendário, atividades, catálogo de produtos e serviços, propostas, contratos e relatórios de vendas."),
  ("Execução", "Tarefas com recorrência, checklist, comentários e histórico, projetos com fases e Gantt, reuniões com pauta e ata, e um espaço pessoal para cada colaborador."),
  ("Pessoas", "Colaboradores, departamentos, cargos e organograma, avaliação de desempenho, treinamentos e recrutamento."),
  ("Processos e qualidade", "Processos, instruções de trabalho e documentos controlados, riscos em matriz, análise de problemas pelos 5 porquês e oportunidades de melhoria."),
  ("Financeiro", "Contas a pagar e a receber, fluxo de caixa, DRE, pedidos de compra, fornecedores, controle de horas e cobrança integrada ao Asaas."),
  ("Marketing", "Marca, conteúdo, landing pages e formulários para o site, pesquisas com clientes e inteligência de mercado."),
  ("Especialistas de IA", "Assistentes de IA que usam o contexto da sua empresa (planejamento, clientes, processos) para apoiar análises e decisões. Funcionam com Claude, ChatGPT ou Gemini."),
]

INTEGRATIONS = ["Google Analytics 4", "Google Ads", "Google Drive e Planilhas", "Meta Ads", "LinkedIn Ads", "Asaas", "Claude (conector MCP)", "ChatGPT e Gemini"]

FIT = [
  "A empresa cresceu e as planilhas já não dão conta do controle.",
  "O planejamento estratégico existe, mas não chega às tarefas da equipe.",
  "As vendas dependem da memória de cada vendedor, sem funil nem histórico.",
  "A liderança gasta horas montando relatórios em vez de decidir.",
  "Processos e instruções de trabalho não estão documentados.",
  "A empresa usa vários aplicativos que não conversam entre si.",
]

STEPS = [
  ("Demonstração", "Uma conversa de 30 minutos para mostrar a plataforma com exemplos do seu setor e entender o que a empresa precisa."),
  ("Configuração", "Criamos o ambiente da empresa, ativamos os módulos escolhidos e importamos os dados que já existem."),
  ("Treinamento", "Capacitação da liderança e da equipe para usar a plataforma na rotina, com acesso individual para cada pessoa."),
  ("Acompanhamento", "Revisões periódicas de uso e de resultado, com ajustes conforme a empresa evolui."),
]

SECURITY = [
  ("Dados separados por empresa", "Cada empresa só enxerga os próprios dados. A separação é garantida por regras no próprio banco de dados, não apenas nas telas."),
  ("Acesso por convite e por papel", "Ninguém cria conta sozinho: o administrador convida cada pessoa e define o papel (administrador, gestor, colaborador ou convidado com acesso só de leitura)."),
  ("Registro de atividades", "Criações, alterações e exclusões ficam registradas, para saber quem fez o quê e quando."),
  ("Chaves protegidas", "As credenciais das integrações ficam guardadas de forma criptografada no servidor e nunca aparecem no navegador."),
]

FAQ = [
  ("O que é a K&amp;M Gestão?",
   "É uma plataforma de gestão empresarial na nuvem, criada pela Korberg &amp; Müller Consulting, que reúne planejamento estratégico, indicadores, CRM, tarefas, projetos, processos, pessoas, financeiro e especialistas de IA em um só lugar. Funciona no navegador, sem instalação."),
  ("Para que tipo de empresa ela é indicada?",
   "Para pequenas e médias empresas de todo o Brasil que querem organizar a gestão, ligar a estratégia à execução do dia a dia e parar de depender de planilhas e aplicativos soltos. Os módulos podem ser ativados aos poucos, conforme a maturidade da empresa."),
  ("Como faço para acessar?",
   "Pelo botão Entrar, no canto superior direito do site da Korberg &amp; Müller. O acesso é individual, com e-mail e senha, e cada pessoa é convidada pelo administrador da empresa."),
  ("Preciso contratar a consultoria para usar a plataforma?",
   "Não. A plataforma pode ser contratada sozinha. Quem quiser apoio para estruturar o planejamento, os processos ou a área de pessoas pode combiná-la com os serviços de consultoria da Korberg &amp; Müller."),
  ("A plataforma tem inteligência artificial?",
   "Sim. Os especialistas de IA usam o contexto da sua empresa para apoiar análises, e funcionam com Claude, ChatGPT ou Gemini, inclusive com a chave da própria empresa. A plataforma também pode ser conectada ao Claude como conector (MCP), respeitando as permissões de cada usuário."),
  ("Com quais ferramentas ela se integra?",
   "Google Analytics 4, Google Ads, Google Drive e Planilhas, Meta Ads, LinkedIn Ads e Asaas para cobranças, além de Claude, ChatGPT e Gemini."),
  ("Os dados da minha empresa ficam seguros?",
   "Sim. Os dados de cada empresa ficam separados por regras no próprio banco de dados, o acesso é feito por convite e por papel, as atividades ficam registradas e as credenciais das integrações são guardadas de forma criptografada. A plataforma foi construída seguindo os princípios da LGPD."),
  ("Quanto custa?",
   "O valor depende do número de usuários e dos módulos ativados. Depois da demonstração, enviamos uma proposta com o plano adequado ao porte da sua empresa."),
]

RELATED_SERVICES = ["estrategia-de-ia", "consultoria-de-rh", "integracoes", "governanca-de-ia"]

# Diagrama editorial da arquitetura da plataforma (sem números fictícios)
HERO_SVG = '''<svg viewBox="0 0 520 380" role="img" aria-label="Diagrama do ambiente da plataforma K&amp;M Gestão, reunindo Estratégia, CRM, Execução, Pessoas, Processos, Financeiro e Especialistas de IA" style="width:100%;height:auto;display:block">
  <rect x="0" y="0" width="520" height="380" rx="6" fill="#0F2D54" stroke="rgba(255,255,255,.16)"/>
  <rect x="0" y="0" width="520" height="34" rx="6" fill="#0C2647"/>
  <circle cx="18" cy="17" r="4" fill="rgba(255,255,255,.28)"/><circle cx="32" cy="17" r="4" fill="rgba(255,255,255,.18)"/><circle cx="46" cy="17" r="4" fill="rgba(255,255,255,.12)"/>
  <text x="260" y="21" text-anchor="middle" fill="#B8C6DA" font-family="Manrope,Arial,sans-serif" font-size="11" font-weight="600">app.korbergmuller.com.br</text>
  <rect x="0" y="34" width="136" height="346" fill="#0A2342"/>
  <g font-family="Manrope,Arial,sans-serif" font-size="10.5" font-weight="500" fill="#B8C6DA">
    <rect x="10" y="48" width="116" height="24" rx="3" fill="rgba(141,179,255,.16)"/>
    <text x="18" y="64" fill="#FFFFFF" font-weight="600">Estratégia &amp; BSC</text>
    <text x="18" y="92">Vendas &amp; CRM</text>
    <text x="18" y="118">Execução &amp; Gantt</text>
    <text x="18" y="144">Pessoas &amp; RH</text>
    <text x="18" y="170">Processos</text>
    <text x="18" y="196">Financeiro &amp; DRE</text>
    <text x="18" y="222">Marketing</text>
    <rect x="10" y="242" width="116" height="26" rx="3" fill="rgba(36,87,214,.35)" stroke="rgba(141,179,255,.45)"/>
    <text x="18" y="259" fill="#8DB3FF" font-weight="600">Especialistas IA</text>
  </g>
  <g font-family="Manrope,Arial,sans-serif">
    <rect x="148" y="48" width="112" height="58" rx="3" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.08)"/>
    <text x="159" y="68" fill="#8DB3FF" font-size="10" font-weight="700">ESTRATÉGIA</text>
    <text x="159" y="88" fill="#FFFFFF" font-size="12.5" font-weight="600">BSC &amp; Metas</text>
    <rect x="272" y="48" width="112" height="58" rx="3" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.08)"/>
    <text x="283" y="68" fill="#8DB3FF" font-size="10" font-weight="700">COMERCIAL</text>
    <text x="283" y="88" fill="#FFFFFF" font-size="12.5" font-weight="600">Funis &amp; CRM</text>
    <rect x="396" y="48" width="112" height="58" rx="3" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.08)"/>
    <text x="407" y="68" fill="#8DB3FF" font-size="10" font-weight="700">OPERAÇÃO</text>
    <text x="407" y="88" fill="#FFFFFF" font-size="12.5" font-weight="600">Projetos &amp; Atas</text>
  </g>
  <rect x="148" y="120" width="360" height="114" rx="3" fill="rgba(255,255,255,.04)" stroke="rgba(255,255,255,.08)"/>
  <text x="162" y="140" fill="#B8C6DA" font-family="Manrope,Arial,sans-serif" font-size="11" font-weight="600">Indicadores conectados à execução</text>
  <g stroke="rgba(255,255,255,.08)"><line x1="162" y1="164" x2="494" y2="164"/><line x1="162" y1="190" x2="494" y2="190"/><line x1="162" y1="216" x2="494" y2="216"/></g>
  <path d="M162 212 L204 202 L248 206 L290 188 L334 182 L378 166 L422 160 L464 146 L494 138" fill="none" stroke="#8DB3FF" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="494" cy="138" r="4.5" fill="#fff"/>
  <g font-family="Manrope,Arial,sans-serif">
    <rect x="148" y="248" width="174" height="116" rx="3" fill="rgba(255,255,255,.04)" stroke="rgba(255,255,255,.08)"/>
    <text x="160" y="268" fill="#B8C6DA" font-size="11" font-weight="600">Quadro da equipe</text>
    <rect x="160" y="280" width="150" height="22" rx="2" fill="rgba(255,255,255,.09)"/>
    <rect x="160" y="280" width="3" height="22" fill="#8DB3FF"/>
    <text x="170" y="295" fill="#DCE5F1" font-size="10.5">Revisar metas do trimestre</text>
    <rect x="160" y="308" width="150" height="22" rx="2" fill="rgba(255,255,255,.09)"/>
    <rect x="160" y="308" width="3" height="22" fill="#8DB3FF"/>
    <text x="170" y="323" fill="#DCE5F1" font-size="10.5">Propostas em negociação</text>
    <rect x="160" y="336" width="150" height="18" rx="2" fill="rgba(255,255,255,.06)"/>
    <text x="170" y="349" fill="#9FB2CC" font-size="10">Instruções &amp; fluxos</text>
    <rect x="334" y="248" width="174" height="116" rx="3" fill="rgba(36,87,214,.18)" stroke="rgba(141,179,255,.35)"/>
    <text x="346" y="268" fill="#8DB3FF" font-size="11" font-weight="700">Especialista de IA</text>
    <text x="346" y="289" fill="#DCE5F1" font-size="10.5">Contexto da sua empresa:</text>
    <text x="346" y="308" fill="#B8C6DA" font-size="10">• BSC, processos e clientes</text>
    <text x="346" y="325" fill="#B8C6DA" font-size="10">• Claude (MCP), GPT, Gemini</text>
    <text x="346" y="342" fill="#B8C6DA" font-size="10">• Permissões por papel</text>
  </g>
</svg>'''
