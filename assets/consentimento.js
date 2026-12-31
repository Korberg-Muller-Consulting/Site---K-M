// Consentimento de cookies (LGPD). O Google Tag Manager (Analytics e Ads) só carrega depois do aceite.
// Sem aceite: nenhum script do Google Tag Manager, nenhum cookie de medição, nenhum evento enviado.
// A escolha fica no navegador da pessoa por 180 dias e pode ser mudada em "Preferências de cookies", no rodapé.
(function(){
  "use strict";
  var GTM = "GTM-KZSZC76Z", CHAVE = "km_cookies", VALIDADE = 180 * 24 * 60 * 60 * 1000;
  var carregado = false, escolhaDaVisita = null, aviso = null, origem = null, observador = null;
  var politica = (document.currentScript && document.currentScript.getAttribute("data-politica")) || "/privacidade/#cookies";

  function lerEscolha(){
    try {
      var v = JSON.parse(localStorage.getItem(CHAVE) || "null");
      if (v && (v.escolha === "aceito" || v.escolha === "recusado") && Date.now() - Date.parse(v.em) < VALIDADE) return v.escolha;
    } catch(e){}
    return escolhaDaVisita;
  }
  function gravarEscolha(escolha){
    escolhaDaVisita = escolha;
    try { localStorage.setItem(CHAVE, JSON.stringify({ v: 1, escolha: escolha, em: new Date().toISOString() })); } catch(e){}
  }

  function carregarMedicao(){
    if (carregado) return;
    carregado = true;
    // Começa do zero: o que aconteceu na página antes do aceite não é enviado.
    window.dataLayer = [{ "gtm.start": new Date().getTime(), event: "gtm.js" }];
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtm.js?id=" + GTM;
    document.head.appendChild(s);
  }
  function apagarMedicao(){
    var partes = location.hostname.split("."), dominios = [""], doGoogle = /^(_ga|_gid|_gat|_gcl)/;
    for (var i = 0; i < partes.length - 1; i++) dominios.push(partes.slice(i).join("."));
    document.cookie.split(";").forEach(function(c){
      var nome = c.split("=")[0].trim();
      if (!doGoogle.test(nome)) return;
      // Desliga o Analytics nesta página: sem isto, ele envia um último evento e regrava o cookie ao sair.
      if (nome.indexOf("_ga_") === 0) window["ga-disable-G-" + nome.slice(4)] = true;
      dominios.forEach(function(d){ document.cookie = nome + "=; Max-Age=0; path=/" + (d ? "; domain=" + d : ""); });
    });
    try { Object.keys(localStorage).forEach(function(k){ if (doGoogle.test(k)) localStorage.removeItem(k); }); } catch(e){}
  }

  function medirAltura(){
    if (aviso) document.documentElement.style.setProperty("--aviso-altura", aviso.offsetHeight + "px");
  }
  function fechar(){
    if (!aviso) return;
    if (observador) { observador.disconnect(); observador = null; }
    aviso.remove(); aviso = null;
    document.documentElement.classList.remove("com-aviso-cookies");
    if (origem) { origem.focus(); origem = null; }
  }
  function decidir(escolha){
    gravarEscolha(escolha);
    fechar();
    if (escolha === "aceito") carregarMedicao();
    else { apagarMedicao(); if (carregado) location.reload(); }
  }
  function botao(texto, escolha){
    var b = document.createElement("button");
    b.type = "button"; b.textContent = texto;
    b.addEventListener("click", function(){ decidir(escolha); });
    return b;
  }
  function mostrar(){
    if (aviso) return;
    aviso = document.createElement("section");
    aviso.className = "aviso-cookies";
    aviso.setAttribute("aria-label", "Aviso de cookies");
    aviso.tabIndex = -1;
    var p = document.createElement("p"), a = document.createElement("a"), acoes = document.createElement("div");
    p.textContent = "Usamos cookies do Google para medir as visitas ao site e o resultado dos nossos anúncios. Eles só são ativados se você aceitar. ";
    a.href = politica; a.textContent = "Saiba mais";
    p.appendChild(a);
    acoes.className = "aviso-cookies-acoes";
    acoes.appendChild(botao("Recusar", "recusado"));
    acoes.appendChild(botao("Aceitar", "aceito"));
    aviso.appendChild(p); aviso.appendChild(acoes);
    document.body.appendChild(aviso);
    document.documentElement.classList.add("com-aviso-cookies");
    medirAltura();
    if ("ResizeObserver" in window) { observador = new ResizeObserver(medirAltura); observador.observe(aviso); }
  }

  [].forEach.call(document.querySelectorAll("[data-cookies]"), function(b){
    b.addEventListener("click", function(){ mostrar(); origem = b; aviso.focus(); });
  });
  var escolha = lerEscolha();
  if (escolha === "aceito") carregarMedicao();
  else {
    apagarMedicao(); // limpa o que o Google tenha regravado ao sair da página anterior
    if (escolha === null) mostrar();
  }
})();
