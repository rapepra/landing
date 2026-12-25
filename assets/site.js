/* Presupuesta · web pública. Sin dependencias. */
(function () {
  "use strict";
  var reducido = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Cookies: Microsoft Clarity solo con permiso ---------- */
  var CLARITY_ID = "znuz9jrsuk";
  var CLAVE = "presupuesta-cookies";
  function leer() { try { return localStorage.getItem(CLAVE); } catch (e) { return null; } }
  function guardar(v) { try { localStorage.setItem(CLAVE, v); } catch (e) { /* modo privado */ } }
  function cargarClarity() {
    (function (c, l, a, r, i, t, y) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i;
      y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, "clarity", "script", CLARITY_ID);
  }

  /* ---------- Google (Analytics / Ads): solo si hay ID configurado y el visitante acepta ----------
     El ID y las etiquetas de conversión se ponen en _fuente/textos.py (MEDICION) y llegan como data-* en <body>. */
  var GTAG = (document.body.getAttribute("data-gtag") || "").split(/\s+/).filter(Boolean);
  var googleCargado = false;
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  if (GTAG.length) {
    gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "denied" });
  }
  function cargarGoogle() {
    if (!GTAG.length || googleCargado) return;
    googleCargado = true;
    gtag("consent", "update", { ad_storage: "granted", ad_user_data: "granted", ad_personalization: "granted", analytics_storage: "granted" });
    var t = document.createElement("script");
    t.async = true; t.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(GTAG[0]);
    document.head.appendChild(t);
    gtag("js", new Date());
    GTAG.forEach(function (id) { gtag("config", id); });
  }
  function cargarMedicion() { cargarClarity(); cargarGoogle(); }

  /* Clics que importan: registro (Probar gratis) y WhatsApp. Se envían a Clarity y a Google si están cargados. */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a) return;
    var tipo = a.getAttribute("data-evento") === "whatsapp" || a.href.indexOf("wa.me/") > -1 ? "whatsapp"
      : a.href.indexOf("panel.presupuesta.net/registro") > -1 ? "registro" : "";
    if (!tipo) return;
    if (typeof window.clarity === "function") window.clarity("event", "clic_" + tipo);
    if (googleCargado) {
      gtag("event", "clic_" + tipo, { link_url: a.href });
      var conv = document.body.getAttribute("data-conv-" + tipo);
      if (conv) gtag("event", "conversion", { send_to: conv });
    }
  });

  var aviso = document.getElementById("aviso-cookies");
  var decision = leer();
  if (decision === "si") cargarMedicion();
  else if (decision !== "no" && aviso) aviso.hidden = false;
  if (aviso) {
    aviso.addEventListener("click", function (e) {
      var b = e.target.closest("[data-cookies]");
      if (!b) return;
      var v = b.getAttribute("data-cookies");
      guardar(v);
      aviso.hidden = true;
      if (v === "si") cargarMedicion();
    });
  }
  document.querySelectorAll("[data-abrir-cookies]").forEach(function (a) {
    a.addEventListener("click", function (e) { e.preventDefault(); if (aviso) aviso.hidden = false; });
  });

  /* ---------- Campañas: pasa utm_*, gclid y fbclid a los enlaces de la app ---------- */
  try {
    var params = new URLSearchParams(window.location.search);
    var CLAVES = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "gbraid", "wbraid", "fbclid"];
    var campania = {};
    CLAVES.forEach(function (k) { if (params.get(k)) campania[k] = params.get(k); });
    if (Object.keys(campania).length) { try { sessionStorage.setItem("presupuesta-campania", JSON.stringify(campania)); } catch (e) { /* modo privado */ } }
    else { try { campania = JSON.parse(sessionStorage.getItem("presupuesta-campania") || "{}"); } catch (e) { campania = {}; } }
    if (Object.keys(campania).length) {
      document.querySelectorAll('a[href^="https://panel.presupuesta.net"]').forEach(function (a) {
        var u = new URL(a.href);
        Object.keys(campania).forEach(function (k) { if (!u.searchParams.has(k)) u.searchParams.set(k, campania[k]); });
        a.href = u.toString();
      });
    }
  } catch (e) { /* navegador antiguo: los enlaces quedan como están */ }

  /* ---------- Menú móvil ---------- */
  var botonMenu = document.querySelector(".boton-menu");
  var menu = document.getElementById("menu");
  if (botonMenu && menu) {
    botonMenu.addEventListener("click", function () {
      var abierto = menu.classList.toggle("abierto");
      botonMenu.setAttribute("aria-expanded", String(abierto));
    });
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) { menu.classList.remove("abierto"); botonMenu.setAttribute("aria-expanded", "false"); }
    });
  }

  /* ---------- Cabecera con borde y barra fija móvil al bajar ---------- */
  var cabecera = document.querySelector(".cabecera");
  var barra = document.querySelector(".barra-movil");
  function alDesplazar() {
    var y = window.scrollY;
    if (cabecera) cabecera.classList.toggle("con-borde", y > 8);
    if (barra) barra.classList.toggle("visible", y > 520);
  }
  window.addEventListener("scroll", alDesplazar, { passive: true });
  requestAnimationFrame(alDesplazar);

  /* ---------- Aparición suave de secciones ---------- */
  var revelar = document.querySelectorAll(".revelar");
  if ("IntersectionObserver" in window && !reducido) {
    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("visto"); obs.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    revelar.forEach(function (el) { obs.observe(el); });
  } else {
    revelar.forEach(function (el) { el.classList.add("visto"); });
  }

  /* ---------- Precios: mensual / anual ---------- */
  var botonesPlan = document.querySelectorAll("[data-plan]");
  botonesPlan.forEach(function (b) {
    b.addEventListener("click", function () {
      var plan = b.getAttribute("data-plan");
      botonesPlan.forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      document.querySelectorAll("[data-precio-" + plan + "]").forEach(function (el) {
        el.textContent = el.getAttribute("data-precio-" + plan);
      });
    });
  });

  /* ---------- Demo del móvil: dictar → IA → partidas → PDF ---------- */
  var demo = document.getElementById("demo");
  if (!demo) return;
  var pasos = demo.querySelectorAll(".demo-paso");
  var puntos = document.querySelectorAll(".demo-puntos button");
  var leyenda = document.getElementById("demo-leyenda");
  var textoDictado = document.getElementById("demo-texto");
  var frase = textoDictado.getAttribute("data-frase");
  var filasIA = demo.querySelectorAll(".pensando-fila");
  var progreso = demo.querySelector(".barra-progreso i");
  var partidas = demo.querySelectorAll("[data-partida]");
  var total = document.getElementById("demo-total");
  var leyendas = [
    "1. Dictas el trabajo desde la obra",
    "2. La IA lo desglosa y pone precios de tu zona",
    "3. Repasas las partidas y el total",
    "4. Descargas el PDF y se lo mandas por WhatsApp"
  ];
  var DURACION = [6200, 3400, 5200, 5600];
  var actual = -1, temporizadores = [];

  function limpiar() { temporizadores.forEach(clearTimeout); temporizadores = []; }
  function luego(fn, ms) { temporizadores.push(setTimeout(fn, ms)); }
  function euros(n) {
    // Siempre con punto de miles (Intl en español no lo pone en números de 4 cifras)
    var partes = n.toFixed(2).split(".");
    return partes[0].replace(/\B(?=(\d{3})+(?!\d))/g, ".") + "," + partes[1] + " €";
  }

  function mostrar(i, auto) {
    limpiar();
    actual = i;
    pasos.forEach(function (p, j) { p.classList.toggle("activo", j === i); });
    puntos.forEach(function (p, j) { p.classList.toggle("activo", j === i); p.setAttribute("aria-current", j === i ? "step" : "false"); });
    leyenda.textContent = leyendas[i];

    if (i === 0) {
      if (reducido) { textoDictado.textContent = frase; }
      else {
        textoDictado.textContent = "";
        var k = 0;
        (function escribir() {
          if (k > frase.length) return;
          textoDictado.textContent = frase.slice(0, k);
          k += 2;
          luego(escribir, 55);
        })();
      }
    }
    if (i === 1) {
      filasIA.forEach(function (f) { f.classList.remove("hecho"); });
      progreso.style.width = "0";
      filasIA.forEach(function (f, j) {
        luego(function () { f.classList.add("hecho"); progreso.style.width = ((j + 1) / filasIA.length * 100) + "%"; }, reducido ? 0 : 450 + j * 700);
      });
    }
    if (i === 2) {
      var suma = 0, objetivo = Number(total.getAttribute("data-total"));
      partidas.forEach(function (p) { p.style.display = "none"; });
      total.textContent = euros(0);
      partidas.forEach(function (p, j) {
        luego(function () {
          p.style.display = "";
          suma += Number(p.getAttribute("data-partida"));
          total.textContent = euros(j === partidas.length - 1 ? objetivo : suma);
        }, reducido ? 0 : 300 + j * 650);
      });
    }
    // Último paso: «Enviado» al poco de mostrar el PDF
    var estado = document.getElementById("demo-estado");
    var enviado = demo.querySelector(".pdf-enviado");
    if (estado) { estado.textContent = "Borrador"; estado.className = "chip chip-pend"; }
    if (enviado) enviado.classList.remove("visto");
    if (i === 3) {
      luego(function () {
        if (estado) { estado.textContent = "Enviado"; estado.className = "chip chip-ok"; }
        if (enviado) enviado.classList.add("visto");
      }, reducido ? 0 : 1400);
    }
    if (auto && !reducido) luego(function () { mostrar((i + 1) % pasos.length, true); }, DURACION[i]);
  }

  puntos.forEach(function (p, j) { p.addEventListener("click", function () { mostrar(j, false); }); });

  // Solo se anima cuando el móvil está a la vista (ahorra batería y CPU)
  if ("IntersectionObserver" in window && !reducido) {
    var enMarcha = false;
    new IntersectionObserver(function (entradas) {
      var visible = entradas[0].isIntersecting;
      if (visible && !enMarcha) { enMarcha = true; mostrar(actual < 0 ? 0 : actual, true); }
      if (!visible && enMarcha) { enMarcha = false; limpiar(); }
    }, { threshold: 0.25 }).observe(demo);
  } else {
    mostrar(2, false);
  }
})();

// WebMCP: herramientas para asistentes de IA que navegan con el usuario (si el navegador lo admite)
(function () {
  "use strict";
  var mc = navigator.modelContext;
  if (!mc || typeof mc.registerTool !== "function") return;
  function texto(t) { return { content: [{ type: "text", text: t }] }; }
  var herramientas = [
    { name: "informacion_presupuesta",
      description: "Devuelve información actualizada de Presupuesta (qué es, funciones, precios, prueba gratis y contacto) en texto.",
      inputSchema: { type: "object", properties: {} },
      execute: function () {
        return fetch("/llms-full.txt").then(function (r) { return r.text(); }).then(texto);
      } },
    { name: "ver_precios",
      description: "Lleva al usuario a la sección de precios de Presupuesta.",
      inputSchema: { type: "object", properties: {} },
      execute: function () { location.href = "/#precios"; return texto("Mostrando los precios de Presupuesta."); } },
    { name: "empezar_prueba_gratis",
      description: "Abre el registro de Presupuesta para empezar la prueba gratis de 14 días.",
      inputSchema: { type: "object", properties: {} },
      execute: function () { location.href = "https://panel.presupuesta.net/registro"; return texto("Abriendo el registro de Presupuesta."); } },
    { name: "contactar_por_whatsapp",
      description: "Abre WhatsApp para escribir a Presupuesta con un mensaje.",
      inputSchema: { type: "object", properties: { mensaje: { type: "string", description: "Mensaje para Presupuesta" } } },
      execute: function (args) {
        var m = (args && args.mensaje) || "Hola, tengo una duda sobre Presupuesta";
        window.open("https://wa.me/34623810968?text=" + encodeURIComponent(m), "_blank", "noopener");
        return texto("Abriendo WhatsApp con Presupuesta.");
      } }
  ];
  herramientas.forEach(function (h) { try { mc.registerTool(h); } catch (e) { /* ya registrada o no admitida */ } });
})();
