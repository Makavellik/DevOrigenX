from bs4 import BeautifulSoup
from urllib.parse import urlparse
import re


REDES_SOCIALES = {
    "linkedin": "linkedin.com",
    "github": "github.com",
    "twitter": "twitter.com",
    "x": "x.com",
    "facebook": "facebook.com",
    "instagram": "instagram.com",
    "youtube": "youtube.com",
    "tiktok": "tiktok.com",
    "telegram": "t.me",
    "discord": "discord.gg"
}


def normalizar_texto(texto):

    if not texto:
        return ""

    texto = re.sub(
        r"\s+",
        " ",
        texto
    )

    return texto.strip()


def extraer_correos(html):

    correos = set()

    dominios = {}

    roles = {

        "ventas": 0,
        "soporte": 0,
        "contacto": 0,
        "admin": 0,
        "marketing": 0,
        "otros": 0

    }

    try:

        encontrados = re.findall(
            r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}",
            html
        )

        for correo in encontrados:

            correo = (
                correo
                .strip()
                .lower()
                .rstrip(".,;:!?")
            )

            if not correo:
                continue

            if len(correo) > 254:
                continue

            if correo.count("@") != 1:
                continue

            usuario, dominio = correo.split(
                "@",
                1
            )

            usuario = usuario.strip()
            dominio = dominio.strip()

            if not usuario:
                continue

            if not dominio:
                continue

            if "." not in dominio:
                continue

            if dominio.startswith("."):
                continue

            if dominio.endswith("."):
                continue

            correos.add(
                correo
            )

            dominios[dominio] = (

                dominios.get(
                    dominio,
                    0
                )

                + 1

            )

            usuario_lower = usuario.lower()

            if any(
                x in usuario_lower
                for x in [
                    "ventas",
                    "sales"
                ]
            ):

                roles["ventas"] += 1

            elif any(
                x in usuario_lower
                for x in [
                    "soporte",
                    "support",
                    "helpdesk"
                ]
            ):

                roles["soporte"] += 1

            elif any(
                x in usuario_lower
                for x in [
                    "contact",
                    "contacto",
                    "info"
                ]
            ):

                roles["contacto"] += 1

            elif any(
                x in usuario_lower
                for x in [
                    "admin",
                    "administrator",
                    "root"
                ]
            ):

                roles["admin"] += 1

            elif any(
                x in usuario_lower
                for x in [
                    "marketing",
                    "media",
                    "pr"
                ]
            ):

                roles["marketing"] += 1

            else:

                roles["otros"] += 1

    except Exception:

        pass

    resultado = sorted(
        correos
    )

    return {

        "items": resultado,

        "total": len(
            resultado
        ),

        "dominios": dict(

            sorted(

                dominios.items(),

                key=lambda x: x[1],

                reverse=True

            )

        ),

        "roles": roles

    }


def extraer_telefonos(html):

    telefonos = set()

    meta = {

        "internacionales": 0,

        "locales": 0,

        "longitud_media": 0,

        "min_longitud": 0,

        "max_longitud": 0

    }

    longitudes = []

    try:

        patrones = re.findall(

            r"\+?\d[\d\s\-\(\)]{7,}\d",

            html

        )

        for telefono in patrones:

            telefono = normalizar_texto(
                telefono
            )

            if not telefono:

                continue

            digitos = re.sub(
                r"\D",
                "",
                telefono
            )

            longitud = len(
                digitos
            )

            if longitud < 8:

                continue

            if longitud > 15:

                continue

            telefonos.add(
                telefono
            )

            longitudes.append(
                longitud
            )

            if telefono.startswith("+"):

                meta[
                    "internacionales"
                ] += 1

            else:

                meta[
                    "locales"
                ] += 1

    except Exception:

        pass

    if longitudes:

        meta[
            "longitud_media"
        ] = round(

            sum(longitudes)
            /
            len(longitudes),

            2

        )

        meta[
            "min_longitud"
        ] = min(
            longitudes
        )

        meta[
            "max_longitud"
        ] = max(
            longitudes
        )

    resultado = sorted(
        telefonos
    )

    return {

        "items": resultado,

        "total": len(
            resultado
        ),

        "meta": meta

    }

def extraer_enlaces(soup):

    enlaces = []

    vistos = set()

    meta = {

        "cta": 0,

        "social": 0,

        "documentos": 0,

        "login": 0,

        "contacto": 0

    }

    try:

        for enlace in soup.find_all("a"):

            href = enlace.get(
                "href",
                ""
            )

            href = normalizar_texto(
                href
            )

            if not href:
                continue

            texto = normalizar_texto(

                enlace.get_text(
                    " ",
                    strip=True
                )

            )

            clave = (
                href,
                texto
            )

            if clave in vistos:
                continue

            vistos.add(
                clave
            )

            href_lower = href.lower()
            texto_lower = texto.lower()

            if any(

                x in texto_lower

                for x in [

                    "comprar",

                    "empezar",

                    "probar",

                    "agendar",

                    "registrar"

                ]

            ):

                meta["cta"] += 1

            if any(

                x in href_lower

                for x in [

                    "facebook",

                    "instagram",

                    "linkedin",

                    "youtube",

                    "twitter",

                    "x.com"

                ]

            ):

                meta["social"] += 1

            if href_lower.endswith(

                (
                    ".pdf",
                    ".doc",
                    ".docx",
                    ".xls",
                    ".xlsx"
                )

            ):

                meta["documentos"] += 1

            if any(

                x in href_lower

                for x in [

                    "login",

                    "signin",

                    "auth",

                    "account"

                ]

            ):

                meta["login"] += 1

            if any(

                x in texto_lower

                for x in [

                    "contacto",

                    "contact",

                    "soporte",

                    "ayuda"

                ]

            ):

                meta["contacto"] += 1

            enlaces.append({

                "url": href,

                "texto": texto

            })

    except Exception:

        pass

    return {

        "items": enlaces,

        "_meta": meta

    }


def clasificar_redes(enlaces):

    resultado = {}

    for nombre, dominio in REDES_SOCIALES.items():

        encontrados = []

        for enlace in enlaces:

            if dominio in enlace["url"].lower():

                encontrados.append(
                    enlace["url"]
                )

        if encontrados:

            resultado[nombre] = sorted(
                list(
                    set(encontrados)
                )
            )

    return resultado


def extraer_dominios(enlaces):

    dominios = []

    for enlace in enlaces:

        try:

            parsed = urlparse(
                enlace["url"]
            )

            dominio = parsed.netloc

            if dominio:
                dominios.append(
                    dominio.lower()
                )

        except Exception:
            continue

    return sorted(
        list(
            set(dominios)
        )
    )


def clasificar_enlaces(enlaces):

    categorias = {
        "internos": [],
        "externos": [],
        "documentacion": [],
        "contacto": []
    }

    for enlace in enlaces:

        url = enlace["url"].lower()

        if "mailto:" in url:
            categorias["contacto"].append(
                enlace
            )

        elif "contact" in url or "contacto" in url:
            categorias["contacto"].append(
                enlace
            )

        elif (
            "docs" in url or
            "documentation" in url or
            "developer" in url
        ):
            categorias["documentacion"].append(
                enlace
            )

        elif url.startswith(
            "http"
        ):
            categorias["externos"].append(
                enlace
            )

        else:
            categorias["internos"].append(
                enlace
            )

    return categorias


def detectar_contactos_publicos(
    correos,
    telefonos,
    redes
):

    score = 0

    if correos:
        score += 30

    if telefonos:
        score += 30

    if redes:
        score += 40

    return min(
        score,
        100
    )


def construir_grafo(
    dominios,
    redes
):

    nodos = []

    relaciones = []

    vistos_nodos = set()

    vistos_relaciones = set()

    try:

        for dominio in dominios:

            dominio = str(
                dominio
            ).strip()

            if not dominio:

                continue

            clave = (
                "dominio",
                dominio
            )

            if clave not in vistos_nodos:

                nodos.append({

                    "tipo": "dominio",

                    "valor": dominio

                })

                vistos_nodos.add(
                    clave
                )

        for red, urls in redes.items():

            red = str(
                red
            ).strip()

            if not red:

                continue

            nodo_red = (
                "red",
                red
            )

            if nodo_red not in vistos_nodos:

                nodos.append({

                    "tipo": "red",

                    "valor": red

                })

                vistos_nodos.add(
                    nodo_red
                )

            for url in urls:

                url = str(
                    url
                ).strip()

                if not url:

                    continue

                nodo_url = (
                    "red_social",
                    url
                )

                if nodo_url not in vistos_nodos:

                    nodos.append({

                        "tipo": "red_social",

                        "valor": url

                    })

                    vistos_nodos.add(
                        nodo_url
                    )

                relacion = (
                    red,
                    url
                )

                if relacion not in vistos_relaciones:

                    relaciones.append({

                        "origen": red,

                        "destino": url

                    })

                    vistos_relaciones.add(
                        relacion
                    )

    except Exception:

        pass

    return {

        "nodos": nodos,

        "relaciones": relaciones

    }


def generar_resumen_osint(
    correos,
    telefonos,
    dominios,
    redes
):

    return {
        "correos": len(correos),
        "telefonos": len(telefonos),
        "dominios": len(dominios),
        "redes": len(redes)
    }


def generar_osint(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    # =====================================
    # EXTRACCIÓN PRIMARIA
    # =====================================

    correos_data = extraer_correos(
        html
    )

    telefonos_data = extraer_telefonos(
        html
    )

    enlaces_data = extraer_enlaces(
        soup
    )

    # =====================================
    # COMPATIBILIDAD CORREOS
    # =====================================

    if isinstance(
        correos_data,
        dict
    ):

        correos = correos_data.get(
            "items",
            []
        )

    else:

        correos = correos_data

        correos_data = {
            "items": correos
        }

    # =====================================
    # COMPATIBILIDAD TELEFONOS
    # =====================================

    if isinstance(
        telefonos_data,
        dict
    ):

        telefonos = telefonos_data.get(
            "items",
            []
        )

    else:

        telefonos = telefonos_data

        telefonos_data = {
            "items": telefonos
        }

    # =====================================
    # COMPATIBILIDAD ENLACES
    # =====================================

    if isinstance(
        enlaces_data,
        dict
    ):

        enlaces = enlaces_data.get(
            "items",
            []
        )

        meta_enlaces = enlaces_data.get(
            "_meta",
            {}
        )

    else:

        enlaces = enlaces_data

        meta_enlaces = {}

    # =====================================
    # CORRELACIÓN
    # =====================================

    dominios = extraer_dominios(
        enlaces
    )

    redes = clasificar_redes(
        enlaces
    )

    clasificacion = clasificar_enlaces(
        enlaces
    )

    visibilidad = detectar_contactos_publicos(
        correos,
        telefonos,
        redes
    )

    grafo = construir_grafo(
        dominios,
        redes
    )

    resumen = generar_resumen_osint(
        correos,
        telefonos,
        dominios,
        redes
    )

    metricas = {

        "correos": len(
            correos
        ),

        "telefonos": len(
            telefonos
        ),

        "dominios": len(
            dominios
        ),

        "redes": sum(
            len(v)
            for v in redes.values()
        ),

        "enlaces": len(
            enlaces
        )

    }

    return {

        "correos": correos_data,

        "telefonos": telefonos_data,

        "dominios": dominios,

        "redes": redes,

        "enlaces": clasificacion,

        "grafo": grafo,

        "visibilidad": visibilidad,

        "resumen": resumen,

        "metricas": metricas,

        "meta_enlaces": meta_enlaces

    }



