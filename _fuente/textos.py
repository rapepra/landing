"""Textos de la portada (preguntas), datos del fundador y páginas legales."""

# Pon aquí tu foto (por ejemplo "assets/javier.jpg", cuadrada, ~600 px) y tu nombre completo.
FUNDADOR = {"nombre": "Javier", "completo": "Javier Merlín Benito", "linkedin": "https://www.linkedin.com/in/javiermerlinbenito/", "foto": ""}
DESDE, PROFESIONALES = "2025", "más de 100"

# Datos del titular de la web (obligatorios por la LSSI). Sustituye los PENDIENTE y vuelve a generar.
TITULAR = {
    "nombre": "PENDIENTE: nombre y apellidos o razón social",
    "nif": "PENDIENTE: NIF/CIF",
    "domicilio": "PENDIENTE: dirección completa, 48260 Ermua (Bizkaia)",
    "email": "asistente@presupuesta.net",
    "email_privacidad": "privacidad@presupuesta.net",
    "telefono": "+34 623 81 09 68",
}

# Perfiles públicos de Presupuesta (LinkedIn, Instagram, YouTube, ficha de Google, Capterra…).
# Pon las URL completas y vuelve a generar: van al schema (sameAs) y ayudan a que Google y las IAs
# reconozcan la marca como una entidad. Ejemplo: ["https://www.linkedin.com/company/presupuesta"]
REDES: list[str] = [
    "https://www.instagram.com/presupuesta.app/",
    "https://www.facebook.com/presupuesta.app",
    "https://www.tiktok.com/@presupuesta.app1",
    "https://www.google.com/maps?cid=11402745401333784484",  # ficha de Google
]

# Reseñas reales del perfil de Google de Presupuesta, copiadas tal cual. Lista vacía = la sección no aparece.
# No se marcan con datos estructurados: Google no permite marcar reseñas que vienen de otra web (su ficha).
RESENAS_GOOGLE = {
    "url": "https://www.google.com/maps?cid=11402745401333784484",  # ficha de Google de Presupuesta
    "nota": "",     # nota media tal cual la muestra Google, p. ej. "5,0". Vacía = no se enseña
    "total": 0,     # número total de reseñas de la ficha
    "resenas": [
        {"autor": "alex dediu", "estrellas": 5, "fecha": "diciembre de 2026", "texto": "Llevo tiempo usando Presupuesta para gestionar clientes y elaborar presupuestos de construcción y la experiencia está siendo muy positiva. Resulta práctica, clara y ayuda a tenerlo todo bien organizado."},
        {"autor": "Dennis Lp", "estrellas": 5, "fecha": "diciembre de 2026", "texto": "Excelente para la gestión de clientes y realización de presupuestos de obras, muy recomendable"},
        {"autor": "Marcos DG", "estrellas": 5, "fecha": "diciembre de 2026", "texto": "muy profesionales y me han ayudado a gestionar clientes y presupuestos 10/10"},
    ],
}

# Anuncios y medición. Se cargan SOLO si el visitante acepta las cookies (modo de consentimiento básico).
# google_tag: uno o varios ID separados por espacios, p. ej. "G-XXXXXXX AW-123456789".
# conversion_*: etiqueta de conversión de Google Ads ("AW-123456789/AbCdEf"); vacío = no se envía.
MEDICION = {
    "google_tag": "",
    "conversion_registro": "",
    "conversion_whatsapp": "",
}
CON_ANUNCIOS = bool(MEDICION["google_tag"].strip())


def _dato(valor: str) -> str:
    return f'<span class="pendiente">{valor}</span>' if valor.startswith("PENDIENTE") else valor


T = {k: _dato(v) for k, v in TITULAR.items()}

if CON_ANUNCIOS:
    _COOKIES_INTRO = ('<p>Si lo aceptas, usamos <strong>Microsoft Clarity</strong> para ver de forma agregada cómo se navega y mejorar los textos, '
                      'y las herramientas de <strong>Google</strong> (Analytics y Ads) para medir qué anuncios traen visitas y registros. '
                      'Si las rechazas, no se carga ninguna.')
    _COOKIES_GOOGLE = '\n  <tr><td>_ga, _ga_*, _gcl_au, _gcl_aw</td><td>Google</td><td>Medición de visitas y de la eficacia de los anuncios</td><td>De 90 días a 2 años</td></tr>'
    _PROVEEDOR_GOOGLE = '\n  <li><strong>Google</strong> (Analytics y Ads): medición de visitas y anuncios, solo si lo aceptas.</li>'
else:
    _COOKIES_INTRO = ('<p>Esta web solo usa, si lo aceptas, <strong>Microsoft Clarity</strong> '
                      'para ver de forma agregada cómo se navega (clics, desplazamiento) y mejorar los textos.')
    _COOKIES_GOOGLE = ""
    _PROVEEDOR_GOOGLE = ""

PREGUNTAS_INICIO = [
    ("¿Qué es Presupuesta?",
     "Presupuesta es una herramienta web española para hacer presupuestos de obra y reformas con inteligencia artificial. Se usa desde el navegador del móvil o del ordenador, sin instalar nada: dictas el trabajo y Presupuesta lo desglosa en capítulos y partidas con precios ajustados a la provincia de la obra; lo repasas y envías al cliente un PDF con tu logo, NIF, IBAN e IVA. Está pensada para autónomos y pymes de reformas e instalaciones. Estamos preparando también la app para móvil."),
    ("¿Tengo que poner la tarjeta para probarlo?",
     "Sí, te pedimos la tarjeta al registrarte, pero puedes cancelar cuando quieras. Tienes 14 días gratis con todas las funciones y no hay permanencia: te das de baja desde «Mi suscripción» en un momento. El pago se gestiona con Stripe y nunca vemos tu tarjeta."),
    ("¿Cuánto cuesta Presupuesta?",
     "Si te das de alta hasta el 31 de enero de 2027: 14,90 € + IVA al mes los 12 primeros meses (después, 24,90 € + IVA al mes), o 164 € + IVA el primer año del plan anual (después, 249 € + IVA al año). Incluye todas las funciones y presupuestos con IA ilimitados (uso normal), sin permanencia. Antes tienes 14 días de prueba gratis. Para empresas con más volumen o varias personas hay un plan a medida."),
    ("¿Para qué oficios sirve?",
     "Para autónomos y pymes de reformas e instalaciones: reformas integrales, albañilería, fontanería, electricidad, pintura, cocinas, baños y locales. Sirve para cualquier trabajo que se presupueste por partidas con medidas y precios."),
    ("¿En qué se diferencia de Excel o de un programa de mediciones?",
     "Con Excel o una plantilla escribes cada partida y cada precio a mano. Los programas de mediciones y presupuestos (como Presto o Arquímedes) son muy completos, pero están pensados para técnicos y proyectos, y se usan en el ordenador. Presupuesta está hecha para el profesional que presupuesta en la obra: lo dices en voz alta desde el móvil y en un minuto tienes las partidas, los precios de tu zona y el PDF listo para enviar."),
    ("¿De dónde salen los precios? ¿Son fiables?",
     "La IA parte de precios medios de mercado en España, sin IVA, y Presupuesta los ajusta a la provincia de cada obra. Cuando cambias un precio, lo aprende y lo usa en los siguientes presupuestos; también puedes subir tus presupuestos antiguos en PDF para cargar tus tarifas. Son una base orientativa: el precio final lo decides tú."),
    ("¿Funciona en el móvil? ¿Hay que instalar algo?",
     "Funciona en el navegador del móvil (iPhone y Android), de la tablet y del ordenador, sin instalar nada. El dictado por voz está pensado para usarlo en la obra."),
    ("¿Se puede traducir un presupuesto a otro idioma automáticamente?",
     "Sí. Con el presupuesto terminado, pulsas el botón de traducir, eliges el idioma y la IA lo traduce. Hay 12: catalán, valenciano, gallego, euskera, inglés, alemán, francés, italiano, portugués, neerlandés, polaco y rumano. Se traducen el PDF y el mensaje de WhatsApp; los precios y las cantidades no cambian. Tú sigues trabajando en español y puedes corregir la traducción antes de enviarla."),
    ("¿Qué IVA puedo poner?",
     "21 %, 10 % (reformas de vivienda que cumplan los requisitos), 7 % de IGIC en Canarias o 0 %. Presupuesta lo desglosa en el PDF."),
    ("¿Me dais factura de la suscripción? ¿Cómo me doy de baja?",
     "Sí: el pago se hace con Stripe, que emite la factura de tu suscripción con IVA y te deja poner tu NIF o CIF. Te das de baja cuando quieras desde «Mi suscripción», sin permanencia; sigues teniendo acceso hasta el final del periodo pagado."),
    ("¿Cuál es la mejor app para hacer presupuestos de obra desde el móvil?",
     "Depende de lo que necesites. Presupuesta está hecha para autónomos y pymes de reformas e instalaciones que quieren presupuestar en la obra: dictas el trabajo y en un minuto tienes las partidas, con precios ajustados a la provincia y un PDF con tu logo para enviar por WhatsApp. También lo traduce a 12 idiomas y te prepara la factura. Se usa desde el navegador, sin instalar nada. Si trabajas con mediciones de proyecto y certificaciones, te encaja mejor un programa como Presto o Arquímedes."),
    ("¿Cuánto se tarda en hacer un presupuesto con Presupuesta?",
     "Alrededor de un minuto desde que terminas de dictar hasta que tienes las partidas y los precios. Después lo repasas, cambias lo que quieras y descargas el PDF. El primer día tardas un poco más porque rellenas tus datos (logo, NIF, IBAN); a partir de ahí, el presupuesto sale en la misma visita a la obra, antes de que el cliente llame a otro."),
    ("¿Hay una alternativa a Presto o Arquímedes para un autónomo?",
     "Sí, si lo tuyo son reformas e instalaciones. Presto y Arquímedes son herramientas muy completas para técnicos y proyectos con mediciones y certificaciones. Presupuesta hace otra cosa: el presupuesto por partidas, con precios de tu zona, desde el móvil y en minutos, por 14,90 € + IVA al mes en oferta."),
    ("¿Presupuesta o un programa de facturación como Holded o Quipu?",
     "Se complementan. Los programas de facturación sirven para emitir facturas y llevar la contabilidad. Presupuesta se centra en hacer el presupuesto bien y rápido: la IA te propone las partidas y los precios de tu provincia y aprende lo que cobras. Cuando el cliente acepta, te deja la factura preparada en borrador para que la emita tu gestoría o tu programa."),
    ("¿Presupuesta hace facturas?",
     "Te las deja preparadas. Desde un presupuesto aceptado sacas en un clic el borrador de la factura: del presupuesto entero, de un cobro a cuenta o la final, con lo ya facturado descontado. Lleva el IVA y, si te toca, la retención de IRPF. Lo mandas por email a tu gestoría, uno a uno o el trimestre completo con un resumen en Excel. Es un borrador: la factura oficial, con su número definitivo, la emite tu gestoría o tu programa de facturación."),
    ("¿Le afecta Verifactu a Presupuesta?",
     "Verifactu afecta al programa con el que se emiten las facturas, no a los presupuestos ni a los borradores. Presupuesta no emite facturas oficiales ni las envía a Hacienda. Según el Real Decreto-ley 43/2026, el plazo para adaptar los programas de facturación pasa al 6 de octubre de 2028. En el País Vasco y Navarra hay normas propias, como TicketBAI."),
    ("¿Puedo usar mis propias partidas y mis precios?",
     "Sí. En «Mis precios» guardas lo que cobras por cada partida, y cada vez que corriges un precio en un presupuesto, Presupuesta lo aprende y lo usa en los siguientes. También puedes subir tus presupuestos antiguos en PDF y Presupuesta carga tus tarifas de ellos. Así los presupuestos salen con tus precios, no con unos genéricos."),
    ("¿Cómo acepta el cliente el presupuesto?",
     "Le envías el PDF por WhatsApp o por email, que es como se trabaja en el sector y el cliente no tiene que registrarse en nada. Cuando te dice que sí, lo marcas como aceptado y Presupuesta te lleva la cuenta de lo cobrado y lo pendiente. De un vistazo sabes qué presupuestos están pendientes, cuáles se han aceptado y cuánto te deben."),
    ("¿Pueden usarlo varias personas de mi empresa?",
     "Cada cuenta es de un profesional, con sus clientes y presupuestos. Si sois varias personas o hacéis mucho volumen, hay un plan a medida para empresas: escríbenos por WhatsApp al 623 81 09 68 y lo preparamos según cómo trabajáis."),
    ("¿Hay versión gratis?",
     "Tienes 14 días de prueba gratis con todas las funciones, sin límites recortados, para hacer presupuestos reales de tus obras. Después cuesta 14,90 € + IVA al mes el primer año, para altas hasta el 31/01/2027 (luego, 24,90 €), menos de lo que cobras por una hora de trabajo, y sin permanencia."),
    ("¿Qué pasa con mis presupuestos si me doy de baja?",
     "Mientras tengas la cuenta puedes descargar el PDF de cualquier presupuesto cuando quieras, y al darte de baja sigues teniendo acceso hasta el final del periodo pagado, así que te da tiempo a guardarlos todos. Si necesitas ayuda para hacerlo, escríbenos y te echamos una mano."),
    ("¿Mis datos están seguros?",
     "Cada profesional solo ve sus propios clientes y presupuestos, los pagos los gestiona Stripe (nunca vemos tu tarjeta) y no vendemos tus datos a nadie. Lo tienes explicado en la política de privacidad."),
    ("¿Qué opinan los clientes de Presupuesta?",
     "Las reseñas que publicamos son de clientes en Google, con 5 estrellas y copiadas tal cual. Destacan que resulta práctica y clara y que ayuda a tener organizados los clientes y los presupuestos de obra. Puedes leerlas en la página de opiniones y comprobarlas en nuestra ficha de Google."),
    ("¿Y si tengo una duda o necesito ayuda?",
     "Puedes empezar solo, sin hablar con nadie: te registras, rellenas tus datos y dictas tu primer presupuesto. Si te surge una duda, escríbenos por WhatsApp al 623 81 09 68, con atención las 24 horas, o a asistente@presupuesta.net. Te contesta una persona."),
]

LEGAL = {
    "sobre": {
        "archivo": "sobre-nosotros.html",
        "title": "Sobre nosotros",
        "h1": "Sobre nosotros",
        "description": "Quién hace Presupuesta, la herramienta web de presupuestos de obra con IA hecha en Ermua (Bizkaia) para autónomos y pymes de reformas.",
        "cuerpo": f"""
<p>Presupuesta es una herramienta web para hacer presupuestos de obra y reformas con inteligencia artificial, pensada para autónomos y pymes de reformas e instalaciones en España.</p>
<h2>Quién hay detrás</h2>
<p>Soy {FUNDADOR['nombre']} (<a href="{FUNDADOR['linkedin']}" target="_blank" rel="noopener me">{FUNDADOR['completo']} en LinkedIn</a>). Desde Ermua (Bizkaia) hago webs para empresas de reformas con <a href="https://estudios.presupuesta.net">Presupuesta Estudios</a>, y veía siempre lo mismo: presupuestos que salían tarde o no salían. Presupuesta es la herramienta que me habría gustado darles: dictas el trabajo en la obra y en un minuto tienes el presupuesto en PDF, listo para enviar.</p>
<h2>Presupuesta en cifras</h2>
<p>Presupuesta existe desde {DESDE} y ya ha ayudado a {PROFESIONALES} profesionales a hacer sus presupuestos.</p>
<h2>Cómo trabajamos</h2>
<ul>
  <li>Atención por WhatsApp las 24 horas con una persona, no con un bot.</li>
  <li>Sin permanencia: te das de baja cuando quieras.</li>
  <li>Tus datos son tuyos: no los vendemos y los pagos los gestiona Stripe.</li>
</ul>
<p>¿Quieres hablar con nosotros? Mira la página de <a href="/contacto.html">contacto</a>.</p>
""",
    },
    "contacto": {
        "archivo": "contacto.html",
        "title": "Contacto",
        "h1": "Contacto",
        "description": "Contacta con Presupuesta por WhatsApp (atención 24 h), teléfono o email. Te responde una persona.",
        "cuerpo": f"""
<p>¿Tienes una duda sobre Presupuesta, quieres una demo o necesitas ayuda con tu cuenta? Escríbenos y te responde una persona.</p>
<ul>
  <li><strong>WhatsApp, atención 24 h:</strong> <a href="https://wa.me/34623810968" target="_blank" rel="noopener" data-evento="whatsapp">{TITULAR['telefono']}</a></li>
  <li><strong>Teléfono:</strong> <a href="tel:+34623810968">{TITULAR['telefono']}</a></li>
  <li><strong>Email:</strong> <a href="mailto:{TITULAR['email']}">{TITULAR['email']}</a></li>
  <li><strong>Privacidad y datos:</strong> <a href="mailto:{TITULAR['email_privacidad']}">{TITULAR['email_privacidad']}</a></li>
  <li><strong>Dónde estamos:</strong> Ermua (Bizkaia), España</li>
  <li><strong>Reseñas:</strong> <a href="{RESENAS_GOOGLE['url']}" target="_blank" rel="noopener">ficha de Presupuesta en Google</a></li>
</ul>
<p>Si eres una empresa con más volumen o varias personas, cuéntanos tu caso por WhatsApp y te preparamos una propuesta a medida.</p>
""",
    },
    "aviso": {
        "archivo": "aviso-legal.html",
        "title": "Aviso legal",
        "h1": "Aviso legal",
        "description": "Datos identificativos del titular de presupuesta.net y condiciones de uso de la web.",
        "cuerpo": f"""
<h2>1. Titular de la web</h2>
<p>En cumplimiento de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), estos son los datos del titular de presupuesta.net y de la aplicación panel.presupuesta.net:</p>
<ul>
  <li><strong>Titular:</strong> {T['nombre']}</li>
  <li><strong>NIF:</strong> {T['nif']}</li>
  <li><strong>Domicilio:</strong> {T['domicilio']}</li>
  <li><strong>Email:</strong> <a href="mailto:{TITULAR['email']}">{TITULAR['email']}</a></li>
  <li><strong>Teléfono y WhatsApp:</strong> {TITULAR['telefono']}</li>
</ul>
<p>Presupuesta es una marca comercial vinculada a Presupuesta Estudios (estudios.presupuesta.net).</p>

<h2>2. Objeto</h2>
<p>Esta web informa sobre Presupuesta, una aplicación para hacer presupuestos de obra con inteligencia artificial, y permite acceder a su registro. El uso de la aplicación se rige además por las <a href="condiciones.html">condiciones de uso</a>.</p>

<h2>3. Uso de la web</h2>
<p>Te comprometes a usar la web de forma lícita y a no dañar sus sistemas ni los de terceros. Los contenidos (textos, diseño, código, logotipos y ejemplos) son de Presupuesta o de sus autores y no se pueden reproducir con fines comerciales sin permiso.</p>

<h2>4. Ejemplos y precios orientativos</h2>
<p>Los presupuestos de ejemplo usan empresas, clientes, NIF e IBAN ficticios. Los precios que propone la aplicación son estimaciones de referencia: el profesional debe revisarlos y es responsable del presupuesto que envía a su cliente.</p>

<h2>5. Responsabilidad</h2>
<p>Ponemos los medios razonables para que la web funcione y su información sea correcta, pero no podemos garantizar la ausencia total de errores o interrupciones. No nos hacemos responsables de los contenidos de webs de terceros enlazadas.</p>

<h2>6. Legislación aplicable</h2>
<p>Se aplica la legislación española. Para cualquier conflicto, las partes se someten a los juzgados y tribunales que correspondan según la ley; si eres consumidor, los de tu domicilio.</p>
""",
    },
    "privacidad": {
        "archivo": "politica-privacidad.html",
        "title": "Política de privacidad y cookies",
        "h1": "Privacidad y cookies",
        "description": "Cómo trata Presupuesta tus datos personales en la web y en la aplicación, con qué proveedores, durante cuánto tiempo y cómo ejercer tus derechos.",
        "cuerpo": f"""
<p>Te explicamos de forma clara qué datos tratamos, para qué y con quién, según el Reglamento General de Protección de Datos (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).</p>

<h2>1. Responsable</h2>
<p>{T['nombre']} · NIF {T['nif']} · {T['domicilio']} · <a href="mailto:{TITULAR['email_privacidad']}">{TITULAR['email_privacidad']}</a></p>

<h2>2. Qué datos tratamos y para qué</h2>
<table>
  <tr><th>Cuándo</th><th>Datos</th><th>Para qué</th><th>Base legal</th></tr>
  <tr><td>Te registras y usas Presupuesta</td><td>Nombre, email, contraseña (cifrada), datos de tu negocio (NIF, dirección, logo, IBAN, condiciones) y lo que introduces: clientes, obras, presupuestos, precios y cobros</td><td>Prestarte el servicio</td><td>Contrato</td></tr>
  <tr><td>Dictas o generas un presupuesto</td><td>El audio y el texto del trabajo; si lo traduces, los textos del presupuesto</td><td>Pasar el audio a texto, generar las partidas y traducirlas</td><td>Contrato</td></tr>
  <tr><td>Te suscribes</td><td>Datos de facturación (la tarjeta la gestiona Stripe; nunca la vemos)</td><td>Cobrar la suscripción y emitir facturas</td><td>Contrato y obligación legal</td></tr>
  <tr><td>Nos escribes</td><td>Lo que nos cuentes por WhatsApp o email</td><td>Responderte</td><td>Interés legítimo</td></tr>
  <tr><td>Visitas la web o usas la aplicación y aceptas la analítica</td><td>Datos de navegación (ver cookies)</td><td>Entender cómo se usan la web y la aplicación y mejorarlas</td><td>Consentimiento</td></tr>
  <tr><td>Creas tu cuenta y aceptas la medición de anuncios</td><td>Que has visto el registro y que has creado la cuenta, con los datos técnicos de tu navegador, tu IP y los identificadores de Meta. No enviamos tu nombre, email ni teléfono</td><td>Saber qué anuncios de Facebook e Instagram funcionan y mostrarlos mejor</td><td>Consentimiento</td></tr>
</table>
<p>Los datos de tus clientes que metes en la aplicación son tuyos: los tratamos solo por cuenta tuya y para darte el servicio (actuamos como encargado del tratamiento).</p>

<h2>3. Proveedores que nos ayudan</h2>
<ul>
  <li><strong>Supabase</strong>: base de datos, cuentas y almacenamiento de archivos.</li>
  <li><strong>Vercel</strong>: alojamiento de la aplicación.</li>
  <li><strong>Hostinger</strong>: alojamiento de esta web.</li>
  <li><strong>Anthropic</strong>: IA que genera, edita y traduce las partidas a partir de tu descripción.</li>
  <li><strong>OpenAI</strong>: transcripción del audio del dictado.</li>
  <li><strong>Stripe</strong>: cobros y facturas de la suscripción.</li>
  <li><strong>Resend</strong>: envío de los correos de la aplicación, como los avisos y los borradores que mandas a tu gestoría.</li>
  <li><strong>Microsoft Clarity</strong>: medición del uso de la web y de la aplicación, solo si lo aceptas.</li>{_PROVEEDOR_GOOGLE}
  <li><strong>Meta Platforms Ireland</strong>: medición de nuestros anuncios en Facebook e Instagram, solo si lo aceptas. Meta también usa esos datos por su cuenta, según su propia <a href="https://www.facebook.com/privacy/policy" rel="noopener" target="_blank">política de privacidad</a>.</li>
</ul>
<p>Algunos están fuera del Espacio Económico Europeo (principalmente en EE. UU.). Las transferencias se amparan en el Marco de Privacidad de Datos UE-EE. UU. o en cláusulas contractuales tipo de la Comisión Europea. No vendemos tus datos. Los datos de tus clientes y tus presupuestos nunca se usan para publicidad. Solo si lo aceptas, usamos el píxel de Meta para medir nuestros anuncios.</p>

<h2>4. Cuánto tiempo los guardamos</h2>
<p>Mientras tengas la cuenta. Si la borras, eliminamos tus datos salvo los que la ley nos obligue a conservar (por ejemplo, las facturas, durante los plazos fiscales). Los mensajes de contacto, el tiempo necesario para atenderte.</p>

<h2>5. Tus derechos</h2>
<p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad de tus datos, y retirar tu consentimiento, escribiendo a <a href="mailto:{TITULAR['email_privacidad']}">{TITULAR['email_privacidad']}</a>. Si crees que no lo hemos hecho bien, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>

<h2 id="cookies">6. Cookies</h2>
{_COOKIES_INTRO} Guardamos tu elección en tu navegador. Puedes cambiarla en cualquier momento en <a href="#" data-abrir-cookies>Configurar cookies</a>.</p>
<table>
  <tr><th>Cookie</th><th>Proveedor</th><th>Finalidad</th><th>Duración</th></tr>
  <tr><td>_clck, _clsk, CLID, MUID</td><td>Microsoft Clarity</td><td>Medición y análisis del uso de la web y de la aplicación</td><td>De 1 día a 1 año</td></tr>{_COOKIES_GOOGLE}
  <tr><td>_fbp, _fbc</td><td>Meta</td><td>Medir qué anuncios traen registros (solo en la aplicación)</td><td>90 días</td></tr>
  <tr><td>pp_analitica, pp_publicidad</td><td>Presupuesta</td><td>Recordar lo que has elegido en la aplicación</td><td>1 año</td></tr>
  <tr><td>pp_alta_contada</td><td>Presupuesta</td><td>No contar dos veces la misma cuenta (solo si aceptas la medición de anuncios)</td><td>1 día</td></tr>
</table>
<p>La aplicación (panel.presupuesta.net) usa las cookies técnicas necesarias para mantener tu sesión iniciada y recordar tus preferencias. Además, solo si lo aceptas, Microsoft Clarity para mejorar la aplicación y, al crear la cuenta, el píxel de Meta para medir anuncios. Son dos permisos separados y puedes cambiarlos en «Mi perfil».</p>
""",
    },
    "condiciones": {
        "archivo": "condiciones.html",
        "title": "Condiciones de uso de Presupuesta",
        "h1": "Condiciones de uso",
        "description": "Condiciones de uso y contratación de Presupuesta: prueba gratis, precio, pago, baja, uso de la IA y responsabilidades.",
        "cuerpo": f"""
<p>Estas condiciones regulan el uso de Presupuesta (panel.presupuesta.net), prestado por {T['nombre']} (NIF {T['nif']}). Al crear una cuenta las aceptas.</p>

<h2>1. El servicio</h2>
<p>Presupuesta es una aplicación web para profesionales y empresas que permite crear presupuestos de obra con ayuda de inteligencia artificial, guardarlos, editarlos, descargarlos en PDF y llevar el control de clientes, obras y cobros.</p>

<h2>2. Cuenta</h2>
<p>Necesitas una cuenta con un email válido. Eres responsable de guardar tu contraseña y de que los datos de tu negocio sean correctos. El servicio está dirigido a profesionales: al registrarte declaras que lo usas para tu actividad.</p>

<h2>3. Prueba gratis</h2>
<p>Al registrarte tienes 14 días de prueba con todas las funciones. Al terminar, si no te suscribes, se desactivan las funciones de IA (generar, editar con IA, dictar e importar PDF); tus datos y PDF siguen disponibles.</p>

<h2>4. Precio y pago</h2>
<ul>
  <li>Plan mensual: 24,90 € + IVA al mes; para las altas hasta el 31 de enero de 2027, 14,90 € + IVA al mes durante los 12 primeros meses. Plan anual: 249 € + IVA al año; para las altas hasta el 31 de enero de 2027, 164 € + IVA el primer año.</li>
  <li>El cobro es por adelantado al inicio de cada periodo, con tarjeta, a través de Stripe, que emite la factura.</li>
  <li>Los dos planes incluyen presupuestos con IA ilimitados dentro de un uso normal por parte de un profesional. Para evitar abusos hay topes técnicos altos; si alguna vez los alcanzas, escríbenos y lo revisamos.</li>
  <li>Si cambiamos el precio, te avisaremos con al menos 30 días de antelación y podrás darte de baja antes.</li>
</ul>

<h2>5. Baja</h2>
<p>No hay permanencia. Puedes darte de baja cuando quieras desde «Mi suscripción»; la baja tiene efecto al final del periodo ya pagado y no se devuelven periodos parciales. Puedes pedir que borremos tu cuenta y tus datos escribiendo a <a href="mailto:{TITULAR['email']}">{TITULAR['email']}</a>.</p>

<h2>6. Uso de la inteligencia artificial</h2>
<p>Las partidas, mediciones y precios que propone la IA son estimaciones orientativas y pueden contener errores. Debes revisarlos antes de enviar un presupuesto: tú eres el responsable de su contenido, de los precios y del IVA que aplicas.</p>

<h2>7. Tus datos y tus contenidos</h2>
<p>Lo que introduces es tuyo. Lo tratamos para darte el servicio, según la <a href="politica-privacidad.html">política de privacidad</a>. Puedes descargar tus presupuestos en PDF en cualquier momento.</p>

<h2>8. Disponibilidad y responsabilidad</h2>
<p>Trabajamos para que el servicio funcione siempre, pero puede haber interrupciones por mantenimiento o causas ajenas. En la medida en que lo permita la ley, nuestra responsabilidad se limita al importe pagado en los últimos 12 meses.</p>

<h2>9. Cambios y ley aplicable</h2>
<p>Podemos actualizar estas condiciones; si el cambio es importante, te avisaremos por email. Se aplica la ley española.</p>
""",
    },
}
