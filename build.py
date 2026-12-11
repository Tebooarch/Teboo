# Genera index.html (español), en/index.html (inglés) y fr/index.html (francés) a partir de data.py.
# Uso: python3 build.py
import json, os, struct
from data import P, GAL

SITE = ""
SK_IG = "25733394"  # Instagram en vivo vía SociableKit (data-embed-id del widget). Vacío = cuadrícula fija
# cuando haya dominio (p. ej. https://teboo.co), ponerlo aquí para las vistas previas al compartir
LANGS = ["es", "en", "fr"]
_dims = {}
def _size(path):
    # tamaño (ancho, alto) de un JPG o PNG sin librerías externas (así Vercel puede reconstruir el sitio)
    with open(path, "rb") as f:
        head = f.read(26)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", head[16:24])
        f.seek(2)
        while True:
            b = f.read(1)
            while b and b != b"\xff": b = f.read(1)
            while b == b"\xff": b = f.read(1)
            if not b: raise ValueError("imagen no reconocida: " + path)
            m = b[0]
            if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7: continue
            ln = struct.unpack(">H", f.read(2))[0]
            if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
                hgt, wid = struct.unpack(">xHH", f.read(5))
                return wid, hgt
            f.seek(ln - 2, 1)
def dim(rel):
    if rel not in _dims: _dims[rel] = _size(rel)
    return _dims[rel]
def pimg(name):
    return f"img/p/{name}.jpg" if not name.startswith("../") else f"img/{name[3:]}.jpg"
def L(v, lang): return v[lang] if isinstance(v, dict) else v

SERV_IMG = ["p/cocuyo-1", "p/cocina-1", "p/minkalab-3", "p/sanjose-5"]
SERV_EX = ["cocuyo", "cocina", "minkalab", "sanjose"]

T = {
 "es": dict(
  lang="es", locale="es_CO", label="ES",
  title="Teboo — Arquitectura y construcción en bambú y tierra · Colombia",
  desc="Teboo es un estudio colombiano de arquitectura y construcción especializado en construcción sostenible con bambú, tierra y materiales naturales.",
  skip="Saltar al contenido",
  nav=["Equipo","Servicios","Proyectos","Cursos","Talleres","Contacto"], menu="Menú", close_menu="Cerrar",
  kicker="Terra + Bamboo",
  h1="La mejor arquitectura<br>no domina el paisaje.<br><em>Forma parte de él.</em>",
  hero_sub="Estudio de arquitectura y construcción en bambú y tierra · Colombia",
  hero_cta="Cuéntanos tu proyecto", credit="Taller en el guadual · vista de dron",
  who="Equipo",
  who_h="Arquitectura que nace de la tierra y evoluciona con la tecnología.",
  role="Arquitecto",
  who_p=["<b>Teboo</b> (Terra Bamboo) es un estudio de arquitectura y construcción que nace de la conexión profunda con la naturaleza y del deseo de construir de manera más consciente y responsable.",
         "Trabajamos con materiales vivos —guadua, tierra y recursos locales— que elegimos por su comportamiento estructural y su belleza. Antes de construir lo probamos todo: modelos 3D, diseño paramétrico y maquetas. Y siempre que podemos, construimos con la comunidad, porque compartir lo que sabemos también es construir.",
         "Cada proyecto debe integrarse con su entorno, respetar los ecosistemas y reflejar la identidad de quienes lo habitan. No buscamos imponer una forma, sino encontrar la más inteligente para cada lugar."],
  who_alt="Participantes del taller curvando un arco de bambú", who_cap="Taller comunitario en San José, Inzá. Curvar un arco de bambú es trabajo de varias manos.",
  srv="Servicios", srv_h="Lo que hacemos",
  srv_l=[("Diseño arquitectónico","Viviendas, eco-hoteles, glampings y espacios comunitarios pensados para su clima y su paisaje. En los proyectos turísticos planeamos desde el territorio hasta el último detalle."),
         ("Construcción con materiales naturales","Ejecutamos obras en guadua, tierra (adobe, bahareque, tapia, entre otros) y técnicas mixtas, con altos estándares técnicos."),
         ("Consultoría y diseño estructural","Acompañamos todas las fases del proyecto, del diseño a la obra: diseño estructural en guadua, diseño paramétrico y visualización 3D."),
         ("Formación y talleres","Talleres prácticos de construcción sostenible, con énfasis en bambú y tierra, en obra y con comunidades.")],
  ex="Por ejemplo",
  proc="Del boceto a la obra",
  proc_p="Cada forma empieza observando algo. Para la <b>Cabaña Cocuyo</b>, en San Carlos (Antioquia), partimos de un insecto luminoso de la región: sus dos manchas de luz se convirtieron en dos claraboyas en la cubierta.",
  proc_c1="Lámina de inspiración: el cocuyo", proc_c2="Render de la cabaña", proc_cta="Ver el proyecto",
  proc_a1="Boceto de la Cabaña Cocuyo junto a fotos y dibujos científicos del insecto", proc_a2="Render de la Cabaña Cocuyo en el bosque",
  port="Proyectos", port_h="Nuestros proyectos en Colombia",
  port_p="Acércate al mapa y haz clic en un punto para ver cada proyecto.",
  cats=dict(construccion="Construcción", taller="Talleres", diseno="En diseño"),
  map_aria="Mapa de los proyectos de Teboo en Colombia", map_hint="Haz clic en el mapa para usar la rueda del ratón", list="Ver la lista de proyectos",
  cols=["Nº","Proyecto","Lugar","Área","Año","Estado"], view="Ver", view_p="Ver ficha",
  gal="Momentos de obra", gal_p="Arrastra para recorrer, haz clic para ampliar.", gal_aria="Galería de obra, desplazable horizontalmente",
  form="Cursos", form_big="Compartimos conocimiento para transformar la forma de construir.",
  form_p="A través de workshops, investigaciones y recursos técnicos buscamos impulsar una nueva generación de arquitectos y constructores especializados en bioarquitectura.",
  form_l=["<b>Talleres de bioconstrucción</b> con guadua, en obra y con comunidades.","<b>Taller de maquetas</b> de precisión."],
  form_cta="Quiero participar en un taller", form_alt="Taller comunitario de bioconstrucción en San José",
  con="Contacto", con_big="Construyamos algo que deje una huella positiva.",
  con_p="Cuéntanos tu idea. Estaremos encantados de ayudarte a convertirla en un proyecto sostenible, funcional y duradero.",
  con_cta="Iniciar conversación ahora", ch=["WhatsApp","Correo","Instagram"],
  fl=["Nombre","¿Qué quieres construir?","¿Tienes terreno?","¿Dónde?","Presupuesto aproximado","Cuéntanos un poco más"],
  tipos=["Vivienda","Eco-hotel o glamping","Espacio comunitario","Remodelación","Formación / taller","Otro"], tipo_taller="Formación / taller",
  terr=["Sí","Todavía no","En proceso"], where_ph="Ciudad, departamento o país",
  pres=["Por definir","Menos de 50 millones COP","50 – 150 millones COP","150 – 400 millones COP","Más de 400 millones COP"],
  send="Preparar mensaje de WhatsApp", foot1="Teboo · Arquitectura y construcción sostenible", foot2="Diseñado en Colombia. Construido para cualquier lugar del mundo.",
  close="Cerrar", lb_close="Cerrar imagen", m=dict(loc="Lugar",area="Área",y="Año",st="Estado",mat="Materiales"),
  js=dict(hi="Hola Teboo, soy",want="Quiero construir",land="Terreno",where="Lugar",budget="Presupuesto",ready="Tu mensaje está listo.",open="Abrir WhatsApp para enviarlo →",
          orm="o escríbenos a teboo.arch@gmail.com",need="Escribe tu nombre para poder responderte.",view="Ver ficha")),
 "en": dict(
  lang="en", locale="en_US", label="EN",
  title="Teboo — Bamboo and earth architecture & construction · Colombia",
  desc="Teboo is a Colombian architecture and construction studio specialised in sustainable construction with bamboo, earth and natural materials.",
  skip="Skip to content",
  nav=["Team","Services","Projects","Courses","Workshops","Contact"], menu="Menu", close_menu="Close",
  kicker="Terra + Bamboo",
  h1="The best architecture<br>doesn't dominate the landscape.<br><em>It becomes part of it.</em>",
  hero_sub="Bamboo and earth architecture &amp; construction studio · Colombia",
  hero_cta="Tell us about your project", credit="Workshop in the guadua grove · drone view",
  who="Team",
  who_h="Architecture born from the earth, evolving with technology.",
  role="Architect",
  who_p=["<b>Teboo</b> (Terra Bamboo) is an architecture and construction studio born from a deep connection with nature and the wish to build in a more conscious, responsible way.",
         "We work with living materials — guadua bamboo, earth and local resources — chosen for their structural behaviour and their beauty. Before we build, we test everything: 3D models, parametric design and physical models. And whenever we can, we build with the community, because sharing what we know is also building.",
         "Every project should fit its surroundings, respect ecosystems and reflect the identity of the people who live in it. We don't impose a form; we look for the smartest one for each place."],
  who_alt="Workshop participants bending a bamboo arch", who_cap="Community workshop in San José, Inzá. Bending a bamboo arch takes many hands.",
  srv="Services", srv_h="What we do",
  srv_l=[("Architectural design","Homes, eco-hotels, glamping and community spaces designed for their climate and landscape. For tourism projects we plan from the land itself down to the last detail."),
         ("Building with natural materials","We build in guadua, earth (adobe, bahareque, rammed earth and more) and mixed techniques, to high technical standards."),
         ("Consulting &amp; structural design","We support every phase, from design to construction: guadua structural design, parametric design and 3D visualisation."),
         ("Training &amp; workshops","Hands-on workshops in sustainable construction, focused on bamboo and earth, on site and with communities.")],
  ex="For example",
  proc="From sketch to site",
  proc_p="Every form starts by observing something. For the <b>Cocuyo cabin</b> in San Carlos (Antioquia), we started from a glowing beetle found in the region: its two spots of light became two skylights in the roof.",
  proc_c1="Inspiration board: the cocuyo", proc_c2="Render of the cabin", proc_cta="See the project",
  proc_a1="Sketch of the Cocuyo cabin next to photos and scientific drawings of the insect", proc_a2="Render of the Cocuyo cabin in the forest",
  port="Projects", port_h="Our projects in Colombia",
  port_p="Zoom into the map and click a point to see each project.",
  cats=dict(construccion="Construction", taller="Workshops", diseno="In design"),
  map_aria="Map of Teboo projects in Colombia", map_hint="Click the map to zoom with your mouse wheel", list="See the project list",
  cols=["No.","Project","Location","Area","Year","Status"], view="View", view_p="See project",
  gal="On site", gal_p="Drag to explore, click to enlarge.", gal_aria="Construction gallery, scrolls horizontally",
  form="Courses", form_big="We share knowledge to change the way we build.",
  form_p="Through workshops, research and technical resources we want to help a new generation of architects and builders specialised in natural architecture.",
  form_l=["<b>Natural-building workshops</b> with guadua, on site and with communities.","<b>Precision model-making</b> workshop."],
  form_cta="I want to join a workshop", form_alt="Community natural-building workshop in San José",
  con="Contact", con_big="Let's build something that leaves a positive mark.",
  con_p="Tell us your idea. We'd love to help you turn it into a sustainable, functional and lasting project.",
  con_cta="Start a conversation now", ch=["WhatsApp","Email","Instagram"],
  fl=["Name","What do you want to build?","Do you have land?","Where?","Approximate budget","Tell us a bit more"],
  tipos=["House","Eco-hotel or glamping","Community space","Renovation","Training / workshop","Other"], tipo_taller="Training / workshop",
  terr=["Yes","Not yet","In progress"], where_ph="City, region or country",
  pres=["To be defined","Under USD 12,000","USD 12,000 – 36,000","USD 36,000 – 100,000","Over USD 100,000"],
  send="Prepare WhatsApp message", foot1="Teboo · Sustainable architecture &amp; construction", foot2="Designed in Colombia. Built for anywhere in the world.",
  close="Close", lb_close="Close image", m=dict(loc="Location",area="Area",y="Year",st="Status",mat="Materials"),
  js=dict(hi="Hello Teboo, my name is",want="I want to build",land="Land",where="Location",budget="Budget",ready="Your message is ready.",open="Open WhatsApp to send it →",
          orm="or email us at teboo.arch@gmail.com",need="Please add your name so we can reply.",view="See project")),
 "fr": dict(
  lang="fr", locale="fr_FR", label="FR",
  title="Teboo — Architecture et construction en bambou et en terre · Colombie",
  desc="Teboo est un studio colombien d'architecture et de construction spécialisé dans la construction durable en bambou, en terre et en matériaux naturels.",
  skip="Aller au contenu",
  nav=["Équipe","Services","Projets","Cours","Ateliers","Contact"], menu="Menu", close_menu="Fermer",
  kicker="Terra + Bamboo",
  h1="La meilleure architecture<br>ne domine pas le paysage.<br><em>Elle en fait partie.</em>",
  hero_sub="Studio d'architecture et de construction en bambou et en terre · Colombie",
  hero_cta="Parlez-nous de votre projet", credit="Atelier dans la bambouseraie · vue de drone",
  who="Équipe",
  who_h="Une architecture qui naît de la terre et évolue avec la technologie.",
  role="Architecte",
  who_p=["<b>Teboo</b> (Terra Bamboo) est un studio d'architecture et de construction né d'un lien profond avec la nature et de l'envie de construire de façon plus consciente et responsable.",
         "Nous travaillons avec des matériaux vivants — bambou guadua, terre et ressources locales — choisis pour leur comportement structurel et leur beauté. Avant de construire, nous testons tout : modèles 3D, conception paramétrique et maquettes. Et dès que possible, nous construisons avec la communauté, parce que partager ce que l'on sait, c'est aussi construire.",
         "Chaque projet doit s'intégrer à son environnement, respecter les écosystèmes et refléter l'identité de celles et ceux qui l'habitent. Nous n'imposons pas une forme : nous cherchons la plus juste pour chaque lieu."],
  who_alt="Participants de l'atelier en train de cintrer un arc en bambou", who_cap="Atelier communautaire à San José, Inzá. Cintrer un arc en bambou, c'est un travail à plusieurs mains.",
  srv="Services", srv_h="Ce que nous faisons",
  srv_l=[("Conception architecturale","Maisons, écolodges, glampings et espaces communautaires pensés pour leur climat et leur paysage. Pour les projets touristiques, nous planifions du territoire jusqu'au moindre détail."),
         ("Construction en matériaux naturels","Nous réalisons des chantiers en guadua, en terre (adobe, bahareque, pisé…) et en techniques mixtes, avec une grande exigence technique."),
         ("Conseil et conception structurelle","Nous accompagnons chaque phase, de la conception au chantier : structure en guadua, conception paramétrique et visualisation 3D."),
         ("Formations et ateliers","Ateliers pratiques de construction durable, centrés sur le bambou et la terre, sur chantier et avec les communautés.")],
  ex="Par exemple",
  proc="De l'esquisse au chantier",
  proc_p="Chaque forme commence par l'observation. Pour la <b>Cabane Cocuyo</b>, à San Carlos (Antioquia), nous sommes partis d'un insecte lumineux de la région : ses deux taches de lumière sont devenues deux puits de lumière dans la toiture.",
  proc_c1="Planche d'inspiration : le cocuyo", proc_c2="Rendu de la cabane", proc_cta="Voir le projet",
  proc_a1="Esquisse de la Cabane Cocuyo à côté de photos et de dessins scientifiques de l'insecte", proc_a2="Rendu de la Cabane Cocuyo dans la forêt",
  port="Projets", port_h="Nos projets en Colombie",
  port_p="Zoomez sur la carte et cliquez sur un point pour découvrir chaque projet.",
  cats=dict(construccion="Construction", taller="Ateliers", diseno="En conception"),
  map_aria="Carte des projets de Teboo en Colombie", map_hint="Cliquez sur la carte pour zoomer avec la molette", list="Voir la liste des projets",
  cols=["N°","Projet","Lieu","Surface","Année","État"], view="Voir", view_p="Voir la fiche",
  gal="Moments de chantier", gal_p="Faites glisser pour parcourir, cliquez pour agrandir.", gal_aria="Galerie de chantier, défilement horizontal",
  form="Cours", form_big="Nous partageons nos savoirs pour changer notre façon de construire.",
  form_p="À travers des ateliers, de la recherche et des ressources techniques, nous voulons faire émerger une nouvelle génération d'architectes et de constructeurs spécialisés en bioarchitecture.",
  form_l=["<b>Ateliers d'écoconstruction</b> en guadua, sur chantier et avec les communautés.","<b>Atelier de maquettes</b> de précision."],
  form_cta="Je veux participer à un atelier", form_alt="Atelier communautaire d'écoconstruction à San José",
  con="Contact", con_big="Construisons quelque chose qui laisse une empreinte positive.",
  con_p="Racontez-nous votre idée. Nous serons ravis de vous aider à en faire un projet durable, fonctionnel et pérenne.",
  con_cta="Démarrer la conversation", ch=["WhatsApp","E-mail","Instagram"],
  fl=["Nom","Que voulez-vous construire ?","Avez-vous un terrain ?","Où ?","Budget approximatif","Dites-nous en un peu plus"],
  tipos=["Maison","Écolodge ou glamping","Espace communautaire","Rénovation","Formation / atelier","Autre"], tipo_taller="Formation / atelier",
  terr=["Oui","Pas encore","En cours"], where_ph="Ville, région ou pays",
  pres=["À définir","Moins de 11 000 €","11 000 – 33 000 €","33 000 – 90 000 €","Plus de 90 000 €"],
  send="Préparer le message WhatsApp", foot1="Teboo · Architecture et construction durables", foot2="Conçu en Colombie. Construit pour n'importe où dans le monde.",
  close="Fermer", lb_close="Fermer l'image", m=dict(loc="Lieu",area="Surface",y="Année",st="État",mat="Matériaux"),
  js=dict(hi="Bonjour Teboo, je m'appelle",want="Je veux construire",land="Terrain",where="Lieu",budget="Budget",ready="Votre message est prêt.",open="Ouvrir WhatsApp pour l'envoyer →",
          orm="ou écrivez-nous à teboo.arch@gmail.com",need="Indiquez votre nom pour que nous puissions vous répondre.",view="Voir la fiche")),
}

X = {
 "es": dict(
  more_team="Conocer más del equipo", less_team="Ver menos",
  team3=[("Anaïs","Comunicación","Se encarga de toda la comunicación: redes sociales, difusión y organización de los talleres. También acompaña las visitas de obra y hace fotos y videos con dron."),
         ("Mary","Arquitecta","Apoya mucho en el diseño y los planos a distancia, y cuando está en Colombia trabaja directamente en las obras."),
         ("Angie","Ingeniera civil","Acompaña los proyectos como consultora en ingeniería.")],
  map_co="Colombia", map_eu="Europa", soon="Fotos y texto próximamente",
  ws_more="Ver todos los talleres", ws_org="Quiero organizar un taller", ws_org_msg="Hola Teboo, quiero organizar un taller de bioconstrucción.",
  ig="Instagram", ig_h="Lo último de la obra", ig_p="Seguimos cada proyecto día a día en Instagram.", ig_cta="Seguir a @teboo_arch",
  wsp_title="Talleres de bioconstrucción — Teboo", wsp_desc="Talleres prácticos de construcción con bambú y tierra en Colombia y Europa: próximos talleres, talleres realizados y cómo organizar uno.",
  wsp_k="Talleres", wsp_h="Aprender construyendo", wsp_lead="Nuestros talleres son obras reales: se diseña, se corta, se arma y se celebra junto a la comunidad. Cada participante se lleva técnicas que puede usar para construir sus propios espacios.",
  wsp_next="Próximos talleres", wsp_next_p="Estamos preparando las próximas fechas. Escríbenos para recibir la convocatoria o para llevar un taller a tu comunidad, tu escuela o tu proyecto.",
  wsp_next_cta="Quiero que me avisen", wsp_next_msg="Hola Teboo, quiero recibir información sobre los próximos talleres.",
  wsp_past="Talleres realizados", wsp_learn="Qué se aprende",
  wsp_learn_l=[("Selección y preparación de la guadua","Cómo elegir, cortar, curar y proteger el bambú."),("Uniones y estructura","Cortes, perforaciones, pernos y amarres; cómo trabaja una cercha."),("Tierra y acabados","Bahareque, revoques y técnicas mixtas."),("Diseño y maquetas","Del boceto al modelo a escala antes de construir.")],
  wsp_org_h="Organiza un taller con nosotros", wsp_org_p="¿Tienes un terreno, una comunidad o una escuela con ganas de construir? Diseñamos el taller a la medida: duración, número de participantes y la obra que quieres levantar.",
  wsp_back="Volver al inicio", wsp_gal="Galería", wsp_when="Fecha", wsp_where="Lugar", wsp_what="Obra",
  ws_list=[dict(t="Taller de maquetas en bambú", where="Cali · Colombia", when="28 de noviembre de 2026", what="Maquetas de estructuras en bambú a escala", txt="Una jornada para pensar una estructura con las manos: bocetos, cortes de esterilla y varillas, uniones con alambre de cobre y montaje de una maqueta a escala. Cada participante se llevó su propia maqueta y las bases para entender cómo trabaja una estructura en bambú.", imgs=["maqueta-cali-2","maqueta-cali-1","maqueta-cali-4","maqueta-cali-3"]),
           dict(t="Quiosco San José", where="Inzá, Cauca · Colombia", when="2026", what="Quiosco de 150 m² en cerchas de bambú",
               txt="Durante varias semanas construimos con una comunidad campesina un quiosco de 150 m² cuya cubierta se inspira en el grano de café. Los participantes aprendieron a preparar la guadua, a armar cerchas y a montar la estructura, para poder construir después sus propios espacios.",
               imgs=["sanjose-3","sanjose-5","sanjose-1","sanjose-4","sanjose-2","sanjose-6","sanjose-8"]),
           dict(t="Taller Villeréal", where="Villeréal · Francia", when="2025", what="Taller de construcción en bambú", txt="", imgs=[])],
 ),
 "en": dict(
  more_team="Meet the rest of the team", less_team="Show less",
  team3=[("Anaïs","Communication","She runs all of our communication: social media, outreach and workshop organisation. She also joins site visits and takes photos and drone footage."),
         ("Mary","Architect","She helps a lot with design and drawings remotely, and when she is in Colombia she works directly on site."),
         ("Angie","Civil engineer","She supports the projects as an engineering consultant.")],
  map_co="Colombia", map_eu="Europe", soon="Photos and text coming soon",
  ws_more="See all workshops", ws_org="I want to host a workshop", ws_org_msg="Hello Teboo, I would like to organise a natural-building workshop.",
  ig="Instagram", ig_h="Latest from the site", ig_p="We share every project day by day on Instagram.", ig_cta="Follow @teboo_arch",
  wsp_title="Natural-building workshops — Teboo", wsp_desc="Hands-on bamboo and earth building workshops in Colombia and Europe: upcoming workshops, past workshops and how to host one.",
  wsp_k="Workshops", wsp_h="Learning by building", wsp_lead="Our workshops are real building sites: we design, cut, assemble and celebrate together with the community. Every participant leaves with techniques they can use to build their own spaces.",
  wsp_next="Upcoming workshops", wsp_next_p="We are preparing the next dates. Write to us to hear about the next call, or to bring a workshop to your community, school or project.",
  wsp_next_cta="Let me know", wsp_next_msg="Hello Teboo, I would like to hear about your upcoming workshops.",
  wsp_past="Past workshops", wsp_learn="What you learn",
  wsp_learn_l=[("Choosing and preparing guadua","How to select, cut, cure and protect bamboo."),("Joints and structure","Cuts, drilling, bolts and lashings; how a truss works."),("Earth and finishes","Bahareque, plasters and mixed techniques."),("Design and models","From sketch to scale model before building.")],
  wsp_org_h="Host a workshop with us", wsp_org_p="Do you have land, a community or a school that wants to build? We tailor the workshop to you: length, number of participants and the structure you want to raise.",
  wsp_back="Back to home", wsp_gal="Gallery", wsp_when="Date", wsp_where="Location", wsp_what="Build",
  ws_list=[dict(t="Bamboo model-making workshop", where="Cali · Colombia", when="28 November 2026", what="Scale models of bamboo structures", txt="A day spent thinking about a structure with your hands: sketches, cutting bamboo strips and rods, copper-wire joints and assembling a scale model. Every participant took home their own model and the basics of how a bamboo structure works.", imgs=["maqueta-cali-2","maqueta-cali-1","maqueta-cali-4","maqueta-cali-3"]),
           dict(t="San José kiosk", where="Inzá, Cauca · Colombia", when="2026", what="150 m² kiosk in bamboo trusses",
               txt="Over several weeks we built a 150 m² kiosk with a farming community; its roof is inspired by the coffee bean. Participants learned to prepare guadua, assemble trusses and raise the structure, so they can go on to build their own spaces.",
               imgs=["sanjose-3","sanjose-5","sanjose-1","sanjose-4","sanjose-2","sanjose-6","sanjose-8"]),
           dict(t="Villeréal workshop", where="Villeréal · France", when="2025", what="Bamboo building workshop", txt="", imgs=[])],
 ),
 "fr": dict(
  more_team="Découvrir le reste de l'équipe", less_team="Voir moins",
  team3=[("Anaïs","Communication","Elle s'occupe de toute la communication : réseaux sociaux, diffusion et organisation des ateliers. Elle participe aussi aux visites de chantier et réalise les photos et les vidéos par drone."),
         ("Mary","Architecte","Elle aide beaucoup sur le design et les plans à distance, et quand elle est en Colombie, elle travaille directement sur les chantiers."),
         ("Angie","Ingénieure civile","Elle accompagne les projets en tant que consultante en ingénierie.")],
  map_co="Colombie", map_eu="Europe", soon="Photos et texte bientôt disponibles",
  ws_more="Voir tous les ateliers", ws_org="Je veux organiser un atelier", ws_org_msg="Bonjour Teboo, je souhaite organiser un atelier d'écoconstruction.",
  ig="Instagram", ig_h="Les dernières nouvelles du chantier", ig_p="Nous partageons chaque projet au jour le jour sur Instagram.", ig_cta="Suivre @teboo_arch",
  wsp_title="Ateliers d'écoconstruction — Teboo", wsp_desc="Ateliers pratiques de construction en bambou et en terre en Colombie et en Europe : prochains ateliers, ateliers passés et comment en organiser un.",
  wsp_k="Ateliers", wsp_h="Apprendre en construisant", wsp_lead="Nos ateliers sont de vrais chantiers : on conçoit, on coupe, on assemble et on fête ensemble avec la communauté. Chaque participant repart avec des techniques pour construire ses propres espaces.",
  wsp_next="Prochains ateliers", wsp_next_p="Nous préparons les prochaines dates. Écrivez-nous pour recevoir l'annonce, ou pour organiser un atelier dans votre communauté, votre école ou votre projet.",
  wsp_next_cta="Je veux être prévenu·e", wsp_next_msg="Bonjour Teboo, je souhaite recevoir des informations sur vos prochains ateliers.",
  wsp_past="Ateliers réalisés", wsp_learn="Ce que l'on apprend",
  wsp_learn_l=[("Choisir et préparer la guadua","Sélectionner, couper, traiter et protéger le bambou."),("Assemblages et structure","Coupes, perçages, boulons et ligatures ; comment fonctionne une ferme."),("Terre et finitions","Bahareque, enduits et techniques mixtes."),("Conception et maquettes","De l'esquisse à la maquette avant de construire.")],
  wsp_org_h="Organisez un atelier avec nous", wsp_org_p="Vous avez un terrain, une communauté ou une école qui veut construire ? Nous concevons l'atelier sur mesure : durée, nombre de participants et ouvrage à réaliser.",
  wsp_back="Retour à l'accueil", wsp_gal="Galerie", wsp_when="Date", wsp_where="Lieu", wsp_what="Ouvrage",
  ws_list=[dict(t="Atelier maquettes en bambou", where="Cali · Colombie", when="28 novembre 2026", what="Maquettes de structures en bambou à l'échelle", txt="Une journée pour penser une structure avec les mains : croquis, découpe de lamelles et de baguettes, assemblages au fil de cuivre et montage d'une maquette à l'échelle. Chaque participant est reparti avec sa maquette et les bases pour comprendre comment travaille une structure en bambou.", imgs=["maqueta-cali-2","maqueta-cali-1","maqueta-cali-4","maqueta-cali-3"]),
           dict(t="Kiosque San José", where="Inzá, Cauca · Colombie", when="2026", what="Kiosque de 150 m² en fermes de bambou",
               txt="Pendant plusieurs semaines, nous avons construit avec une communauté paysanne un kiosque de 150 m² dont la toiture s'inspire du grain de café. Les participants ont appris à préparer la guadua, à assembler des fermes et à monter la structure, pour pouvoir ensuite construire leurs propres espaces.",
               imgs=["sanjose-3","sanjose-5","sanjose-1","sanjose-4","sanjose-2","sanjose-6","sanjose-8"]),
           dict(t="Atelier Villeréal", where="Villeréal · France", when="2025", what="Atelier de construction en bambou", txt="", imgs=[])],
 ),
}
for _l in X: T[_l].update(X[_l])

ICON_IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.2-3.6A8 8 0 1 1 8 19.1L4 20z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M9 8.5c0 3 2.5 6 5.5 6.5l1-1.3-1.6-.9-.8.8c-1-.4-2-1.4-2.4-2.4l.8-.8-.9-1.6L9.5 8z" fill="currentColor"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M3.5 6l8.5 7 8.5-7" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'

def home(lang): return "" if lang == "es" else f"{lang}/"
WA = "573204815569"
from urllib.parse import quote
def wa(msg): return "https://wa.me/" + WA + "?text=" + quote(msg)

def mk_img(R):
    def img(rel, alt, cls="", lazy=True, extra=""):
        w, h = dim(rel)
        return f'<img src="{R}{rel}" alt="{alt}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}{(" class=\""+cls+"\"") if cls else ""}{extra}>'
    return img

def head(t, R, title, desc, path, map_css=False):
    og_img = (SITE + "/" if SITE else R) + "img/og.jpg"
    url = (SITE + "/" + path) if SITE else ""
    css = f'<link rel="stylesheet" href="{R}vendor/leaflet/leaflet.css">' if map_css else ""
    ogurl = f'<meta property="og:url" content="{url}">' if url else ""
    return f"""<!DOCTYPE html>
<html lang="{t["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#2A2C26">
<meta property="og:type" content="website"><meta property="og:site_name" content="Teboo">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
{ogurl}<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}img/logo-mark.png"><link rel="apple-touch-icon" href="{R}img/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Abel&family=Bebas+Neue&display=swap" rel="stylesheet">
{css}
<link rel="stylesheet" href="{R}style.css">
</head><body>
<a class="skip" href="#main">{t["skip"]}</a>"""

def header(t, R, lang, on_home, sub=""):
    base = "" if on_home else f"{R}{home(lang)}"
    ids = ["equipo", "servicios", "proyectos", "cursos", None, "contacto"]
    links = []
    for a, b in zip(ids, t["nav"]):
        if a is None:
            continue  # sin enlace a Talleres en el menú: se llega desde Cursos
        else:
            links.append(f'<a href="{base}#{a}">{b}</a>')
    langs = "".join((f'<span aria-current="true">{T[l]["label"]}</span>' if l == lang else f'<a href="{R}{home(l)}{sub}" hreflang="{l}" lang="{l}">{T[l]["label"]}</a>') for l in LANGS)
    cls = "nav" if on_home else "nav solid fixed-solid"
    return f"""
<header class="{cls}">
 <a class="brand" href="{base}#inicio" aria-label="Teboo"><img src="{R}img/logo-mark.png" alt="" width="34" height="34"><span>teboo</span></a>
 <nav id="menu">{"".join(links)}<span class="lang">{langs}</span></nav>
 <button class="burger" aria-label="{t["menu"]}" aria-controls="menu" aria-expanded="false" data-open="{t["menu"]}" data-close="{t["close_menu"]}">{t["menu"]}</button>
</header>"""

def footer(t, R):
    w, h = dim("img/logo-full-crema.png")
    return f"""
<footer><div class="wrap foot">
 <img src="{R}img/logo-full-crema.png" alt="Teboo — Construyendo con la naturaleza" width="{w}" height="{h}" loading="lazy">
 <p>{t["foot1"]}<br>{t["foot2"]}</p>
 <ul class="social">
  <li><a href="https://instagram.com/teboo_arch" target="_blank" rel="noopener" aria-label="Instagram">{ICON_IG}</a></li>
  <li><a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_WA}</a></li>
  <li><a href="mailto:teboo.arch@gmail.com" aria-label="Email">{ICON_MAIL}</a></li>
 </ul>
 <p>&copy; 2026</p>
</div></footer>"""

def bento(items, R, lang, aria):
    img = mk_img(R); out = ""
    for i, (f, ti, d, sp) in enumerate(items):
        rel = f"img/{f}.jpg"; ti = L(ti, lang); d = L(d, lang)
        im = img(rel, ti, extra=' draggable="false"')
        out += f'\n   <button class="b-item {sp}" data-src="{R}{rel}" data-t="{ti}" data-d="{d}" style="--i:{i}">{im}<span class="b-cap"><b>{ti}</b><small>{d}</small></span></button>'
    return f'<div class="bento" tabindex="0" role="region" aria-label="{aria}"><div class="bento-grid">{out}\n   </div></div>'

def lightbox(t):
    return f'<div class="lightbox" id="lb" hidden role="dialog" aria-modal="true" aria-label="{t["gal"]}"><button class="lb-x" aria-label="{t["lb_close"]}">×</button><figure><img alt=""><figcaption></figcaption></figure></div>'

def initials(n): return "".join(w[0] for w in n.split()[:2]).upper()
def txjson(t): return json.dumps(dict(m=t["m"], cats=t["cats"], soon=t["soon"], **t["js"]), ensure_ascii=False)

def page(lang):
    t = T[lang]; R = "" if lang == "es" else "../"
    img = mk_img(R)
    byid = {p["id"]: p for p in P}
    data = {}; rows = ""
    for i, p in enumerate(P, 1):
        imgs = [pimg(x) for x in p["imgs"]]
        th = imgs[0] if imgs else "img/logo-mark.png"
        data[p["id"]] = dict(t=p["t"], loc=p["loc"], area=p["area"], y=p["y"], st=L(p["st"], lang), mat=L(p["mat"], lang),
                             sub=L(p["sub"], lang), txt=L(p["txt"], lang), imgs=[R + x for x in imgs], cat=p["cat"],
                             lat=p["lat"], lng=p["lng"], region=p.get("region", "co"))
        rows += (f'<li class="row" data-g="{p["cat"]}"><button data-id="{p["id"]}">'
                 f'<span class="n"><i class="dot {p["cat"]}"></i>{i:02d}</span><img class="th" src="{R}{th}" alt="" width="96" height="72" loading="lazy">'
                 f'<span class="t">{p["t"]}</span><span class="l">{p["loc"]}</span><span class="a">{p["area"] or "—"}</span><span class="y">{p["y"]}</span>'
                 f'<span class="s">{L(p["st"], lang)}</span><span class="v" aria-hidden="true">{t["view"]} →</span></button></li>')
    srv = ""
    for k, ((a, b), im, ex) in enumerate(zip(t["srv_l"], SERV_IMG, SERV_EX)):
        srv += (f'<li><figure>{img("img/"+im+".jpg", "")}</figure><div><span class="sn">{k+1:02d}</span><h3>{a}</h3><p>{b}</p>'
                f'<p class="ex">{t["ex"]}: <button class="link-btn" data-open="{ex}">{byid[ex]["t"]} →</button></p></div></li>')
    legend = "".join(f'<button class="lg on" aria-pressed="true" data-cat="{c}"><i class="dot {c}"></i>{n}</button>' for c, n in t["cats"].items())
    opts = lambda xs: "".join(f"<option>{x}</option>" for x in xs)
    team3 = "".join(f'<li><span class="ini" aria-hidden="true">{initials(n)}</span><div><b>{n}</b><em>{r}</em><p>{d}</p></div></li>' for n, r, d in t["team3"])
    ig = ["p/cocina-1", "p/sanjose-5", "p/minkalab-3", "p/banos-6", "p/socorro-4", "p/cocuyo-3"]
    igrid = "".join(f'<li><a href="https://instagram.com/teboo_arch" target="_blank" rel="noopener" aria-label="Instagram">{img("img/"+f+".jpg", "")}</a></li>' for f in ig)
    who_p = "".join("<p>" + x + "</p>" for x in t["who_p"])
    form_l = "".join("<li>" + x + "</li>" for x in t["form_l"])
    cols = "".join("<span>" + c + "</span>" for c in t["cols"])
    body = f"""
<main id="main">
<section class="hero" id="inicio">
 <video muted loop playsinline preload="none" poster="{R}img/hero-poster.jpg" data-src="{R}img/hero.mp4" data-src-m="{R}img/hero-m.mp4" data-poster-m="{R}img/hero-poster-m.jpg" aria-hidden="true"></video>
 <div class="hero-in">
  <p class="kicker">{t["kicker"]}</p>
  <h1>{t["h1"]}</h1>
  <p class="hero-sub">{t["hero_sub"]}</p>
  <a class="btn" href="#contacto">{t["hero_cta"]}</a>
 </div>
 <p class="credit">{t["credit"]}</p>
</section>

<section class="estudio" id="equipo" aria-labelledby="who-h">
 <div class="wrap est-grid">
  <div class="est-txt">
   <p class="sec">{t["who"]}</p>
   <h2 id="who-h">{t["who_h"]}</h2>
   <ul class="archis">
    <li>{img("img/p/santiago.jpg","Santiago Montoya")}<span><b>Santiago Montoya</b>{t["role"]}</span></li>
    <li>{img("img/p/jose.jpg","Jose Luis Chalco")}<span><b>Jose Luis Chalco</b>{t["role"]}</span></li>
   </ul>
   {who_p}
   <details class="team-more"><summary><span class="o">{t["more_team"]}</span><span class="c">{t["less_team"]}</span></summary>
    <ul class="team3">{team3}</ul>
   </details>
  </div>
  <figure class="est-img">{img("img/p/sanjose-1.jpg", t["who_alt"])}<figcaption>{t["who_cap"]}</figcaption></figure>
 </div>
</section>
<section class="servicios" id="servicios" aria-labelledby="srv-h"><div class="wrap">
 <p class="sec">{t["srv"]}</p><h2 id="srv-h">{t["srv_h"]}</h2>
 <ol class="srv-list">{srv}</ol>
</div></section>

<section class="proceso wrap" aria-labelledby="proc-h">
 <div class="proc-head"><h2 class="sec" id="proc-h">{t["proc"]}</h2><p class="big">{t["proc_p"]}</p>
  <button class="link-btn link" data-open="cocuyo">{t["proc_cta"]} →</button></div>
 <div class="proc-grid">
  <figure class="lam">{img("img/cocuyo-lamina.jpg", t["proc_a1"])}<figcaption>{t["proc_c1"]}</figcaption></figure>
  <figure>{img("img/p/cocuyo-1.jpg", t["proc_a2"])}<figcaption>{t["proc_c2"]}</figcaption></figure>
 </div>
</section>

<section class="portafolio" id="proyectos" aria-labelledby="port-h">
 <div class="wrap p-head"><div><p class="sec">{t["port"]}</p><h2 id="port-h">{t["port_h"]}</h2><p>{t["port_p"]}</p></div>
  <div class="legend" role="group" aria-label="{t["port"]}">{legend}</div></div>
 <div class="wrap maps">
  <figure><figcaption>{t["map_co"]}</figcaption><div class="map" id="map-co" data-region="co" role="region" aria-label="{t["map_aria"]} · {t["map_co"]}"></div></figure>
  <figure><figcaption>{t["map_eu"]}</figcaption><div class="map" id="map-eu" data-region="eu" role="region" aria-label="{t["map_aria"]} · {t["map_eu"]}"></div></figure>
 </div>
 <div class="wrap">
  <details class="plist"><summary>{t["list"]}</summary>
   <div class="index">
    <div class="index-h" aria-hidden="true">{cols}<span></span></div>
    <ol id="rows">{rows}</ol>
   </div>
  </details>
  <div class="galeria" id="galeria">
   <div class="bg-head"><h3>{t["gal"]}</h3><p>{t["gal_p"]}</p></div>
   {bento(GAL, R, lang, t["gal_aria"])}
  </div>
 </div>
</section>

<section class="formaciones" id="cursos" aria-labelledby="form-h">
 <div class="wrap f-grid">
  <div><p class="sec">{t["form"]}</p><h2 id="form-h">{t["form_big"]}</h2><p>{t["form_p"]}</p>
   <ul class="f-list">{form_l}</ul>
   <p class="ctas"><a class="btn" href="talleres/">{t["ws_more"]} →</a><a class="btn ghost" href="{wa(t["ws_org_msg"])}" target="_blank" rel="noopener">{t["ws_org"]}</a></p></div>
  <figure>{img("img/p/sanjose-3.jpg", t["form_alt"])}</figure>
 </div>
</section>

<section class="insta" id="instagram" aria-labelledby="ig-h"><div class="wrap">
 <div class="ig-head"><div><p class="sec">{t["ig"]}</p><h2 id="ig-h">{t["ig_h"]}</h2><p>{t["ig_p"]}</p></div>
  <a class="btn ig-btn" href="https://instagram.com/teboo_arch" target="_blank" rel="noopener">{ICON_IG}{t["ig_cta"]}</a></div>
 <div class="ig-feed">{('<div class="sk-instagram-feed" data-embed-id="'+SK_IG+'"></div><script src="https://widgets.sociablekit.com/instagram-feed/widget.js" defer></script>') if SK_IG else ""}<ul class="ig-grid"{" hidden" if SK_IG else ""}>{igrid}</ul></div>
</div></section>

<section class="contacto" id="contacto"><div class="wrap c-grid">
 <div><h2 class="sec">{t["con"]}</h2><p class="big">{t["con_big"]}</p><p>{t["con_p"]}</p>
  <a class="btn" href="https://wa.me/{WA}" target="_blank" rel="noopener">{t["con_cta"]}</a>
  <ul class="chan"><li>{t["ch"][0]} <a href="https://wa.me/{WA}" target="_blank" rel="noopener">+57 320 481 5569</a></li><li>{t["ch"][1]} <a href="mailto:teboo.arch@gmail.com">teboo.arch@gmail.com</a></li><li>{t["ch"][2]} <a href="https://instagram.com/teboo_arch" target="_blank" rel="noopener">@teboo_arch</a></li></ul>
 </div>
 <figure class="c-fig c-draw"><img src="{R}img/dibujo-contacto.svg" alt="" width="700" height="560" loading="lazy"></figure>
</div></section>
</main>
"""
    scripts = f"""
{lightbox(t)}
<dialog id="modal" aria-labelledby="mtitle"><button class="x">{t["close"]} ×</button><div id="mb"></div></dialog>
<script>const P={json.dumps(data, ensure_ascii=False)};const TX={txjson(t)};</script>
<script src="{R}vendor/leaflet/leaflet.js"></script>
<script src="{R}main.js"></script>
</body></html>"""
    return head(t, R, t["title"], t["desc"], home(lang), True) + header(t, R, lang, True) + body + footer(t, R) + scripts

def talleres(lang):
    t = T[lang]; R = "../" if lang == "es" else "../../"
    img = mk_img(R)
    past = ""
    for w in t["ws_list"]:
        if w["imgs"]:
            items = [("p/" + f, w["t"], w["where"], ("c2 r2" if k % 3 == 0 else "r1")) for k, f in enumerate(w["imgs"])]
            gal = bento(items, R, lang, t["wsp_gal"] + " · " + w["t"])
            txt = f'<p>{w["txt"]}</p>'
        else:
            gal = f'<div class="ws-soon"><span>{t["soon"]}</span></div>'; txt = ""
        past += (f'<article class="ws-item"><div class="ws-meta"><h3>{w["t"]}</h3>'
                 f'<dl><dt>{t["wsp_where"]}</dt><dd>{w["where"]}</dd><dt>{t["wsp_when"]}</dt><dd>{w["when"]}</dd><dt>{t["wsp_what"]}</dt><dd>{w["what"]}</dd></dl>{txt}</div>'
                 f'{gal}</article>')
    learn = "".join(f'<li><span>{k+1:02d}</span><h3>{a}</h3><p>{b}</p></li>' for k, (a, b) in enumerate(t["wsp_learn_l"]))
    body = f"""
<main id="main" class="ws-page">
<section class="ws-hero">
 {img("img/p/sanjose-3.jpg", "", lazy=False)}
 <div class="wrap ws-hero-in"><p class="kicker">{t["wsp_k"]}</p><h1>{t["wsp_h"]}</h1><p class="hero-sub">{t["wsp_lead"]}</p>
  <a class="btn" href="{wa(t["ws_org_msg"])}" target="_blank" rel="noopener">{t["ws_org"]}</a></div>
</section>

<section class="wrap ws-next" aria-labelledby="next-h">
 <p class="sec">{t["wsp_k"]}</p><h2 id="next-h">{t["wsp_next"]}</h2>
 <div class="ws-card"><p>{t["wsp_next_p"]}</p><a class="btn" href="{wa(t["wsp_next_msg"])}" target="_blank" rel="noopener">{t["wsp_next_cta"]}</a></div>
</section>

<section class="ws-past" aria-labelledby="past-h"><div class="wrap">
 <p class="sec">{t["wsp_k"]}</p><h2 id="past-h">{t["wsp_past"]}</h2>
 {past}
</div></section>

<section class="wrap ws-learn" aria-labelledby="learn-h">
 <p class="sec">{t["wsp_k"]}</p><h2 id="learn-h">{t["wsp_learn"]}</h2>
 <ol>{learn}</ol>
</section>

<section class="contacto ws-org" aria-labelledby="org-h"><div class="wrap c-grid">
 <div><p class="sec">{t["ws_org"]}</p><h2 id="org-h">{t["wsp_org_h"]}</h2><p>{t["wsp_org_p"]}</p>
  <p class="ctas"><a class="btn" href="{wa(t["ws_org_msg"])}" target="_blank" rel="noopener">{t["ws_org"]}</a><a class="btn ghost" href="mailto:teboo.arch@gmail.com">teboo.arch@gmail.com</a></p></div>
 <figure>{img("img/p/sanjose-5.jpg", "")}</figure>
</div></section>
<p class="wrap back"><a class="link" href="{R}{home(lang)}">← {t["wsp_back"]}</a></p>
</main>
"""
    scripts = f"""
{lightbox(t)}
<script>const P={{}};const TX={txjson(t)};</script>
<script src="{R}main.js"></script>
</body></html>"""
    return head(t, R, t["wsp_title"], t["wsp_desc"], home(lang) + "talleres/") + header(t, R, lang, False, "talleres/") + body + footer(t, R) + scripts

for lang in LANGS:
    d = "" if lang == "es" else f"{lang}/"
    if d: os.makedirs(d, exist_ok=True)
    open(d + "index.html", "w").write(page(lang))
    os.makedirs(d + "talleres", exist_ok=True)
    open(d + "talleres/index.html", "w").write(talleres(lang))
print("ok")
