# Conteúdo da página da plataforma K&M Gestão (/plataforma/).
# Textos em HTML seguro (use &amp; para "&").

NAME = "K&amp;M Gestão"

TITLE = "K&amp;M Gestão: plataforma de gestão com IA para PMEs | Korberg &amp; Müller"
DESC = ("K&M Gestão é a plataforma de gestão empresarial com IA da Korberg & Müller: planejamento, CRM, tarefas, "
        "projetos, pessoas, processos e financeiro em um só lugar, para pequenas e médias empresas.")
H1 = "K&amp;M Gestão: a plataforma de gestão com IA para pequenas e médias empresas"
OFFER = "Estratégia, vendas, execução e pessoas em um só lugar."
LEDE = ("A mesma plataforma que usamos para gerir a Korberg &amp; Müller e os projetos dos nossos clientes, agora disponível "
        "para a sua empresa. Planejamento estratégico, CRM, tarefas, projetos, processos, pessoas e financeiro conectados, "
        "com especialistas de IA que conhecem o contexto do seu negócio.")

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
   "Para pequenas e médias empresas que querem organizar a gestão, ligar a estratégia à execução do dia a dia e parar de depender de planilhas e aplicativos soltos. Os módulos podem ser ativados aos poucos, conforme a maturidade da empresa."),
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

# Ilustração do painel (SVG próprio, sem captura de tela)
HERO_SVG = '''<svg viewBox="0 0 520 400" role="img" aria-label="Ilustração do painel da plataforma K&amp;M Gestão, com menu lateral, indicadores, gráfico e quadro de tarefas" style="width:100%;height:auto;display:block">
  <rect x="0" y="0" width="520" height="400" rx="6" fill="#0F2D54" stroke="rgba(255,255,255,.14)"/>
  <rect x="0" y="0" width="520" height="34" rx="6" fill="#0C2647"/>
  <circle cx="18" cy="17" r="4" fill="rgba(255,255,255,.25)"/><circle cx="32" cy="17" r="4" fill="rgba(255,255,255,.18)"/><circle cx="46" cy="17" r="4" fill="rgba(255,255,255,.12)"/>
  <rect x="150" y="10" width="220" height="14" rx="7" fill="rgba(255,255,255,.08)"/>
  <rect x="0" y="34" width="112" height="366" fill="#0A2342"/>
  <g fill="rgba(255,255,255,.22)">
    <rect x="16" y="54" width="70" height="8" rx="2" fill="#8DB3FF"/>
    <rect x="16" y="80" width="80" height="7" rx="2"/><rect x="16" y="102" width="62" height="7" rx="2"/>
    <rect x="16" y="124" width="74" height="7" rx="2"/><rect x="16" y="146" width="56" height="7" rx="2"/>
    <rect x="16" y="168" width="68" height="7" rx="2"/><rect x="16" y="190" width="60" height="7" rx="2"/>
    <rect x="16" y="212" width="78" height="7" rx="2"/>
  </g>
  <g>
    <rect x="128" y="50" width="118" height="62" rx="3" fill="rgba(255,255,255,.06)"/>
    <rect x="140" y="62" width="50" height="6" rx="2" fill="rgba(255,255,255,.35)"/>
    <text x="140" y="96" fill="#fff" font-family="Manrope,Arial,sans-serif" font-size="22" font-weight="600">87%</text>
    <rect x="258" y="50" width="118" height="62" rx="3" fill="rgba(255,255,255,.06)"/>
    <rect x="270" y="62" width="60" height="6" rx="2" fill="rgba(255,255,255,.35)"/>
    <text x="270" y="96" fill="#fff" font-family="Manrope,Arial,sans-serif" font-size="22" font-weight="600">42</text>
    <rect x="388" y="50" width="118" height="62" rx="3" fill="rgba(255,255,255,.06)"/>
    <rect x="400" y="62" width="44" height="6" rx="2" fill="rgba(255,255,255,.35)"/>
    <text x="400" y="96" fill="#8DB3FF" font-family="Manrope,Arial,sans-serif" font-size="22" font-weight="600">+18%</text>
  </g>
  <rect x="128" y="124" width="378" height="120" rx="3" fill="rgba(255,255,255,.04)"/>
  <g stroke="rgba(255,255,255,.08)"><line x1="140" y1="160" x2="494" y2="160"/><line x1="140" y1="192" x2="494" y2="192"/><line x1="140" y1="224" x2="494" y2="224"/></g>
  <path d="M140 222 L184 210 L228 214 L272 194 L316 188 L360 168 L404 162 L448 146 L494 136" fill="none" stroke="#8DB3FF" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="494" cy="136" r="4.5" fill="#fff"/>
  <g>
    <rect x="128" y="256" width="118" height="130" rx="3" fill="rgba(255,255,255,.04)"/>
    <rect x="258" y="256" width="118" height="130" rx="3" fill="rgba(255,255,255,.04)"/>
    <rect x="388" y="256" width="118" height="130" rx="3" fill="rgba(255,255,255,.04)"/>
    <rect x="138" y="266" width="46" height="6" rx="2" fill="rgba(255,255,255,.35)"/>
    <rect x="268" y="266" width="56" height="6" rx="2" fill="rgba(255,255,255,.35)"/>
    <rect x="398" y="266" width="40" height="6" rx="2" fill="rgba(255,255,255,.35)"/>
    <g fill="rgba(255,255,255,.1)">
      <rect x="136" y="282" width="102" height="30" rx="2"/><rect x="136" y="318" width="102" height="30" rx="2"/><rect x="136" y="354" width="102" height="24" rx="2"/>
      <rect x="266" y="282" width="102" height="30" rx="2"/><rect x="266" y="318" width="102" height="30" rx="2"/>
      <rect x="396" y="282" width="102" height="30" rx="2"/>
    </g>
    <rect x="136" y="282" width="3" height="30" fill="#8DB3FF"/><rect x="266" y="318" width="3" height="30" fill="#8DB3FF"/><rect x="396" y="282" width="3" height="30" fill="#8DB3FF"/>
  </g>
</svg>'''
