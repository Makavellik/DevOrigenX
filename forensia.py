from bs4 import BeautifulSoup
import re


def limpiar(texto):

    if not texto:
        return ""

    return re.sub(
        r"\s+",
        " ",
        texto
    ).strip()

def observar_metadatos(soup):

    hallazgos = {
        "title": False,
        "description": False,
        "viewport": False,
        "charset": False
    }

    observaciones = {
        "title_longitud": 0,
        "description_longitud": 0,
        "viewport_valor": "",
        "charset_valor": ""
    }

    # =====================================
    # TITLE
    # =====================================

    try:

        title = soup.find("title")

        if title:

            texto = title.get_text(
                strip=True
            )

            if texto:

                hallazgos["title"] = True

                observaciones[
                    "title_longitud"
                ] = len(texto)

    except Exception:

        pass

    # =====================================
    # DESCRIPTION
    # =====================================

    try:

        description = soup.find(
            "meta",
            attrs={
                "name": lambda v:
                v and v.lower() == "description"
            }
        )

        if description:

            contenido = (
                description.get(
                    "content",
                    ""
                ).strip()
            )

            if contenido:

                hallazgos[
                    "description"
                ] = True

                observaciones[
                    "description_longitud"
                ] = len(contenido)

    except Exception:

        pass

    # =====================================
    # VIEWPORT
    # =====================================

    try:

        viewport = soup.find(
            "meta",
            attrs={
                "name": lambda v:
                v and v.lower() == "viewport"
            }
        )

        if viewport:

            contenido = (
                viewport.get(
                    "content",
                    ""
                ).strip()
            )

            if contenido:

                hallazgos[
                    "viewport"
                ] = True

                observaciones[
                    "viewport_valor"
                ] = contenido

    except Exception:

        pass

    # =====================================
    # CHARSET
    # =====================================

    try:

        charset = soup.find(
            "meta",
            attrs={
                "charset": True
            }
        )

        if charset:

            valor = (
                charset.get(
                    "charset",
                    ""
                ).strip()
            )

            if valor:

                hallazgos[
                    "charset"
                ] = True

                observaciones[
                    "charset_valor"
                ] = valor.lower()

    except Exception:

        pass

    # =====================================
    # HOOK FUTURO
    # =====================================

    hallazgos["_meta"] = observaciones

    return hallazgos


def observar_encabezados(soup):

    resultado = {}

    niveles = [
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6"
    ]

    detalles = {
        "total": 0,
        "profundidad": 0,
        "estructura": [],
        "titulos": []
    }

    for nivel in niveles:

        contador = 0

        try:

            elementos = soup.find_all(
                nivel
            )

            for elemento in elementos:

                texto = elemento.get_text(
                    " ",
                    strip=True
                )

                if not texto:
                    continue

                contador += 1

                detalles["total"] += 1

                detalles["titulos"].append({
                    "nivel": nivel,
                    "texto": texto[:150]
                })

            if contador:

                detalles["estructura"].append(
                    nivel
                )

                profundidad = int(
                    nivel[1]
                )

                if profundidad > detalles["profundidad"]:

                    detalles[
                        "profundidad"
                    ] = profundidad

        except Exception:

            contador = 0

        resultado[nivel] = contador

    resultado["_meta"] = detalles

    return resultado

def observar_formularios(soup):

    resultado = []

    try:

        for indice, form in enumerate(

            soup.find_all("form"),

            start=1

        ):

            campos = 0

            tipos = {
                "text": 0,
                "email": 0,
                "password": 0,
                "tel": 0,
                "textarea": 0,
                "select": 0
            }

            for elemento in form.find_all(

                [
                    "input",
                    "textarea",
                    "select"
                ]

            ):

                try:

                    if elemento.name == "input":

                        tipo = elemento.get(
                            "type",
                            "text"
                        ).lower()

                        if tipo in (
                            "hidden",
                            "submit",
                            "button",
                            "reset"
                        ):
                            continue

                    else:

                        tipo = elemento.name

                    campos += 1

                    if tipo in tipos:
                        tipos[tipo] += 1

                except Exception:

                    continue

            clasificacion = "generico"

            if tipos["password"] > 0:

                clasificacion = "login"

            elif tipos["email"] > 0 and campos <= 3:

                clasificacion = "captura_lead"

            elif campos >= 8:

                clasificacion = "registro_extenso"

            resultado.append({

                "id": indice,

                "campos": campos,

                "clasificacion": clasificacion,

                "tipos": tipos

            })

    except Exception:

        pass

    return resultado

def observar_multimedia(soup):

    imagenes = set()

    videos = set()

    audios = set()

    detalles = {

        "imagenes_lazy": 0,
        "imagenes_alt": 0,
        "imagenes_sin_alt": 0,

        "videos_autoplay": 0,
        "videos_loop": 0,
        "videos_muted": 0,

        "audio_autoplay": 0,

        "estimulo_visual": 0,
        "estimulo_audiovisual": 0
    }

    try:

        # ==========================
        # IMAGENES
        # ==========================

        for img in soup.find_all("img"):

            src = img.get(
                "src",
                ""
            ).strip()

            if not src:
                continue

            imagenes.add(src)

            alt = img.get(
                "alt",
                ""
            ).strip()

            if alt:

                detalles[
                    "imagenes_alt"
                ] += 1

            else:

                detalles[
                    "imagenes_sin_alt"
                ] += 1

            if (
                img.get("loading", "")
                .lower()
                == "lazy"
            ):

                detalles[
                    "imagenes_lazy"
                ] += 1

        # ==========================
        # SOURCE
        # ==========================

        for source in soup.find_all("source"):

            src = source.get(
                "src",
                ""
            ).strip()

            tipo = source.get(
                "type",
                ""
            ).lower()

            if not src:
                continue

            if "video" in tipo:

                videos.add(src)

            elif "audio" in tipo:

                audios.add(src)

        # ==========================
        # VIDEO
        # ==========================

        for video in soup.find_all("video"):

            src = video.get(
                "src",
                ""
            ).strip()

            if src:

                videos.add(src)

            if video.has_attr(
                "autoplay"
            ):

                detalles[
                    "videos_autoplay"
                ] += 1

            if video.has_attr(
                "loop"
            ):

                detalles[
                    "videos_loop"
                ] += 1

            if video.has_attr(
                "muted"
            ):

                detalles[
                    "videos_muted"
                ] += 1

        # ==========================
        # AUDIO
        # ==========================

        for audio in soup.find_all("audio"):

            src = audio.get(
                "src",
                ""
            ).strip()

            if src:

                audios.add(src)

            if audio.has_attr(
                "autoplay"
            ):

                detalles[
                    "audio_autoplay"
                ] += 1

    except Exception:

        pass

    # ==========================
    # CAPA INTERPRETATIVA
    # ==========================

    detalles[
        "estimulo_visual"
    ] = len(imagenes)

    detalles[
        "estimulo_audiovisual"
    ] = (
        len(videos) * 3
        +
        len(audios) * 2
    )

    return {

        "imagenes": len(imagenes),

        "videos": len(videos),

        "audios": len(audios),

        "_meta": detalles

    }


def observar_navegacion(soup):

    total = 0

    internos = 0

    externos = 0

    anclas = 0

    detalles = {

        "menu_principal": 0,

        "acciones": 0,

        "social": 0,

        "documentos": 0,

        "mailto": 0,

        "telefonos": 0,

        "externos": 0

    }

    try:

        for enlace in soup.find_all("a"):

            href = enlace.get(
                "href",
                ""
            ).strip()

            texto = enlace.get_text(
                " ",
                strip=True
            ).lower()

            if not href:

                continue

            total += 1

            # ====================
            # NAVEGACIÓN INTERNA
            # ====================

            if href.startswith("#"):

                internos += 1
                anclas += 1

            elif href.startswith("/"):

                internos += 1

            elif href.startswith("./"):

                internos += 1

            elif href.endswith(
                (
                    ".html",
                    ".htm"
                )
            ):

                internos += 1

            # ====================
            # EXTERNOS
            # ====================

            elif href.startswith(
                (
                    "http://",
                    "https://"
                )
            ):

                externos += 1

                detalles[
                    "externos"
                ] += 1

            # ====================
            # CONTACTO
            # ====================

            if href.startswith(
                "mailto:"
            ):

                detalles[
                    "mailto"
                ] += 1

            if href.startswith(
                "tel:"
            ):

                detalles[
                    "telefonos"
                ] += 1

            # ====================
            # DOCUMENTOS
            # ====================

            if href.lower().endswith(

                (
                    ".pdf",
                    ".doc",
                    ".docx",
                    ".xls",
                    ".xlsx"
                )

            ):

                detalles[
                    "documentos"
                ] += 1

            # ====================
            # SOCIAL
            # ====================

            if any(

                red in href.lower()

                for red in [

                    "facebook",

                    "instagram",

                    "linkedin",

                    "youtube",

                    "x.com",

                    "twitter"

                ]

            ):

                detalles[
                    "social"
                ] += 1

            # ====================
            # CTA
            # ====================

            if any(

                palabra in texto

                for palabra in [

                    "contacto",

                    "comprar",

                    "agendar",

                    "registrar",

                    "empezar",

                    "probar"

                ]

            ):

                detalles[
                    "acciones"
                ] += 1

    except Exception:

        pass

    return {

        "total": total,

        "internos": internos,

        "_meta": {

            "externos": externos,

            "anclas": anclas,

            **detalles

        }

    }


def observar_semantica(soup):

    resultado = {}

    elementos = {

        "header": ["header"],
        "nav": ["nav"],
        "main": ["main"],
        "section": ["section"],
        "article": ["article"],
        "aside": ["aside"],
        "footer": ["footer"]

    }

    arquitectura = {

        "total": 0,

        "capas": [],

        "faltantes": [],

        "estructura_completa": False

    }

    for nombre, etiquetas in elementos.items():

        total = 0

        try:

            for etiqueta in etiquetas:

                total += len(

                    soup.find_all(
                        etiqueta
                    )

                )

            if total == 0:

                total += len(

                    soup.find_all(

                        attrs={

                            "id": lambda x:
                            x and nombre in x.lower()

                        }

                    )

                )

            if total == 0:

                total += len(

                    soup.find_all(

                        attrs={

                            "class": lambda x:
                            x and nombre in " ".join(x).lower()

                        }

                    )

                )

        except Exception:

            pass

        resultado[nombre] = total

        if total > 0:

            arquitectura[
                "capas"
            ].append(nombre)

            arquitectura[
                "total"
            ] += total

        else:

            arquitectura[
                "faltantes"
            ].append(nombre)

    principales = [

        "header",

        "nav",

        "main",

        "footer"

    ]

    arquitectura[
        "estructura_completa"
    ] = all(

        resultado.get(x, 0) > 0

        for x in principales

    )

    resultado["_meta"] = arquitectura

    return resultado


def calcular_huella_documental(
    meta,
    encabezados,
    semantica
):

    score = 0

    try:

        if meta.get("title"):

            score += 15

        if meta.get("description"):

            score += 15

        if meta.get("viewport"):

            score += 10

        if meta.get("charset"):

            score += 5

        h1 = encabezados.get(
            "h1",
            0
        )

        h2 = encabezados.get(
            "h2",
            0
        )

        h3 = encabezados.get(
            "h3",
            0
        )

        if h1 > 0:

            score += 15

        if h2 > 0:

            score += 10

        if h3 > 0:

            score += 5

        if semantica.get(
            "main",
            0
        ):

            score += 15

        if semantica.get(
            "section",
            0
        ):

            score += 10

        if semantica.get(
            "article",
            0
        ):

            score += 10

        if semantica.get(
            "nav",
            0
        ):

            score += 5

        if semantica.get(
            "footer",
            0
        ):

            score += 5

    except Exception:

        pass

    return min(
        score,
        100
    )


def clasificar_huella(score):

    try:

        score = int(score)

    except Exception:

        return "indeterminada"

    if score >= 90:
        return "consolidada"

    if score >= 75:
        return "coherente"

    if score >= 60:
        return "estable"

    if score >= 45:
        return "emergente"

    if score >= 25:
        return "fragmentada"

    return "incipiente"


def generar_forensia(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    capa_documental = {

        "metadatos": observar_metadatos(
            soup
        ),

        "encabezados": observar_encabezados(
            soup
        ),

        "semantica": observar_semantica(
            soup
        )

    }

    capa_interactiva = {

        "formularios": observar_formularios(
            soup
        ),

        "navegacion": observar_navegacion(
            soup
        )

    }

    capa_multimedia = {

        "multimedia": observar_multimedia(
            soup
        )

    }

    huella = calcular_huella_documental(

        capa_documental[
            "metadatos"
        ],

        capa_documental[
            "encabezados"
        ],

        capa_documental[
            "semantica"
        ]

    )

    return {

        **capa_documental,

        **capa_interactiva,

        **capa_multimedia,

        "huella": huella,

        "nivel": clasificar_huella(
            huella
        )

    }


