"""Genera la web en ./public.  Uso: python3 build.py"""
import html, pathlib, shutil, urllib.parse

SITIO = "Piso Pequeño"
AMAZON_TAG = ""   # tu ID de afiliado (termina en -21). Vacío = enlaces normales
TITULAR = "[TU NOMBRE Y APELLIDOS]"
CONTACTO = "[TU EMAIL DE CONTACTO]"

# slug: (título, resumen, cuerpo HTML, búsquedas en Amazon)
ARTICULOS = {
"almacenaje-bajo-la-cama": ("Almacenaje bajo la cama: qué medir antes de comprar",
"La cama suele esconder el hueco más grande sin usar del dormitorio.", """
<p>Antes de mirar cajas, mide. La mayoría de las compras fallidas se deben a unos pocos centímetros.</p>
<h2>Las tres medidas</h2>
<ul><li><b>Altura libre:</b> del suelo al punto más bajo del somier, no al borde. Resta 1 o 2 cm de margen.</li>
<li><b>Fondo útil:</b> fíjate en las patas centrales, que suelen impedir usar cajas muy largas.</li>
<li><b>Espacio para sacarlas:</b> si la pared está a 40 cm, una caja de 60 cm de fondo no saldrá por ese lado.</li></ul>
<h2>Qué tipo elegir</h2>
<table><tr><th>Tipo</th><th>Va bien para</th><th>Inconveniente</th></tr>
<tr><td>Bolsa de tela</td><td>Edredones y ropa de temporada</td><td>Se deforma al arrastrarla</td></tr>
<tr><td>Caja rígida con ruedas</td><td>Cosas que sacas a menudo</td><td>Las ruedas restan altura</td></tr>
<tr><td>Bolsa de vacío</td><td>Textiles voluminosos</td><td>No conviene para plumón durante meses</td></tr></table>
<p>Guarda todo limpio y seco, y etiqueta el lado que queda a la vista.</p>""",
["cajas bajo cama con ruedas", "bolsas almacenaje bajo cama"]),
"recibidor-estrecho": ("Cómo organizar un recibidor estrecho",
"Zapatos, llaves y abrigos sin bloquear el paso.", """
<p>En un pasillo estrecho manda el fondo del mueble. Intenta dejar al menos 80 cm libres para pasar.</p>
<h2>Orden de prioridad</h2>
<ol><li><b>Pared:</b> perchas y una balda pequeña para llaves no ocupan suelo.</li>
<li><b>Zapatero abatible:</b> los hay de poco fondo. Comprueba que tu talla cabe dentro.</li>
<li><b>Banco con hueco:</b> solo si el ancho lo permite.</li></ol>
<h2>Antes de taladrar</h2>
<p>Averigua si la pared es de ladrillo o de pladur, porque cada una necesita su taco. Los zapateros altos y estrechos deben anclarse para que no vuelquen.</p>
<p>Deja en la entrada solo el calzado de la temporada.</p>""",
["zapatero estrecho abatible", "perchero de pared con balda"]),
"cocina-pequena": ("Cocina pequeña: ganar sitio sin obras",
"Puertas, paredes y alturas desaprovechadas dentro de los armarios.", """
<p>Vacía un armario y mira cuánto aire queda encima de los platos. Ahí está el espacio.</p>
<h2>Soluciones por zona</h2>
<ul><li><b>Dentro del armario:</b> baldas elevadoras para no amontonar unos platos sobre otros.</li>
<li><b>Armarios hondos:</b> cestas o bandejas extraíbles para llegar al fondo.</li>
<li><b>Puertas:</b> organizadores para tapas. Comprueba que la puerta cierra sin chocar con las baldas.</li>
<li><b>Pared:</b> una barra con ganchos libera un cajón entero.</li></ul>
<h2>La regla de la encimera</h2>
<p>Deja fuera solo lo que usas a diario. No coloques textiles, madera ni botes de aceite junto a los fuegos.</p>""",
["baldas elevadoras armario cocina", "barra colgar utensilios cocina"]),
"armario-pequeno": ("Sacar partido a un armario pequeño",
"Perchas, alturas y rotación de temporada.", """
<p>Primero saca todo y aparta lo que no te has puesto en un año. Organizar ropa que sobra no crea espacio.</p>
<h2>Después</h2>
<ul><li><b>Perchas finas e iguales:</b> ocupan menos barra que las gruesas.</li>
<li><b>Segunda barra:</b> bajo camisas y chaquetas suele caber otra. Mide antes el largo de tus prendas.</li>
<li><b>Estantes colgantes:</b> útiles para jerséis, que en percha se deforman.</li>
<li><b>Altillo:</b> para la otra temporada, en cajas con etiqueta.</li></ul>""",
["perchas finas antideslizantes", "organizador colgante armario", "barra extensible armario"]),
"bano-sin-taladrar": ("Baño pequeño: almacenaje sin taladrar",
"Ideas para alquileres donde no quieres agujerear los azulejos.", """
<p>Sin taladro tienes tres apoyos: el suelo, la puerta y la presión entre dos superficies.</p>
<table><tr><th>Sistema</th><th>Dónde</th><th>Ojo con</th></tr>
<tr><td>Barra a presión</td><td>Ducha o hueco entre paredes</td><td>El peso: respeta el máximo del fabricante</td></tr>
<tr><td>Adhesivo</td><td>Azulejo liso, limpio y seco</td><td>Agarra mal en juntas y gotelé</td></tr>
<tr><td>Mueble sobre el inodoro</td><td>Pared libre tras la cisterna</td><td>Que permita abrir la tapa de la cisterna</td></tr>
<tr><td>Colgador de puerta</td><td>Detrás de la puerta</td><td>El grosor de la puerta y que cierre bien</td></tr></table>
<p>Elige materiales que aguanten la humedad: plástico o acero inoxidable.</p>""",
["estantería ducha sin taladro", "mueble sobre inodoro"]),
"salon-pequeno": ("Salón pequeño: muebles que guardan cosas",
"Mesa, sofá y pared: cómo ganar almacenaje sin llenar la sala.", """
<p>En un salón pequeño, cada mueble nuevo debería sustituir a otro o hacer dos funciones.</p>
<h2>Antes de comprar</h2>
<p>Marca en el suelo con cinta de pintor el contorno del mueble. Comprueba que puedes pasar y abrir puertas y cajones.</p>
<h2>Opciones</h2>
<ul><li><b>Mesa de centro con hueco:</b> para mandos, mantas o revistas. Si es elevable, sirve también para comer.</li>
<li><b>Puf arcón:</b> asiento extra y almacenaje en uno.</li>
<li><b>Mueble de TV suspendido:</b> deja el suelo a la vista, pero exige una pared que aguante el peso.</li>
<li><b>Estanterías altas:</b> aprovechan la pared. Ánclalas siempre para que no vuelquen.</li></ul>""",
["mesa de centro elevable con almacenaje", "puf arcón almacenaje"]),
"ropa-de-temporada": ("Guardar la ropa de temporada sin estropearla",
"Limpiar, secar, proteger y etiquetar.", """
<p>El cambio de armario sale mal cuando la ropa se guarda sucia o con humedad.</p>
<h2>Pasos</h2>
<ol><li>Lava todo antes de guardarlo: las manchas se fijan y atraen insectos.</li>
<li>Espera a que esté completamente seco.</li>
<li>Dobla los jerséis de punto en lugar de colgarlos.</li>
<li>Haz una caja por persona o por tipo de prenda y anota el contenido.</li></ol>
<h2>Dónde guardarlo</h2>
<p>Sirven el altillo y el hueco bajo la cama. Evita paredes con humedad y sitios pegados a fuentes de calor. Para lana y prendas delicadas es preferible una funda transpirable a una bolsa de vacío.</p>""",
["cajas de tela para ropa con tapa", "fundas transpirables para ropa"]),
"limpieza-escobas-aspiradora": ("Dónde guardar la escoba, la fregona y la aspiradora",
"Los trastos largos caben mejor en vertical.", """
<p>Junta los útiles de limpieza en un solo punto y elimina los repetidos.</p>
<h2>Huecos que suelen servir</h2>
<ul><li>El lateral de la nevera o de un armario.</li><li>El interior de la puerta de una despensa.</li><li>La pared del lavadero.</li></ul>
<h2>Qué usar</h2>
<p>Un soporte de pared para mangos levanta escobas y fregonas del suelo. En huecos muy estrechos puede encajar un carrito extraíble para botellas: mide el ancho arriba y abajo, porque el rodapié resta espacio.</p>
<p>Guarda la fregona seca, los productos fuera del alcance de niños y mascotas, y antes de taladrar asegúrate de que no pasan cables ni tuberías.</p>""",
["soporte pared escobas y fregonas", "carrito estrecho extraible"]),
"rincon-de-trabajo": ("Montar un rincón de trabajo en poco espacio",
"Escritorio plegable o fijo, luz y cables.", """
<p>Decide primero cuántas horas vas a trabajar ahí. Para una jornada diaria, una buena silla y la pantalla a la altura de los ojos importan más que ahorrar unos centímetros.</p>
<h2>Elegir la mesa</h2>
<table><tr><th>Tipo</th><th>Va bien para</th><th>Inconveniente</th></tr>
<tr><td>Abatible de pared</td><td>Uso ocasional</td><td>Hay que despejarla para plegarla</td></tr>
<tr><td>Estrecha fija</td><td>Uso diario con portátil</td><td>Ocupa suelo siempre</td></tr>
<tr><td>En esquina</td><td>Monitor y papeles</td><td>Pide dos paredes libres</td></tr></table>
<h2>Cables y luz</h2>
<p>Una bandeja bajo el tablero recoge la regleta. Coloca la mesa de lado respecto a la ventana para reducir reflejos.</p>""",
["escritorio abatible de pared", "bandeja organizador cables escritorio"]),
"tender-ropa-piso-pequeno": ("Tender la ropa en un piso pequeño",
"Tendederos plegables, de pared y de techo.", """
<p>El reto no es solo el sitio, también la humedad.</p>
<h2>Sistemas</h2>
<ul><li><b>Vertical:</b> mucha capacidad en poco suelo.</li>
<li><b>De pared extensible:</b> se recoge cuando no se usa.</li>
<li><b>De techo con poleas:</b> aprovecha la altura. Fíjalo solo a un techo que soporte la ropa mojada.</li></ul>
<h2>Evitar humedades</h2>
<p>Centrifuga bien, separa las prendas y ventila. Si tiendes dentro a menudo, un deshumidificador ayuda. No pongas ropa sobre estufas ni radiadores eléctricos.</p>""",
["tendedero vertical plegable", "tendedero de pared extensible"]),
}

CSS = """body{font:18px/1.65 system-ui,sans-serif;color:#222;background:#faf8f5;max-width:42rem;margin:0 auto;padding:1.2rem}
a{color:#0b6b58}header a{font-weight:700;font-size:1.3rem;text-decoration:none}h1{line-height:1.2}
table{border-collapse:collapse;width:100%;font-size:.9rem}td,th{border:1px solid #ddd;padding:.45rem;text-align:left;vertical-align:top}
.card{display:block;background:#fff;border:1px solid #e6e1da;border-radius:10px;padding:1rem;margin:.8rem 0;text-decoration:none;color:inherit}
.aviso{font-size:.85rem;background:#fff4d6;padding:.6rem .8rem;border-radius:8px}footer{margin-top:3rem;font-size:.85rem;color:#666}"""

def enlace(q):
    p = {"k": q}
    if AMAZON_TAG: p["tag"] = AMAZON_TAG
    u = "https://www.amazon.es/s?" + urllib.parse.urlencode(p)
    return f'<li><a href="{html.escape(u)}" rel="sponsored nofollow noopener" target="_blank">Ver {q} en Amazon</a></li>'

def pagina(nombre, titulo, desc, cuerpo):
    (OUT / nombre).write_text(f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo} | {SITIO}</title>
<meta name="description" content="{html.escape(desc)}"><link rel="stylesheet" href="estilo.css"></head><body>
<header><a href="index.html">{SITIO}</a></header><main><h1>{titulo}</h1>{cuerpo}</main>
<footer><a href="aviso-legal.html">Aviso legal y privacidad</a></footer></body></html>""", encoding="utf-8")

OUT = pathlib.Path(__file__).parent / "public"
shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir()
(OUT / "estilo.css").write_text(CSS, encoding="utf-8")
aviso = '<p class="aviso">En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables.</p>' if AMAZON_TAG else ""
for slug, (t, d, c, qs) in ARTICULOS.items():
    pagina(f"{slug}.html", t, d, aviso + c + "<h2>Dónde mirar</h2><ul>" + "".join(map(enlace, qs)) + "</ul>")
pagina("index.html", "Más sitio en menos metros", "Guías de orden y almacenaje para pisos pequeños.",
       "<p>Guías prácticas para ordenar pisos pequeños: qué medir y qué mirar antes de comprar.</p>" +
       "".join(f'<a class="card" href="{s}.html"><b>{t}</b><br>{d}</a>' for s, (t, d, _, _) in ARTICULOS.items()))
pagina("aviso-legal.html", "Aviso legal y privacidad", "Información legal del sitio.",
       f"<p><b>Titular:</b> {TITULAR}<br><b>Contacto:</b> {CONTACTO}</p><h2>Privacidad</h2><p>Esta web no usa cookies propias ni analítica y no recoge datos mediante formularios. El proveedor de alojamiento puede registrar datos técnicos como la dirección IP. Al seguir un enlace a Amazon se aplica su política de privacidad.</p><h2>Afiliación</h2><p>Algunos enlaces pueden ser de afiliado: si compras, el sitio puede recibir una comisión sin coste adicional para ti.</p>")
print("OK:", len(list(OUT.glob("*.html"))), "páginas")
