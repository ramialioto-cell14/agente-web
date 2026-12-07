#!/usr/bin/env python3
"""Genera la landing de Auka en español, inglés y portugués.

Uso: python3 tools/generar-auka.py
Escribe sites/auka/index.html (es), sites/auka/en/index.html y sites/auka/pt/index.html.
Los estilos (auka.css) y la lógica con los precios (auka.js) son compartidos: editarlos una sola vez.
Para cambiar un texto estático, editarlo acá en los tres idiomas y volver a correr el script.
"""
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "sites" / "auka"
BASE_URL = "https://ramialioto-cell14.github.io/agente-web/auka/"
IDIOMAS = {"es": "", "en": "en/", "pt": "pt/"}
HTML_LANG = {"es": "es-AR", "en": "en", "pt": "pt-BR"}

T = {
    "es": {
        "title": "Auka Fin del Mundo · Agencia de turismo en Ushuaia",
        "description": "Excursiones en Ushuaia con Auka Fin del Mundo: Lagos 4x4 Off Road con almuerzo, navegaciones por el Canal Beagle a Isla de Lobos y la Pingüinera, Parque Nacional Tierra del Fuego y traslados a Laguna Esmeralda.",
        "og_title": "Auka Fin del Mundo · Excursiones en Ushuaia",
        "og_description": "Lagos 4x4, Canal Beagle, Pingüinera y Parque Nacional. Reservá por WhatsApp.",
        "og_locale": "es_AR",
        "saltar": "Saltar al contenido",
        "marca_sub": "Fin del Mundo · Ushuaia",
        "nav_aria": "Principal",
        "nav_excursiones": "Excursiones",
        "nav_practico": "Antes de salir",
        "nav_reservar": "Reservar",
        "idiomas_aria": "Idioma",
        "h1": "Excursiones en Ushuaia, del Canal Beagle a los lagos de la cordillera",
        "hero_p": "Lagos 4x4 con almuerzo de cordero, navegaciones a Isla de Lobos y a la Pingüinera, y el Parque Nacional con chofer guía de la zona. Reservás por WhatsApp y recibís tus vouchers e itinerario en el celular.",
        "cta1": "Reservar excursión",
        "cta2": "Ver precios",
        "mapa_titulo": "Mapa esquemático del Canal Beagle con las excursiones de Auka desde Ushuaia",
        "mapa_canal": "Canal Beagle",
        "mapa_navarino": "Isla Navarino (Chile)",
        "mapa_cordillera": "Cordillera Fueguina",
        "mapa_ayuda": "Tocá un punto del mapa para ver el recorrido.",
        "mapa_escala": "Mapa esquemático, no a escala.",
        "garantias": [
            ("Vouchers por WhatsApp", "Recibís voucher e itinerario en PDF, en español, inglés o portugués."),
            ("Te buscamos en tu alojamiento", "En Lagos 4x4 y Parque Nacional, con chofer guía baqueano."),
            ("Reprogramación por clima", "Si el clima obliga a cambiar una salida, te avisamos por WhatsApp."),
            ("Pagás como te quede cómodo", "Mercado Pago, transferencia, efectivo, tarjeta en la agencia o dólares."),
        ],
        "salidas_h2": "Excursiones y precios",
        "salidas_intro": "Precios finales por persona adulta, en pesos argentinos. Tarifa de menores: consultanos. Las navegaciones salen del Puerto Turístico; para el resto te buscamos en tu alojamiento.",
        "tabla_caption": "Excursiones de Auka con duración, salida, temporada y precio por persona",
        "th": ["Excursión", "Duración", "Salida", "Temporada", "Por persona", "Acción"],
        "equipaje_h3": "Guarda equipaje en la agencia",
        "equipaje_p": "Para el día de llegada o de regreso. Precio por bulto, en San Martín 929.",
        "equipaje": [("Hasta 3 horas", "$ 5.000"), ("Hasta 5 horas", "$ 8.000"), ("Hasta 8 horas", "$ 10.000")],
        "traslados_h3": "Traslados aeropuerto",
        "traslados_p": "Te esperamos en el hall de arribos con un cartel con tu nombre, y te llevamos al aeropuerto el día del regreso. Privado o compartido: consultanos el precio con tu número de vuelo.",
        "nota": "Precios con impuestos incluidos. La entrada al Parque Nacional se paga aparte. El valor en dólares es aproximado.",
        "reserva_h2": "Reservá tu excursión",
        "reserva_p": "Elegí la excursión y la fecha, y mandanos la solicitud por WhatsApp. Te respondemos desde la agencia con la disponibilidad.",
        "pasos": [
            "Completás el formulario y enviás la solicitud por WhatsApp.",
            "Te confirmamos lugar y horario, y te pasamos las formas de pago.",
            "Recibís el voucher y el itinerario en PDF, con el punto de encuentro y qué llevar.",
        ],
        "f_excursion": "Excursión",
        "f_fecha": "Fecha",
        "f_idioma": "Idioma de los documentos",
        "f_adultos": "Adultos",
        "f_menores": "Menores",
        "f_hotel": "Alojamiento",
        "f_hotel_ph": "Hotel y dirección…",
        "f_nombre": "Nombre y apellido",
        "f_email": "Email",
        "f_opcional": "Opcional.",
        "f_vuelo": "Vuelo de llegada",
        "f_vuelo_ph": "Ej.: AR 1890, 14:30…",
        "f_vuelo_ayuda": "Opcional, si querés traslado.",
        "f_total_inicial": "2 adultos",
        "f_enviar": "Preparar solicitud de reserva",
        "practico_h2": "Antes de salir",
        "llevar_h3": "Qué llevar",
        "llevar": [
            "Abrigo en capas y campera impermeable o rompeviento, también en verano.",
            "Gorro y lentes de sol.",
            "Calzado cómodo; para Laguna Esmeralda, botas de trekking, agua y comida.",
            "Documento y el voucher en el celular.",
        ],
        "encuentro_h3": "Puntos de encuentro",
        "encuentro": [
            ("Navegaciones:", "Puerto Turístico de Ushuaia (Av. Prefectura Naval Argentina), 30 minutos antes de la salida."),
            ("Laguna Esmeralda:", "salida desde la agencia, San Martín 929. Los domingos te buscamos en tu alojamiento."),
            ("Lagos y Parque:", "te buscamos en tu alojamiento; te confirmamos la hora el día anterior."),
        ],
        "clima_h3": "Clima y temporadas",
        "clima": [
            "El clima en Ushuaia cambia rápido: vestite en capas aunque haya sol. La Pingüinera opera de octubre a marzo; el resto de las excursiones, todo el año.",
            "Si una salida se reprograma por clima, te avisamos por WhatsApp.",
        ],
        "pie_logo_alt": "Auka Fin del Mundo, agencia de turismo en Ushuaia",
        "pie_agencia": "Agencia",
        "pie_pais": "Tierra del Fuego, Argentina",
        "pie_contacto": "Contacto",
    },
    "en": {
        "title": "Auka Fin del Mundo · Tours in Ushuaia, Argentina",
        "description": "Tours in Ushuaia with Auka Fin del Mundo: Lakes 4x4 Off Road with lunch, Beagle Channel boat trips to Sea Lion Island and the penguin colony, Tierra del Fuego National Park and transfers to Laguna Esmeralda.",
        "og_title": "Auka Fin del Mundo · Tours in Ushuaia",
        "og_description": "Lakes 4x4, Beagle Channel, penguin colony and National Park. Book on WhatsApp.",
        "og_locale": "en_US",
        "saltar": "Skip to content",
        "marca_sub": "Fin del Mundo · Ushuaia",
        "nav_aria": "Main",
        "nav_excursiones": "Tours",
        "nav_practico": "Before you go",
        "nav_reservar": "Book",
        "idiomas_aria": "Language",
        "h1": "Ushuaia tours, from the Beagle Channel to the lakes",
        "hero_p": "Lakes 4x4 with a lamb lunch, boat trips to Sea Lion Island and the penguin colony, and the National Park with a local driver-guide. Book on WhatsApp and get your vouchers and itinerary on your phone.",
        "cta1": "Book a tour",
        "cta2": "See prices",
        "mapa_titulo": "Schematic map of the Beagle Channel with Auka's tours from Ushuaia",
        "mapa_canal": "Beagle Channel",
        "mapa_navarino": "Navarino Island (Chile)",
        "mapa_cordillera": "Fuegian Andes",
        "mapa_ayuda": "Tap a point on the map to see the route.",
        "mapa_escala": "Schematic map, not to scale.",
        "garantias": [
            ("Vouchers on WhatsApp", "Get your voucher and itinerary as a PDF in English, Spanish or Portuguese."),
            ("Hotel pick-up", "For Lakes 4x4 and the National Park, with a local driver-guide."),
            ("Weather rescheduling", "If the weather forces a change, we let you know on WhatsApp."),
            ("Pay your way", "Mercado Pago, bank transfer, cash, card at our office or US dollars."),
        ],
        "salidas_h2": "Tours and prices",
        "salidas_intro": "Final prices per adult, in Argentine pesos (ARS). Children's rates: ask us. Boat trips leave from the Tourist Port; for the other tours we pick you up at your hotel.",
        "tabla_caption": "Auka tours with duration, departure, season and price per person",
        "th": ["Tour", "Duration", "Departure", "Season", "Per person", "Action"],
        "equipaje_h3": "Luggage storage at our office",
        "equipaje_p": "For your arrival or departure day. Price per bag, at San Martín 929.",
        "equipaje": [("Up to 3 hours", "ARS 5,000"), ("Up to 5 hours", "ARS 8,000"), ("Up to 8 hours", "ARS 10,000")],
        "traslados_h3": "Airport transfers",
        "traslados_p": "We meet you in the arrivals hall with a sign with your name, and take you to the airport on your way home. Private or shared: send us your flight number for a quote.",
        "nota": "Prices include taxes. The National Park entrance fee is paid separately. Dollar amounts are approximate.",
        "reserva_h2": "Book your tour",
        "reserva_p": "Choose the tour and the date, and send us the request on WhatsApp. We reply from our office with availability.",
        "pasos": [
            "Fill in the form and send the request on WhatsApp.",
            "We confirm your spot and time, and send you the payment options.",
            "You get your voucher and itinerary as a PDF, with the meeting point and what to bring.",
        ],
        "f_excursion": "Tour",
        "f_fecha": "Date",
        "f_idioma": "Language for documents",
        "f_adultos": "Adults",
        "f_menores": "Children",
        "f_hotel": "Hotel",
        "f_hotel_ph": "Hotel name and address…",
        "f_nombre": "Full name",
        "f_email": "Email",
        "f_opcional": "Optional.",
        "f_vuelo": "Arrival flight",
        "f_vuelo_ph": "e.g. AR 1890, 2:30 pm…",
        "f_vuelo_ayuda": "Optional, if you need a transfer.",
        "f_total_inicial": "2 adults",
        "f_enviar": "Prepare booking request",
        "practico_h2": "Before you go",
        "llevar_h3": "What to bring",
        "llevar": [
            "Warm layers and a waterproof or windproof jacket, even in summer.",
            "A hat and sunglasses.",
            "Comfortable shoes; for Laguna Esmeralda, hiking boots, water and food.",
            "Your ID and the voucher on your phone.",
        ],
        "encuentro_h3": "Meeting points",
        "encuentro": [
            ("Boat trips:", "Ushuaia Tourist Port (Av. Prefectura Naval Argentina), 30 minutes before departure."),
            ("Laguna Esmeralda:", "departure from our office, San Martín 929. On Sundays we pick you up at your hotel."),
            ("Lakes and National Park:", "we pick you up at your hotel; we confirm the time the day before."),
        ],
        "clima_h3": "Weather and seasons",
        "clima": [
            "The weather in Ushuaia changes fast: dress in layers even when it is sunny. The penguin colony trip runs from October to March; the other tours run all year.",
            "If a tour is rescheduled because of the weather, we let you know on WhatsApp.",
        ],
        "pie_logo_alt": "Auka Fin del Mundo, travel agency in Ushuaia",
        "pie_agencia": "Office",
        "pie_pais": "Tierra del Fuego, Argentina",
        "pie_contacto": "Contact",
    },
    "pt": {
        "title": "Auka Fin del Mundo · Passeios em Ushuaia",
        "description": "Passeios em Ushuaia com a Auka Fin del Mundo: Lagos 4x4 Off Road com almoço, navegações pelo Canal Beagle até a Ilha dos Lobos e a Pinguineira, Parque Nacional Terra do Fogo e traslados à Laguna Esmeralda.",
        "og_title": "Auka Fin del Mundo · Passeios em Ushuaia",
        "og_description": "Lagos 4x4, Canal Beagle, Pinguineira e Parque Nacional. Reserve pelo WhatsApp.",
        "og_locale": "pt_BR",
        "saltar": "Pular para o conteúdo",
        "marca_sub": "Fin del Mundo · Ushuaia",
        "nav_aria": "Principal",
        "nav_excursiones": "Passeios",
        "nav_practico": "Antes de sair",
        "nav_reservar": "Reservar",
        "idiomas_aria": "Idioma",
        "h1": "Passeios em Ushuaia, do Canal Beagle aos lagos da cordilheira",
        "hero_p": "Lagos 4x4 com almoço de cordeiro, navegações até a Ilha dos Lobos e a Pinguineira, e o Parque Nacional com motorista-guia local. Reserve pelo WhatsApp e receba seus vouchers e roteiro no celular.",
        "cta1": "Reservar passeio",
        "cta2": "Ver preços",
        "mapa_titulo": "Mapa esquemático do Canal Beagle com os passeios da Auka a partir de Ushuaia",
        "mapa_canal": "Canal Beagle",
        "mapa_navarino": "Ilha Navarino (Chile)",
        "mapa_cordillera": "Cordilheira Fueguina",
        "mapa_ayuda": "Toque em um ponto do mapa para ver o percurso.",
        "mapa_escala": "Mapa esquemático, fora de escala.",
        "garantias": [
            ("Vouchers pelo WhatsApp", "Receba voucher e roteiro em PDF, em português, espanhol ou inglês."),
            ("Buscamos você na hospedagem", "Nos Lagos 4x4 e no Parque Nacional, com motorista-guia local."),
            ("Remarcação por clima", "Se o clima obrigar a mudar um passeio, avisamos pelo WhatsApp."),
            ("Pague como preferir", "Mercado Pago, transferência, dinheiro, cartão na agência ou dólares."),
        ],
        "salidas_h2": "Passeios e preços",
        "salidas_intro": "Preços finais por adulto, em pesos argentinos (ARS). Tarifa para crianças: consulte. As navegações saem do Porto Turístico; nos outros passeios buscamos você na hospedagem.",
        "tabla_caption": "Passeios da Auka com duração, saída, temporada e preço por pessoa",
        "th": ["Passeio", "Duração", "Saída", "Temporada", "Por pessoa", "Ação"],
        "equipaje_h3": "Guarda-volumes na agência",
        "equipaje_p": "Para o dia de chegada ou de volta. Preço por mala, na San Martín 929.",
        "equipaje": [("Até 3 horas", "ARS 5.000"), ("Até 5 horas", "ARS 8.000"), ("Até 8 horas", "ARS 10.000")],
        "traslados_h3": "Traslados do aeroporto",
        "traslados_p": "Esperamos você no saguão de desembarque com uma placa com seu nome, e levamos você ao aeroporto no dia da volta. Privativo ou compartilhado: consulte o preço com o número do seu voo.",
        "nota": "Preços com impostos incluídos. A entrada do Parque Nacional é paga à parte. O valor em dólares é aproximado.",
        "reserva_h2": "Reserve seu passeio",
        "reserva_p": "Escolha o passeio e a data, e envie a solicitação pelo WhatsApp. Respondemos da agência com a disponibilidade.",
        "pasos": [
            "Preencha o formulário e envie a solicitação pelo WhatsApp.",
            "Confirmamos a vaga e o horário, e enviamos as formas de pagamento.",
            "Você recebe o voucher e o roteiro em PDF, com o ponto de encontro e o que levar.",
        ],
        "f_excursion": "Passeio",
        "f_fecha": "Data",
        "f_idioma": "Idioma dos documentos",
        "f_adultos": "Adultos",
        "f_menores": "Crianças",
        "f_hotel": "Hospedagem",
        "f_hotel_ph": "Hotel e endereço…",
        "f_nombre": "Nome completo",
        "f_email": "Email",
        "f_opcional": "Opcional.",
        "f_vuelo": "Voo de chegada",
        "f_vuelo_ph": "Ex.: AR 1890, 14:30…",
        "f_vuelo_ayuda": "Opcional, se quiser traslado.",
        "f_total_inicial": "2 adultos",
        "f_enviar": "Preparar solicitação de reserva",
        "practico_h2": "Antes de sair",
        "llevar_h3": "O que levar",
        "llevar": [
            "Agasalho em camadas e jaqueta impermeável ou corta-vento, também no verão.",
            "Gorro e óculos de sol.",
            "Calçado confortável; para a Laguna Esmeralda, bota de trilha, água e comida.",
            "Documento e o voucher no celular.",
        ],
        "encuentro_h3": "Pontos de encontro",
        "encuentro": [
            ("Navegações:", "Porto Turístico de Ushuaia (Av. Prefectura Naval Argentina), 30 minutos antes da saída."),
            ("Laguna Esmeralda:", "saída da agência, San Martín 929. Aos domingos buscamos você na hospedagem."),
            ("Lagos e Parque:", "buscamos você na hospedagem; confirmamos o horário no dia anterior."),
        ],
        "clima_h3": "Clima e temporadas",
        "clima": [
            "O clima em Ushuaia muda rápido: vista-se em camadas mesmo com sol. A Pinguineira opera de outubro a março; os outros passeios, o ano todo.",
            "Se um passeio for remarcado por causa do clima, avisamos pelo WhatsApp.",
        ],
        "pie_logo_alt": "Auka Fin del Mundo, agência de turismo em Ushuaia",
        "pie_agencia": "Agência",
        "pie_pais": "Terra do Fogo, Argentina",
        "pie_contacto": "Contato",
    },
}

# Fotos de Wikimedia Commons: (lugar por idioma, autor, licencia, url de la licencia, página del original)
LICENCIAS = {
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/",
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
}
CREDITOS = [
    ({"es": "Lago Escondido", "en": "Lake Escondido", "pt": "Lago Escondido"}, "Hiroki Ogawa", "CC BY 3.0", "https://commons.wikimedia.org/wiki/File:Paso_Garibaldi_Lago_Escondido_Argentina_-_panoramio.jpg"),
    ({"es": "Lobos marinos", "en": "Sea lions", "pt": "Lobos-marinhos"}, "NTNU Vitenskapsmuseet", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:Sea_lions_and_cormorants_(8577730358).jpg"),
    ({"es": "Pingüinos en Isla Martillo", "en": "Penguins on Martillo Island", "pt": "Pinguins na Ilha Martillo"}, "Liam Quinn", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Magellanic_Penguins_(5540800197).jpg"),
    ({"es": "Bahía Lapataia", "en": "Lapataia Bay", "pt": "Baía Lapataia"}, "Sebastian Werner", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:Lapataia_Bay.jpg"),
    ({"es": "Laguna Esmeralda", "en": "Laguna Esmeralda", "pt": "Laguna Esmeralda"}, "Eugeniabaccaro", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Laguna_Esmeralda_en_oto%C3%B1o.JPG"),
    ({"es": "Ushuaia", "en": "Ushuaia", "pt": "Ushuaia"}, "W. Bulach", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:.00_2500_Ushuaia_-_Argentinien.jpg"),
]
CREDITOS_TXT = {
    "es": ("Fotos", "por", "Fotos de Wikimedia Commons, recortadas y redimensionadas."),
    "en": ("Photos", "by", "Photos from Wikimedia Commons, cropped and resized."),
    "pt": ("Fotos", "por", "Fotos do Wikimedia Commons, recortadas e redimensionadas."),
}

IDIOMA_DOCS = {"es": "Español", "en": "English", "pt": "Português"}
ETIQUETA_IDIOMA = {"es": "ES", "en": "EN", "pt": "PT"}
NOMBRE_IDIOMA = {"es": "Español", "en": "English", "pt": "Português"}


def pagina(lang: str) -> str:
    t = {k: (escape(v) if isinstance(v, str) else v) for k, v in T[lang].items()}
    pre = "" if lang == "es" else "../"
    url = BASE_URL + IDIOMAS[lang]
    alternos = "\n".join(
        f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{BASE_URL + p}">' for l, p in IDIOMAS.items()
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{BASE_URL}">'
    def enlace(l: str) -> str:
        # Enlaces al archivo exacto: funcionan en GitHub Pages y en la vista previa privada
        if l == lang:
            return "index.html"
        return ("" if lang == "es" else "../") + IDIOMAS[l] + "index.html"

    selector = "".join(
        f'<a href="{enlace(l)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}"'
        + (' aria-current="page"' if l == lang else "")
        + f'>{ETIQUETA_IDIOMA[l]}<span class="visualmente-oculto"> {NOMBRE_IDIOMA[l]}</span></a>'
        for l, p in IDIOMAS.items()
    )
    # El español queda primero en el selector de idioma de los documentos, salvo en las otras versiones
    orden_docs = [lang] + [l for l in IDIOMA_DOCS if l != lang]
    opciones_docs = "\n".join(f'              <option value="{IDIOMA_DOCS[l]}">{IDIOMA_DOCS[l]}</option>' for l in orden_docs)
    garantias = "\n".join(f"      <li><strong>{escape(a)}</strong>{escape(b)}</li>" for a, b in T[lang]["garantias"])
    th = T[lang]["th"]
    equipaje = "\n".join(f"            <li><span>{escape(a)}</span><b>{escape(b)}</b></li>" for a, b in T[lang]["equipaje"])
    pasos = "\n".join(f"          <li>{escape(p)}</li>" for p in T[lang]["pasos"])
    llevar = "\n".join(f"            <li>{escape(p)}</li>" for p in T[lang]["llevar"])
    encuentro = "\n".join(f"          <p><strong>{escape(a)}</strong> {escape(b)}</p>" for a, b in T[lang]["encuentro"])
    clima = "\n".join(f"          <p>{escape(p)}</p>" for p in T[lang]["clima"])
    titulo_cred, por, nota_cred = CREDITOS_TXT[lang]
    creditos = "; ".join(
        f'<a href="{pagina_url}" rel="noopener">{escape(lugar[lang])}</a> {por} {escape(autor)} '
        f'(<a href="{LICENCIAS[lic]}" rel="noopener license">{lic}</a>)'
        for lugar, autor, lic, pagina_url in CREDITOS
    )

    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="claude:search" content="Landing de una agencia de turismo de Ushuaia con excursiones por el Canal Beagle, lagos y Parque Nacional. Tiene un mapa esquemático interactivo, un tablero de excursiones con fotos y precios, y un formulario que arma la reserva para WhatsApp. Disponible en español, inglés y portugués.">
<meta name="description" content="{t['description']}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#07294C">
<link rel="canonical" href="{url}">
{alternos}
<meta property="og:title" content="{t['og_title']}">
<meta property="og:description" content="{t['og_description']}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{t['og_locale']}">
<meta property="og:image" content="{BASE_URL}logo-320.webp">
<link rel="icon" type="image/png" href="{pre}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}auka.css">
</head>
<body>
<a class="saltar" href="#principal">{t['saltar']}</a>

<header class="cabecera">
  <div class="ancho">
    <a class="marca" href="index.html" translate="no">
      <img src="{pre}logo-160.webp" width="44" height="58" alt="">
      <span><b>AUKA</b><span>{t['marca_sub']}</span></span>
    </a>
    <nav aria-label="{t['nav_aria']}">
      <ul class="nav">
        <li class="seccion"><a href="#salidas">{t['nav_excursiones']}</a></li>
        <li class="seccion"><a href="#practico">{t['nav_practico']}</a></li>
        <li><div class="idiomas" role="group" aria-label="{t['idiomas_aria']}">{selector}</div></li>
        <li><a class="wa-nav" href="#reserva">{t['nav_reservar']}</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="principal">
  <section class="hero" aria-labelledby="titulo">
    <div class="ancho">
      <div class="hero-texto">
        <h1 id="titulo">{t['h1']}</h1>
        <p>{t['hero_p']}</p>
        <div class="acciones">
          <a class="boton" href="#reserva">{t['cta1']}</a>
          <a class="boton boton-secundario" href="#salidas">{t['cta2']}</a>
        </div>
      </div>

      <figure class="mapa">
        <div class="mapa-lienzo" id="mapa">
          <svg viewBox="0 0 1000 600" role="img" aria-labelledby="mapa-titulo">
            <title id="mapa-titulo">{t['mapa_titulo']}</title>
            <path class="tierra" d="M0 0H1000V300C940 318 880 330 820 322C760 314 720 300 660 304C600 308 560 296 520 290C480 284 455 278 430 282C400 286 370 300 330 300C280 300 240 316 190 318C130 320 70 330 0 340Z"/>
            <path class="curva" d="M0 250C120 240 220 230 330 240C420 248 470 232 560 240C680 250 800 262 1000 248"/>
            <path class="curva" d="M0 170C140 160 260 120 380 120C470 120 540 140 640 130C760 118 860 130 1000 110"/>
            <path class="curva" d="M120 90C220 60 320 50 420 60C520 70 600 40 720 36"/>
            <path class="bosque" d="M60 260C110 230 190 236 230 262C250 290 200 306 150 308C100 310 50 300 60 260Z"/>
            <path class="lago" d="M600 40C660 26 760 22 860 30C900 34 900 52 860 56C760 62 660 62 610 56C585 52 585 44 600 40Z"/>
            <path class="lago" d="M660 92C680 82 720 82 735 92C740 102 712 108 690 106C668 104 652 100 660 92Z"/>
            <path class="isla" d="M260 600C280 520 330 470 420 448C520 424 600 446 700 430C800 414 900 420 1000 404V600Z"/>
            <ellipse class="isla" cx="535" cy="352" rx="22" ry="9"/>
            <ellipse class="isla" cx="580" cy="364" rx="14" ry="6"/>
            <ellipse class="isla" cx="842" cy="370" rx="26" ry="10"/>
            <text class="agua-texto" x="560" y="404">{t['mapa_canal']}</text>
            <text class="tierra-texto" x="640" y="560">{t['mapa_navarino']}</text>
            <text class="tierra-texto" x="40" y="214">{t['mapa_cordillera']}</text>
            <g id="rutas">
              <path data-ruta="lobos" d="M430 290C470 320 500 340 530 342C560 344 586 352 600 360C570 380 520 372 480 350C455 336 440 314 430 290"/>
              <path data-ruta="pinguinos" d="M430 290C520 318 640 334 740 340C790 344 820 356 840 362"/>
              <path data-ruta="parque" d="M430 290C380 300 330 304 270 300C220 296 180 292 150 286"/>
              <path data-ruta="lagos" d="M430 290C470 240 520 200 590 170C640 148 680 110 710 74"/>
              <path data-ruta="esmeralda" d="M430 290C470 260 520 228 550 200C566 184 572 168 576 156"/>
            </g>
            <rect class="muelle" x="420" y="280" width="20" height="20" rx="3"/>
            <text x="368" y="270" style="font:700 17px Inter,sans-serif;fill:#07294C">Ushuaia</text>
          </svg>
        </div>
        <figcaption>
          <span class="mapa-detalle" id="mapa-detalle" aria-live="polite">{t['mapa_ayuda']}</span>
          <span>{t['mapa_escala']}</span>
        </figcaption>
      </figure>
    </div>
  </section>

  <div class="garantias-banda">
    <ul class="ancho garantias">
{garantias}
    </ul>
  </div>

  <section class="salidas" id="salidas" aria-labelledby="salidas-titulo">
    <div class="ancho">
      <h2 id="salidas-titulo">{t['salidas_h2']}</h2>
      <p class="intro">{t['salidas_intro']}</p>
      <table class="tablero">
        <caption class="visualmente-oculto">{t['tabla_caption']}</caption>
        <thead>
          <tr>
            <th scope="col">{escape(th[0])}</th>
            <th scope="col">{escape(th[1])}</th>
            <th scope="col">{escape(th[2])}</th>
            <th scope="col">{escape(th[3])}</th>
            <th scope="col">{escape(th[4])}</th>
            <th scope="col"><span class="visualmente-oculto">{escape(th[5])}</span></th>
          </tr>
        </thead>
        <tbody id="tablero-cuerpo"></tbody>
      </table>

      <div class="extras">
        <div>
          <h3>{t['equipaje_h3']}</h3>
          <p class="intro">{t['equipaje_p']}</p>
          <ul>
{equipaje}
          </ul>
        </div>
        <div>
          <h3>{t['traslados_h3']}</h3>
          <p class="intro">{t['traslados_p']}</p>
        </div>
      </div>
      <p class="nota">{t['nota']}</p>
    </div>
  </section>

  <section class="reserva" id="reserva" aria-labelledby="reserva-titulo">
    <div class="ancho">
      <div>
        <h2 id="reserva-titulo">{t['reserva_h2']}</h2>
        <p>{t['reserva_p']}</p>
        <ol class="pasos">
{pasos}
        </ol>
      </div>

      <form class="formulario" id="formulario" novalidate>
        <div class="campos">
          <div class="campo completo">
            <label for="excursion">{t['f_excursion']}</label>
            <select id="excursion" name="excursion" required aria-describedby="excursion-error"></select>
            <span class="error" id="excursion-error"></span>
          </div>
          <div class="campo">
            <label for="fecha">{t['f_fecha']}</label>
            <input id="fecha" name="fecha" type="date" required aria-describedby="fecha-error">
            <span class="error" id="fecha-error"></span>
          </div>
          <div class="campo">
            <label for="idioma">{t['f_idioma']}</label>
            <select id="idioma" name="idioma">
{opciones_docs}
            </select>
          </div>
          <div class="aviso" id="aviso-temporada" hidden></div>
          <div class="campo">
            <label for="adultos">{t['f_adultos']}</label>
            <input id="adultos" name="adultos" type="number" inputmode="numeric" min="1" max="20" value="2" required aria-describedby="adultos-error">
            <span class="error" id="adultos-error"></span>
          </div>
          <div class="campo">
            <label for="menores">{t['f_menores']}</label>
            <input id="menores" name="menores" type="number" inputmode="numeric" min="0" max="20" value="0">
          </div>
          <div class="campo completo">
            <label for="hotel">{t['f_hotel']}</label>
            <input id="hotel" name="hotel" type="text" autocomplete="off" placeholder="{t['f_hotel_ph']}">
          </div>
          <div class="campo completo">
            <label for="nombre">{t['f_nombre']}</label>
            <input id="nombre" name="nombre" type="text" autocomplete="name" required aria-describedby="nombre-error">
            <span class="error" id="nombre-error"></span>
          </div>
          <div class="campo">
            <label for="email">{t['f_email']}</label>
            <input id="email" name="email" type="email" autocomplete="email" spellcheck="false" aria-describedby="email-ayuda email-error">
            <span class="ayuda" id="email-ayuda">{t['f_opcional']}</span>
            <span class="error" id="email-error"></span>
          </div>
          <div class="campo">
            <label for="vuelo">{t['f_vuelo']}</label>
            <input id="vuelo" name="vuelo" type="text" autocomplete="off" placeholder="{t['f_vuelo_ph']}" aria-describedby="vuelo-ayuda">
            <span class="ayuda" id="vuelo-ayuda">{t['f_vuelo_ayuda']}</span>
          </div>
        </div>

        <div class="total" aria-live="polite">
          <span class="total-detalle" id="total-detalle">{t['f_total_inicial']}</span>
          <span><span class="total-cifra" id="total-cifra">$ 0</span><span class="total-usd" id="total-usd"></span></span>
        </div>
        <button class="boton" type="submit">{t['f_enviar']}</button>
        <div id="confirmacion" tabindex="-1"></div>
      </form>
    </div>
  </section>

  <section class="practico" id="practico" aria-labelledby="practico-titulo">
    <div class="ancho">
      <h2 id="practico-titulo">{t['practico_h2']}</h2>
      <div class="practico-grilla">
        <div>
          <h3>{t['llevar_h3']}</h3>
          <ul>
{llevar}
          </ul>
        </div>
        <div>
          <h3>{t['encuentro_h3']}</h3>
{encuentro}
        </div>
        <div>
          <h3>{t['clima_h3']}</h3>
{clima}
        </div>
      </div>
    </div>
  </section>
</main>

<footer class="pie">
  <div class="ancho">
    <img src="{pre}logo-320.webp" width="120" height="158" alt="{t['pie_logo_alt']}">
    <div>
      <h3>{t['pie_agencia']}</h3>
      <p><a href="https://www.google.com/maps/search/?api=1&amp;query=San%20Mart%C3%ADn%20929%2C%20Ushuaia" rel="noopener">San Martín 929, Ushuaia</a></p>
      <p>{t['pie_pais']}</p>
    </div>
    <div>
      <h3>{t['pie_contacto']}</h3>
      <p>WhatsApp <a href="https://wa.me/5492901469111" rel="noopener">+54 2901 469111</a></p>
      <p><a href="mailto:findelmundo@gmail.com">findelmundo@gmail.com</a></p>
      <p>Instagram <a href="https://www.instagram.com/auka_findelmundo/" rel="noopener" translate="no">@auka_findelmundo</a></p>
    </div>
    <div class="creditos">
      <p><strong>{titulo_cred}:</strong> {creditos}.</p>
      <p>{nota_cred}</p>
    </div>
  </div>
</footer>

<script src="{pre}auka.js"></script>
</body>
</html>
"""


if __name__ == "__main__":
    for lang, sub in IDIOMAS.items():
        destino = RAIZ / sub / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(lang), encoding="utf-8")
        print("Escrito", destino.relative_to(RAIZ.parent.parent))
