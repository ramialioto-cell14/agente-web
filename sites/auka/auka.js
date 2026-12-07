// Auka Fin del Mundo: lógica compartida de la landing en español, inglés y portugués.
// Los precios se editan acá, una sola vez, para los tres idiomas. precio: null = "a consultar".
const WHATSAPP = "5492901469111";
const TIPO_CAMBIO = 1570; // ARS por USD, solo para mostrar un valor aproximado

const PRECIOS = { lagos: 230000, lobos: 105000, pinguinos: 199000, parque: 105000, esmeralda: null, paquete3: 396000 };
const MAPA = {
  lagos: { x: 710, y: 74 },
  lobos: { x: 600, y: 360 },
  pinguinos: { x: 840, y: 362, izquierda: true },
  parque: { x: 150, y: 286 },
  esmeralda: { x: 576, y: 156, izquierda: true }
};
const MESES_TEMPORADA = { pinguinos: [10, 11, 12, 1, 2, 3] };
// Fotos de Wikimedia Commons con licencia libre: autores y licencias en el pie de cada página.
// Archivos en fotos/<id>-400.webp y fotos/<id>-800.webp (recorte 3:2).
const FOTOS = ["lagos", "lobos", "pinguinos", "parque", "esmeralda", "paquete3"];
const BASE = new URL(".", document.currentScript.src).href;

const ALT = {
  es: { lagos: "Vista del Lago Escondido desde el Paso Garibaldi, con el camino de montaña entre el bosque", lobos: "Lobos marinos y cormoranes sobre las rocas de una isla del Canal Beagle, con la cordillera de fondo", pinguinos: "Colonia de pingüinos magallánicos en la costa de Isla Martillo", parque: "Bahía Lapataia vista entre árboles del Parque Nacional Tierra del Fuego", esmeralda: "Laguna Esmeralda rodeada de montañas con nieve", paquete3: "Ushuaia vista desde el Canal Beagle, con los montes Martial nevados detrás" },
  en: { lagos: "Lake Escondido seen from Garibaldi Pass, with the mountain road winding through the forest", lobos: "Sea lions and cormorants on the rocks of a Beagle Channel island, with mountains behind", pinguinos: "Colony of Magellanic penguins on the shore of Martillo Island", parque: "Lapataia Bay seen through the trees of Tierra del Fuego National Park", esmeralda: "Laguna Esmeralda surrounded by snowy mountains", paquete3: "Ushuaia seen from the Beagle Channel, with the snowy Martial range behind" },
  pt: { lagos: "Lago Escondido visto do Passo Garibaldi, com a estrada de montanha entre a floresta", lobos: "Lobos-marinhos e cormorões nas rochas de uma ilha do Canal Beagle, com a cordilheira ao fundo", pinguinos: "Colônia de pinguins-de-magalhães na costa da Ilha Martillo", parque: "Baía Lapataia vista entre as árvores do Parque Nacional Terra do Fogo", esmeralda: "Laguna Esmeralda cercada de montanhas com neve", paquete3: "Ushuaia vista do Canal Beagle, com os montes Martial nevados ao fundo" }
};

const TEXTOS = {
  es: {
    locale: "es-AR",
    meses: ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    excursiones: {
      lagos: { nombre: "Lagos 4x4 Off Road", etiqueta: "Lago Fagnano", resumen: "Valle Carbajal, Paso Garibaldi, lagos Escondido y Fagnano, Estancia La Carmen y licor en Haruwen. Incluye picada a orillas del Fagnano y almuerzo en Las Cotorras.", duracion: "7 h", salida: "Búsqueda en tu alojamiento", temporada: "Todo el año" },
      lobos: { nombre: "Navegación Isla de Lobos", etiqueta: "Faro Les Eclaireurs", resumen: "Canal Beagle, Isla de los Lobos y el faro Les Eclaireurs.", duracion: "3 h aprox.", salida: "Puerto Turístico", temporada: "Todo el año" },
      pinguinos: { nombre: "Navegación Pingüinera", etiqueta: "Isla Martillo", resumen: "Navegación por el Canal Beagle hasta la colonia de pingüinos de Isla Martillo.", duracion: "6 h aprox.", salida: "Puerto Turístico", temporada: "Octubre a marzo" },
      parque: { nombre: "Parque Nacional Tierra del Fuego", etiqueta: "Bahía Lapataia", resumen: "Ensenada Zaratiegui, Lago Roca, Bahía Lapataia y las lagunas Negra y Verde, con chofer guía baqueano. Entrada al parque aparte.", duracion: "5 h aprox.", salida: "8:00, desde tu alojamiento", temporada: "Todo el año" },
      esmeralda: { nombre: "Laguna Esmeralda (traslado)", etiqueta: "Laguna Esmeralda", resumen: "Traslado ida y vuelta al inicio del sendero. Trekking libre, sin guía, de unas 4 h 30 min. Agua y comida no incluidas.", duracion: "4 h 30 min de trekking", salida: "8:30 y 14:00, desde la agencia", temporada: "Todo el año" },
      paquete3: { nombre: "Paquete 3 días", resumen: "Traslado aeropuerto ida y vuelta, Parque Nacional e Isla de Lobos el segundo día y Lagos 4x4 con almuerzo el tercero. Por separado, las excursiones cuestan $ 440.000.", duracion: "3 días", salida: "Desde tu llegada", temporada: "Todo el año", paquete: true }
    },
    reservar: "Reservar", consultar: "Consultá", porPersona: "por persona", precioConsultar: "precio a consultar",
    elegir: "Elegí una excursión", consultarPrecio: "consultá precio",
    adulto: "adulto", adultos: "adultos", menor: "menor", menores: "menores", tarifaMenores: "(tarifa a confirmar)", sinExcursion: ", sin excursión elegida",
    aConsultar: "A consultar", sinMenores: " (sin menores)", y: " y ",
    noSale: (n, m, t) => `${n} no sale en ${m}. Temporada: ${t.toLowerCase()}.`,
    err: { excursion: "Elegí una excursión.", fecha: "Elegí la fecha.", fechaMin: "Elegí una fecha a partir de mañana.", temporada: "Esa fecha está fuera de temporada para esta excursión.", adultos: "Tiene que viajar al menos un adulto.", nombre: "Escribí tu nombre y apellido.", email: "Revisá el email, por ejemplo nombre@correo.com." },
    msg: { hola: "Hola Auka, quiero reservar:", excursion: "Excursión", fecha: "Fecha", personas: "Personas", total: "Total estimado", nombre: "Nombre", alojamiento: "Alojamiento", vuelo: "Vuelo de llegada", email: "Email", idioma: "Idioma de los documentos" },
    conf: { titulo: "Solicitud lista para enviar", excursion: "Excursión", fecha: "Fecha", personas: "Personas", total: "Total", texto: "Enviala por WhatsApp para que te confirmemos el lugar. Todavía no está reservada.", boton: "Enviar por WhatsApp" }
  },
  en: {
    locale: "en-US",
    meses: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    excursiones: {
      lagos: { nombre: "Lakes 4x4 Off Road", etiqueta: "Lake Fagnano", resumen: "Carbajal Valley, Garibaldi Pass, lakes Escondido and Fagnano, La Carmen ranch and a liqueur tasting at Haruwen. Includes a snack by Lake Fagnano and lunch at Las Cotorras.", duracion: "7 h", salida: "Pick-up at your hotel", temporada: "All year" },
      lobos: { nombre: "Sea Lion Island boat trip", etiqueta: "Les Eclaireurs", resumen: "Beagle Channel, Sea Lion Island and Les Eclaireurs Lighthouse.", duracion: "3 h approx.", salida: "Tourist Port", temporada: "All year" },
      pinguinos: { nombre: "Penguin colony boat trip", etiqueta: "Martillo Island", resumen: "Boat trip along the Beagle Channel to the penguin colony on Martillo Island.", duracion: "6 h approx.", salida: "Tourist Port", temporada: "October to March" },
      parque: { nombre: "Tierra del Fuego National Park", etiqueta: "Lapataia Bay", resumen: "Zaratiegui Bay, Lake Roca, Lapataia Bay and the Black and Green lagoons, with a local driver-guide. Park entrance fee not included.", duracion: "5 h approx.", salida: "8:00 am, from your hotel", temporada: "All year" },
      esmeralda: { nombre: "Laguna Esmeralda (transfer)", etiqueta: "Laguna Esmeralda", resumen: "Round-trip transfer to the trailhead. Self-guided hike of about 4.5 hours, no guide. Water and food not included.", duracion: "4.5 h hike", salida: "8:30 am and 2:00 pm, from our office", temporada: "All year" },
      paquete3: { nombre: "3-day package", resumen: "Round-trip airport transfer, National Park and Sea Lion Island on day two, and Lakes 4x4 with lunch on day three. Booked separately, the tours cost ARS 440,000.", duracion: "3 days", salida: "From your arrival", temporada: "All year", paquete: true }
    },
    reservar: "Book", consultar: "Ask us", porPersona: "per person", precioConsultar: "price on request",
    elegir: "Choose a tour", consultarPrecio: "price on request",
    adulto: "adult", adultos: "adults", menor: "child", menores: "children", tarifaMenores: "(rate to be confirmed)", sinExcursion: ", no tour selected",
    aConsultar: "On request", sinMenores: " (children not included)", y: " and ",
    noSale: (n, m, t) => `${n} does not run in ${m}. Season: ${t}.`,
    err: { excursion: "Choose a tour.", fecha: "Choose a date.", fechaMin: "Choose a date from tomorrow onwards.", temporada: "That date is outside the season for this tour.", adultos: "At least one adult must travel.", nombre: "Enter your full name.", email: "Check the email, for example name@mail.com." },
    msg: { hola: "Hi Auka, I would like to book:", excursion: "Tour", fecha: "Date", personas: "Guests", total: "Estimated total", nombre: "Name", alojamiento: "Hotel", vuelo: "Arrival flight", email: "Email", idioma: "Language for documents" },
    conf: { titulo: "Request ready to send", excursion: "Tour", fecha: "Date", personas: "Guests", total: "Total", texto: "Send it on WhatsApp so we can confirm your spot. It is not booked yet.", boton: "Send on WhatsApp" }
  },
  pt: {
    locale: "pt-BR",
    meses: ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"],
    excursiones: {
      lagos: { nombre: "Lagos 4x4 Off Road", etiqueta: "Lago Fagnano", resumen: "Vale Carbajal, Passo Garibaldi, lagos Escondido e Fagnano, Estância La Carmen e licor em Haruwen. Inclui petiscos à beira do Lago Fagnano e almoço em Las Cotorras.", duracion: "7 h", salida: "Busca na sua hospedagem", temporada: "O ano todo" },
      lobos: { nombre: "Navegação Ilha dos Lobos", etiqueta: "Farol Les Eclaireurs", resumen: "Canal Beagle, Ilha dos Lobos e o Farol Les Eclaireurs.", duracion: "3 h aprox.", salida: "Porto Turístico", temporada: "O ano todo" },
      pinguinos: { nombre: "Navegação Pinguineira", etiqueta: "Ilha Martillo", resumen: "Navegação pelo Canal Beagle até a colônia de pinguins da Ilha Martillo.", duracion: "6 h aprox.", salida: "Porto Turístico", temporada: "Outubro a março" },
      parque: { nombre: "Parque Nacional Terra do Fogo", etiqueta: "Baía Lapataia", resumen: "Enseada Zaratiegui, Lago Roca, Baía Lapataia e as lagoas Negra e Verde, com motorista-guia local. Entrada do parque não incluída.", duracion: "5 h aprox.", salida: "8:00, na sua hospedagem", temporada: "O ano todo" },
      esmeralda: { nombre: "Laguna Esmeralda (traslado)", etiqueta: "Laguna Esmeralda", resumen: "Traslado ida e volta até o início da trilha. Trilha livre, sem guia, de cerca de 4h30. Água e comida não incluídas.", duracion: "4h30 de trilha", salida: "8:30 e 14:00, da agência", temporada: "O ano todo" },
      paquete3: { nombre: "Pacote 3 dias", resumen: "Traslado aeroporto ida e volta, Parque Nacional e Ilha dos Lobos no segundo dia e Lagos 4x4 com almoço no terceiro. Separados, os passeios custam ARS 440.000.", duracion: "3 dias", salida: "A partir da sua chegada", temporada: "O ano todo", paquete: true }
    },
    reservar: "Reservar", consultar: "Consulte", porPersona: "por pessoa", precioConsultar: "preço sob consulta",
    elegir: "Escolha um passeio", consultarPrecio: "preço sob consulta",
    adulto: "adulto", adultos: "adultos", menor: "criança", menores: "crianças", tarifaMenores: "(tarifa a confirmar)", sinExcursion: ", nenhum passeio escolhido",
    aConsultar: "Sob consulta", sinMenores: " (sem crianças)", y: " e ",
    noSale: (n, m, t) => `${n} não opera em ${m}. Temporada: ${t.toLowerCase()}.`,
    err: { excursion: "Escolha um passeio.", fecha: "Escolha a data.", fechaMin: "Escolha uma data a partir de amanhã.", temporada: "Essa data está fora da temporada deste passeio.", adultos: "Pelo menos um adulto precisa viajar.", nombre: "Escreva seu nome completo.", email: "Confira o email, por exemplo nome@email.com." },
    msg: { hola: "Olá Auka, quero reservar:", excursion: "Passeio", fecha: "Data", personas: "Pessoas", total: "Total estimado", nombre: "Nome", alojamiento: "Hospedagem", vuelo: "Voo de chegada", email: "Email", idioma: "Idioma dos documentos" },
    conf: { titulo: "Solicitação pronta para enviar", excursion: "Passeio", fecha: "Data", personas: "Pessoas", total: "Total", texto: "Envie pelo WhatsApp para confirmarmos a sua vaga. Ainda não está reservada.", boton: "Enviar pelo WhatsApp" }
  }
};

const IDIOMA = (document.documentElement.lang || "es").slice(0, 2);
const T = TEXTOS[IDIOMA] || TEXTOS.es;
const EXCURSIONES = Object.keys(PRECIOS).map(id => ({
  id, ...T.excursiones[id], precio: PRECIOS[id], mapa: MAPA[id], meses: MESES_TEMPORADA[id] || []
}));

const formatoARS = new Intl.NumberFormat(T.locale, { style: "currency", currency: "ARS", currencyDisplay: IDIOMA === "es" ? "narrowSymbol" : "code", maximumFractionDigits: 0 });
const formatoUSD = new Intl.NumberFormat(T.locale, { maximumFractionDigits: 0 });
const ars = n => formatoARS.format(n);
const usdAprox = n => "≈ USD " + formatoUSD.format(Math.round(n / TIPO_CAMBIO));
const $ = s => document.querySelector(s);

const mapa = $("#mapa"), detalle = $("#mapa-detalle"), cuerpo = $("#tablero-cuerpo"), select = $("#excursion"), form = $("#formulario");

// Rutas: fondo marino + trazo sol
document.querySelectorAll("#rutas path").forEach(p => {
  const fondo = p.cloneNode();
  fondo.setAttribute("class", "ruta-fondo");
  p.setAttribute("class", "ruta");
  p.before(fondo);
});

EXCURSIONES.filter(e => e.mapa).forEach(e => {
  const b = document.createElement("button");
  b.type = "button";
  b.className = "punto" + (e.mapa.izquierda ? " izquierda" : "");
  b.style.left = (e.mapa.x / 10) + "%";
  b.style.top = (e.mapa.y / 6) + "%";
  b.dataset.id = e.id;
  b.setAttribute("aria-pressed", "false");
  b.setAttribute("aria-label", e.nombre + ", " + e.etiqueta);
  b.innerHTML = "<span></span>";
  b.querySelector("span").textContent = e.etiqueta;
  b.addEventListener("click", () => elegir(e.id, { origen: "mapa" }));
  mapa.appendChild(b);
});

const COLUMNAS = { es: ["Duración", "Salida"], en: ["Duration", "Departure"], pt: ["Duração", "Saída"] }[IDIOMA] || ["Duración", "Salida"];
EXCURSIONES.forEach(e => {
  const tr = document.createElement("tr");
  tr.dataset.id = e.id;
  if (e.paquete) tr.className = "paquete";
  const precio = e.precio
    ? `<span class="precio">${ars(e.precio)}<small>${usdAprox(e.precio)}</small></span>`
    : `<span class="precio consultar">${T.consultar}</span>`;
  tr.innerHTML = `
    <td><div class="excursion"><img width="400" height="267" loading="lazy" decoding="async" sizes="(max-width: 720px) 100vw, 168px"><div><span class="excursion-nombre"></span><span class="excursion-resumen"></span></div></div></td>
    <td data-col="${COLUMNAS[0]}"></td><td data-col="${COLUMNAS[1]}"></td>
    <td><span class="temporada"></span></td>
    <td>${precio}</td>
    <td><a class="boton" href="#reserva"></a></td>`;
  const img = tr.querySelector(".excursion img");
  if (FOTOS.includes(e.id)) {
    img.src = `${BASE}fotos/${e.id}-400.webp`;
    img.srcset = `${BASE}fotos/${e.id}-400.webp 400w, ${BASE}fotos/${e.id}-800.webp 800w`;
    img.alt = (ALT[IDIOMA] || ALT.es)[e.id];
  } else {
    img.remove();
  }
  tr.querySelector(".excursion-nombre").textContent = e.nombre;
  tr.querySelector(".excursion-resumen").textContent = e.resumen;
  tr.querySelectorAll("td[data-col]")[0].textContent = e.duracion;
  tr.querySelectorAll("td[data-col]")[1].textContent = e.salida;
  tr.querySelector(".temporada").textContent = e.temporada;
  const enlace = tr.querySelector(".boton");
  enlace.textContent = T.reservar;
  enlace.setAttribute("aria-label", T.reservar + ": " + e.nombre);
  enlace.addEventListener("click", () => elegir(e.id));
  cuerpo.appendChild(tr);

  const opt = document.createElement("option");
  opt.value = e.id;
  opt.textContent = e.nombre + (e.precio ? ` (${ars(e.precio)})` : ` (${T.consultarPrecio})`);
  select.appendChild(opt);
});
const vacia = document.createElement("option");
vacia.value = "";
vacia.textContent = T.elegir;
select.prepend(vacia);

function elegir(id, { origen } = {}) {
  const e = EXCURSIONES.find(x => x.id === id);
  document.querySelectorAll(".activa").forEach(r => r.classList.remove("activa"));
  document.querySelectorAll(`[data-ruta="${id}"]`).forEach(r => { void r.getBoundingClientRect(); r.classList.add("activa"); });
  document.querySelectorAll(".punto").forEach(p => p.setAttribute("aria-pressed", String(p.dataset.id === id)));
  document.querySelectorAll("#tablero-cuerpo tr").forEach(tr => tr.classList.toggle("elegida", tr.dataset.id === id));
  if (e) {
    detalle.innerHTML = "";
    const fuerte = document.createElement("strong");
    fuerte.textContent = e.nombre;
    detalle.append(fuerte, `: ${e.duracion}, ${e.precio ? ars(e.precio) + " " + T.porPersona : T.precioConsultar}.`);
    select.value = id;
    limpiarError(select);
    actualizar();
  }
  if (origen === "mapa") history.replaceState(null, "", "#" + id);
}

const fecha = $("#fecha");
const manana = new Date();
manana.setDate(manana.getDate() + 1);
const dd = n => String(n).padStart(2, "0");
fecha.min = `${manana.getFullYear()}-${dd(manana.getMonth() + 1)}-${dd(manana.getDate())}`;

const fueraDeTemporada = (e, v) => !!(e && v && e.meses.length && !e.meses.includes(Number(v.slice(5, 7))));

function actualizar() {
  const e = EXCURSIONES.find(x => x.id === select.value);
  const adultos = Math.max(0, parseInt($("#adultos").value, 10) || 0);
  const menores = Math.max(0, parseInt($("#menores").value, 10) || 0);
  const total = e && e.precio ? e.precio * adultos : 0;
  const partes = [`${adultos} ${adultos === 1 ? T.adulto : T.adultos}`];
  if (menores) partes.push(`${menores} ${menores === 1 ? T.menor : T.menores} ${T.tarifaMenores}`);
  $("#total-detalle").textContent = partes.join(T.y) + (e ? "" : T.sinExcursion);
  $("#total-cifra").textContent = e && !e.precio ? T.aConsultar : ars(total);
  $("#total-usd").textContent = total ? usdAprox(total) : "";

  const aviso = $("#aviso-temporada");
  if (fueraDeTemporada(e, fecha.value)) {
    aviso.textContent = T.noSale(e.nombre, T.meses[Number(fecha.value.slice(5, 7)) - 1], e.temporada);
    aviso.hidden = false;
  } else {
    aviso.hidden = true;
  }
  return { e, adultos, menores, total };
}

function marcarError(campo, mensaje) {
  campo.setAttribute("aria-invalid", "true");
  const err = document.getElementById(campo.id + "-error");
  if (err) err.textContent = mensaje;
}
function limpiarError(campo) {
  campo.removeAttribute("aria-invalid");
  const err = document.getElementById(campo.id + "-error");
  if (err) err.textContent = "";
}

form.addEventListener("input", ev => { limpiarError(ev.target); actualizar(); });
select.addEventListener("change", () => { if (select.value) elegir(select.value); });

form.addEventListener("submit", ev => {
  ev.preventDefault();
  const { e, adultos, total } = actualizar();
  const nombre = $("#nombre"), email = $("#email"), ad = $("#adultos");
  const errores = [];
  if (!e) errores.push([select, T.err.excursion]);
  if (!fecha.value) errores.push([fecha, T.err.fecha]);
  else if (fecha.value < fecha.min) errores.push([fecha, T.err.fechaMin]);
  else if (fueraDeTemporada(e, fecha.value)) errores.push([fecha, T.err.temporada]);
  if (adultos < 1) errores.push([ad, T.err.adultos]);
  if (!nombre.value.trim()) errores.push([nombre, T.err.nombre]);
  if (email.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) errores.push([email, T.err.email]);

  [select, fecha, ad, nombre, email].forEach(limpiarError);
  const conf = $("#confirmacion");
  if (errores.length) {
    errores.forEach(([c, m]) => marcarError(c, m));
    conf.innerHTML = "";
    errores[0][0].focus();
    return;
  }

  const fechaTexto = new Date(fecha.value + "T12:00:00").toLocaleDateString(T.locale, { weekday: "long", day: "numeric", month: "long", year: "numeric" });
  const personas = $("#total-detalle").textContent;
  const totalTexto = e.precio ? ars(total) + (Number($("#menores").value) ? T.sinMenores : "") : T.aConsultar;
  const campo = id => $(id).value.trim();
  const M = T.msg;
  // El mensaje llega a la agencia: siempre incluye el nombre de la excursión en español para identificarla.
  const nombreAgencia = TEXTOS.es.excursiones[e.id].nombre;
  const mensaje = [
    M.hola,
    `${M.excursion}: ${e.nombre}${IDIOMA === "es" ? "" : ` [${nombreAgencia}]`}`,
    `${M.fecha}: ${fechaTexto}`,
    `${M.personas}: ${personas}`,
    `${M.total}: ${totalTexto}`,
    `${M.nombre}: ${campo("#nombre")}`,
    campo("#hotel") && `${M.alojamiento}: ${campo("#hotel")}`,
    campo("#vuelo") && `${M.vuelo}: ${campo("#vuelo")}`,
    campo("#email") && `${M.email}: ${campo("#email")}`,
    `${M.idioma}: ${$("#idioma").value}`
  ].filter(Boolean).join("\n");

  const C = T.conf;
  conf.innerHTML = `
    <div class="confirmacion">
      <h3></h3>
      <dl><dt></dt><dd></dd><dt></dt><dd></dd><dt></dt><dd></dd><dt></dt><dd></dd></dl>
      <p></p>
      <a class="boton" target="_blank" rel="noopener"></a>
    </div>`;
  conf.querySelector("h3").textContent = C.titulo;
  conf.querySelector("p").textContent = C.texto;
  const a = conf.querySelector("a");
  a.textContent = C.boton;
  a.href = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(mensaje)}`;
  const dts = conf.querySelectorAll("dt"), dds = conf.querySelectorAll("dd");
  [[C.excursion, e.nombre], [C.fecha, fechaTexto], [C.personas, personas], [C.total, totalTexto]].forEach(([k, v], i) => {
    dts[i].textContent = k;
    dds[i].textContent = v;
  });
  conf.focus();
});

const inicial = location.hash.slice(1);
elegir(EXCURSIONES.some(x => x.id === inicial) ? inicial : "lagos");
