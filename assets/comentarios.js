/*
 * Comentarios públicos de cada parashá.
 *
 * Cada página /parasha/<slug>/ y /para-comprender/<slug>/ lleva:
 *   <section id="comentarios" class="comentarios">…</section>
 *   <script src="/assets/comentarios.js" defer></script>
 *
 * La parashá se toma de la URL (no de un atributo), así nueva-parasha.sh
 * puede clonar la página sin arrastrar los comentarios de la semana anterior.
 * Se guardan en api.zoharlatinoamerica.site (backend/app/routers/comentarios.py):
 * sólo nombre, texto y fecha. Ni correo ni IP. Ver /acerca/#privacidad.
 * Todo el texto ajeno se pinta con textContent: nunca como HTML.
 */
(function () {
  "use strict";

  var API = "https://api.zoharlatinoamerica.site/comentarios/";
  var m = location.pathname.match(/^\/(?:parasha|para-comprender)\/([a-z]+(?:-[a-z]+)*-5[0-9]{3})\/?/);
  var raiz = document.getElementById("comentarios");
  if (!m || !raiz) return;
  var slug = m[1];

  var css = [
    ".comentarios{margin:3rem 0 2rem;padding-top:1.6rem;border-top:1px solid rgba(184,146,42,.35)}",
    ".comentarios .intro{font-size:.95em;color:#6b5d3f;margin-bottom:1.2rem}",
    ".comentarios form{background:var(--hueso,#f6f0e2);border:1px solid rgba(184,146,42,.35);padding:1.2rem 1.4rem;margin-bottom:1.8rem}",
    ".comentarios label{display:block;font-family:'Source Sans 3',sans-serif;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:#8a7a55;margin:.2rem 0 .35rem}",
    ".comentarios input[type=text],.comentarios textarea{width:100%;box-sizing:border-box;font:inherit;font-size:1rem;padding:.6rem .7rem;border:1px solid rgba(138,122,85,.5);background:#fffdf7;color:inherit;margin-bottom:.9rem}",
    ".comentarios textarea{min-height:7.5rem;resize:vertical}",
    ".comentarios .trampa{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}",
    ".comentarios .fila{display:flex;flex-wrap:wrap;gap:.8rem;align-items:center;justify-content:space-between}",
    ".comentarios button{font-family:'Source Sans 3',sans-serif;font-weight:600;letter-spacing:.04em;padding:.65rem 1.4rem;border:0;cursor:pointer;background:var(--carmesi,#7a1f2b);color:#fff}",
    ".comentarios button[disabled]{opacity:.6;cursor:wait}",
    ".comentarios .nota{font-family:'Source Sans 3',sans-serif;font-size:.8rem;color:#8a7a55;margin:.6rem 0 0}",
    ".comentarios .contador{font-family:'Source Sans 3',sans-serif;font-size:.75rem;color:#8a7a55}",
    ".comentarios .aviso{font-family:'Source Sans 3',sans-serif;font-size:.9rem;margin:.8rem 0 0;padding:.6rem .8rem}",
    ".comentarios .aviso.ok{background:#eef4e6;color:#3d5a24}",
    ".comentarios .aviso.error{background:#f7e6e6;color:#7a1f2b}",
    ".comentarios ol{list-style:none;padding:0;margin:0}",
    ".comentarios li{padding:1rem 0;border-bottom:1px solid rgba(184,146,42,.2)}",
    ".comentarios .quien{font-family:'Source Sans 3',sans-serif;font-size:.85rem;color:#8a7a55;margin-bottom:.35rem}",
    ".comentarios .quien strong{color:#3b2f1a;font-size:.95rem;margin-right:.5rem}",
    ".comentarios .texto{white-space:pre-line;margin:0}",
    ".comentarios .vacio{color:#8a7a55;font-style:italic}"
  ].join("\n");
  var estilo = document.createElement("style");
  estilo.textContent = css;
  document.head.appendChild(estilo);

  function el(tag, attrs, hijos) {
    var n = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (k === "text") n.textContent = attrs[k];
      else if (k === "class") n.className = attrs[k];
      else n.setAttribute(k, attrs[k]);
    }
    (hijos || []).forEach(function (h) { if (h) n.appendChild(h); });
    return n;
  }

  function fecha(iso) {
    var d = new Date(iso);
    if (isNaN(d)) return "";
    try {
      return d.toLocaleString("es-MX", { day: "numeric", month: "long", year: "numeric", hour: "2-digit", minute: "2-digit" });
    } catch (e) { return d.toISOString().slice(0, 10); }
  }

  function item(c) {
    return el("li", { id: "comentario-" + c.id }, [
      el("p", { class: "quien" }, [el("strong", { text: c.nombre }), el("span", { text: fecha(c.creado) })]),
      el("p", { class: "texto", text: c.texto })
    ]);
  }

  // ---- estructura
  var MAX = 2000;
  var intro = el("p", { class: "intro", text: "¿Una pregunta, una observación, algo que te enseñó esta parashá? Déjalo aquí para quien estudie después. Los comentarios aparecen del más reciente al más antiguo." });
  var nombre = el("input", { type: "text", id: "c-nombre", name: "nombre", maxlength: "60", autocomplete: "given-name", required: "" });
  var texto = el("textarea", { id: "c-texto", name: "texto", maxlength: String(MAX), required: "" });
  var trampa = el("input", { type: "text", name: "sitio", tabindex: "-1", autocomplete: "off" });
  var contador = el("span", { class: "contador", text: "0 / " + MAX });
  var boton = el("button", { type: "submit", text: "Publicar comentario" });
  var aviso = el("p", { class: "aviso", role: "status", "aria-live": "polite", hidden: "" });
  var nota = el("p", { class: "nota" });
  nota.appendChild(document.createTextNode("Se publican tu nombre y tu comentario, con la fecha. No pedimos correo ni guardamos tu IP. Sin enlaces; los comentarios irrespetuosos se retiran. "));
  nota.appendChild(el("a", { href: "/acerca/#privacidad", text: "Privacidad" }));
  var form = el("form", { novalidate: "" }, [
    el("label", { for: "c-nombre", text: "Tu nombre" }), nombre,
    el("label", { for: "c-texto", text: "Comentario, pregunta u observación" }), texto,
    el("div", { class: "trampa", "aria-hidden": "true" }, [el("label", { text: "No llenar" }), trampa]),
    el("div", { class: "fila" }, [contador, boton]),
    aviso, nota
  ]);
  var titulo = el("h3", { text: "Comentarios" });
  titulo.style.cssText = "font-family:'Cinzel',serif;font-size:1.1rem;margin:0 0 .6rem";
  var lista = el("ol", { "aria-label": "Comentarios" });
  var estado = el("p", { class: "vacio", text: "Cargando comentarios…" });

  // Se conserva lo que traiga la página (el h2 y el <noscript>).
  raiz.appendChild(intro);
  raiz.appendChild(form);
  raiz.appendChild(titulo);
  raiz.appendChild(estado);
  raiz.appendChild(lista);

  try { nombre.value = localStorage.getItem("zl-comentario-nombre") || ""; } catch (e) {}

  texto.addEventListener("input", function () { contador.textContent = texto.value.length + " / " + MAX; });

  function mostrar(msg, ok) {
    aviso.textContent = msg;
    aviso.className = "aviso " + (ok ? "ok" : "error");
    aviso.hidden = false;
  }

  function vaciar() {
    estado.hidden = lista.children.length > 0;
    estado.textContent = "Todavía no hay comentarios. Sé el primero.";
  }

  // ---- cargar
  fetch(API + slug, { headers: { Accept: "application/json" } })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) {
      (d.comentarios || []).forEach(function (c) { lista.appendChild(item(c)); });
      vaciar();
      if (location.hash.indexOf("#comentario-") === 0) {
        var x = document.getElementById(location.hash.slice(1));
        if (x) x.scrollIntoView();
      }
    })
    .catch(function () { estado.textContent = "No se pudieron cargar los comentarios. Intenta recargar la página."; });

  // ---- publicar
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    aviso.hidden = true;
    var n = nombre.value.trim(), t = texto.value.trim();
    if (!n) { mostrar("Escribe un nombre (puede ser sólo tu nombre de pila).", false); nombre.focus(); return; }
    if (t.length < 3) { mostrar("El comentario está vacío.", false); texto.focus(); return; }
    boton.disabled = true;
    fetch(API + slug, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ nombre: n, texto: t, sitio: trampa.value })
    })
      .then(function (r) {
        return r.json().catch(function () { return {}; }).then(function (d) { return { r: r, d: d }; });
      })
      .then(function (x) {
        if (!x.r.ok) {
          var det = x.d && x.d.detail;
          mostrar(typeof det === "string" ? det : "No se pudo publicar. Revisa el texto e intenta de nuevo.", false);
          return;
        }
        try { localStorage.setItem("zl-comentario-nombre", n); } catch (e) {}
        texto.value = "";
        contador.textContent = "0 / " + MAX;
        if (x.d.comentario) {
          var ya = document.getElementById("comentario-" + x.d.comentario.id);
          if (!ya) lista.insertBefore(item(x.d.comentario), lista.firstChild);
          vaciar();
          mostrar("Gracias. Tu comentario ya está publicado.", true);
        } else {
          mostrar("Gracias. Tu comentario se publicará cuando se revise.", true);
        }
      })
      .catch(function () { mostrar("No se pudo conectar. Intenta de nuevo en un momento.", false); })
      .then(function () { boton.disabled = false; });
  });
})();
