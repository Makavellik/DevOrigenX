from bs4 import BeautifulSoup
import re


def limpiar(texto):

    if not texto:
        return ""

    return re.sub(
        r"\s+",
        " ",
        texto
    ).strip().lower()


def obtener_texto(soup):

    bloques = []

    for nodo in soup.find_all(string=True):

        if not nodo:
            continue

        padre = getattr(
            nodo.parent,
            "name",
            None
        )

        if padre in {
            "script",
            "style",
            "meta",
            "head",
            "noscript",
            "footer",
            "nav"
        }:
            continue

        texto = str(
            nodo
        )

        texto = limpiar(
            texto
        )

        texto = texto.strip()

        if not texto:
            continue

        bloques.append(
            texto
        )

    return " ".join(
        bloques
    )


def obtener_enlaces(soup):

    enlaces = []

    for link in soup.find_all("a"):

        href = link.get(
            "href",
            ""
        )

        texto = link.get_text()

        href = limpiar(
            str(href)
        ).strip()

        texto = limpiar(
            str(texto)
        ).strip()

        # -----------------------------------
        # FILTROS DE RUIDO BÁSICO
        # -----------------------------------

        if not href:
            continue

        if href in {
            "#",
            "/",
            "javascript:void(0)"
        }:
            continue

        enlaces.append({
            "href": href,
            "texto": texto
        })

    return enlaces


def registrar(
    hallazgos,
    categoria,
    ausencia,
    impacto,
    observacion
):

    if not isinstance(
        hallazgos,
        list
    ):
        return

    categoria = str(
        categoria or ""
    ).strip().lower()

    ausencia = str(
        ausencia or ""
    ).strip().lower()

    impacto = str(
        impacto or ""
    ).strip().lower()

    observacion = str(
        observacion or ""
    ).strip()

    if not ausencia:
        return

    # -----------------------------------
    # EVITAR REGISTROS DUPLICADOS SIMPLES
    # -----------------------------------

    for item in hallazgos:

        if item.get("ausencia") == ausencia:
            return

    hallazgos.append({
        "categoria": categoria,
        "ausencia": ausencia,
        "impacto": impacto,
        "observacion": observacion
    })


def evaluar_login(
    texto,
    enlaces,
    hallazgos
):

    login = False
    recovery = False

    texto_base = str(
        texto or ""
    ).lower()

    for enlace in enlaces:

        href = str(
            enlace.get("href", "")
        ).lower()

        texto_enlace = str(
            enlace.get("texto", "")
        ).lower()

        contenido = texto_enlace + " " + href

        # -----------------------------------
        # DETECCIÓN LOGIN
        # -----------------------------------

        if any(
            palabra in contenido
            for palabra in (
                "login",
                "iniciar sesion",
                "iniciar sesión",
                "sign in",
                "acceder"
            )
        ):
            login = True

        # -----------------------------------
        # DETECCIÓN RECUPERACIÓN
        # -----------------------------------

        if any(
            palabra in contenido
            for palabra in (
                "olvide",
                "olvidé",
                "forgot",
                "reset",
                "recuperar",
                "password"
            )
        ):
            recovery = True

    # -----------------------------------
    # INFERENCIA ESTRUCTURAL
    # -----------------------------------

    if login and not recovery:

        registrar(
            hallazgos,
            "autenticacion",
            "recuperacion_de_cuenta",
            "media",
            "Existe acceso de autenticación pero no se observa un mecanismo visible de recuperación de cuenta."
        )


def evaluar_contacto(
    texto,
    enlaces,
    hallazgos
):

    tiene_contacto = False

    texto_base = str(
        texto or ""
    ).lower()

    for enlace in enlaces:

        href = str(
            enlace.get("href", "")
        ).lower()

        texto_enlace = str(
            enlace.get("texto", "")
        ).lower()

        contenido = texto_enlace + " " + href

        if any(
            palabra in contenido
            for palabra in (
                "contacto",
                "contact",
                "contácto",
                "support",
                "soporte",
                "ayuda",
                "email",
                "correo"
            )
        ):
            tiene_contacto = True

    # -----------------------------------
    # INFERENCIA NEGATIVA (MISMA SALIDA)
    # -----------------------------------

    if not tiene_contacto:

        registrar(
            hallazgos,
            "comunicacion",
            "canal_de_contacto",
            "media",
            "No se observa una vía de contacto claramente visible en la navegación analizada."
        )


def evaluar_privacidad(
    texto,
    enlaces,
    hallazgos
):

    encontrado = False

    texto_base = str(
        texto or ""
    ).lower()

    for enlace in enlaces:

        href = str(
            enlace.get("href", "")
        ).lower()

        texto_enlace = str(
            enlace.get("texto", "")
        ).lower()

        contenido = texto_enlace + " " + href

        # -----------------------------------
        # DETECCIÓN DE PRIVACIDAD
        # -----------------------------------

        if any(
            palabra in contenido
            for palabra in (
                "privacidad",
                "privacy",
                "politica de privacidad",
                "política de privacidad",
                "data policy",
                "gdpr",
                "terms",
                "terminos",
                "términos"
            )
        ):
            encontrado = True

    # -----------------------------------
    # INFERENCIA NEGATIVA (MISMA SALIDA)
    # -----------------------------------

    if not encontrado:

        registrar(
            hallazgos,
            "transparencia",
            "politica_de_privacidad",
            "media",
            "No se detecta una referencia visible a política de privacidad o gestión de datos en la navegación analizada."
        )


def evaluar_blog(
    texto,
    enlaces,
    hallazgos
):

    blog = False
    busqueda = False

    texto_base = str(
        texto or ""
    ).lower()

    for enlace in enlaces:

        href = str(
            enlace.get("href", "")
        ).lower()

        texto_enlace = str(
            enlace.get("texto", "")
        ).lower()

        contenido = texto_enlace + " " + href

        # -----------------------------------
        # DETECCIÓN BLOG
        # -----------------------------------

        if any(
            palabra in contenido
            for palabra in (
                "blog",
                "/blog",
                "articulos",
                "articles",
                "post",
                "news"
            )
        ):
            blog = True

        # -----------------------------------
        # DETECCIÓN BÚSQUEDA
        # -----------------------------------

        if any(
            palabra in contenido
            for palabra in (
                "buscar",
                "search",
                "busqueda",
                "búsqueda",
                "lupa",
                "🔍"
            )
        ):
            busqueda = True

    # -----------------------------------
    # INFERENCIA ESTRUCTURAL (MISMA SALIDA)
    # -----------------------------------

    if blog and not busqueda:

        registrar(
            hallazgos,
            "contenido",
            "busqueda_de_contenido",
            "baja",
            "Existe una sección tipo blog sin un mecanismo evidente de búsqueda o exploración interna del contenido."
        )


def evaluar_empresa(
    texto,
    enlaces,
    hallazgos
):

    tiene_nosotros = False

    texto_base = str(
        texto or ""
    ).lower()

    for enlace in enlaces:

        href = str(
            enlace.get("href", "")
        ).lower()

        texto_enlace = str(
            enlace.get("texto", "")
        ).lower()

        contenido = texto_enlace + " " + href

        # -----------------------------------
        # DETECCIÓN IDENTIDAD INSTITUCIONAL
        # -----------------------------------

        if any(
            palabra in contenido
            for palabra in (
                "nosotros",
                "about",
                "about us",
                "quienes somos",
                "quiénes somos",
                "equipo",
                "team",
                "company",
                "empresa",
                "who we are",
                "acerca de"
            )
        ):
            tiene_nosotros = True

    # -----------------------------------
    # INFERENCIA NEGATIVA (MISMA SALIDA)
    # -----------------------------------

    if not tiene_nosotros:

        registrar(
            hallazgos,
            "identidad",
            "presentacion_institucional",
            "baja",
            "No se observa una sección institucional o de presentación de la organización claramente visible en la navegación analizada."
        )


def calcular_madurez(
    hallazgos
):

    score = 100

    for item in hallazgos:

        impacto = str(
            item.get("impacto", "")
        ).strip().lower()

        if impacto == "alta":
            score -= 20

        elif impacto == "media":
            score -= 10

        elif impacto == "baja":
            score -= 5

        else:
            continue

    return max(
        score,
        0
    )


def clasificar_madurez(
    score
):

    try:
        score = float(score)
    except Exception:
        score = 0

    if score < 0:
        score = 0

    if score > 100:
        score = 100

    if score >= 85:
        return "alta"

    if score >= 65:
        return "media"

    if score >= 40:
        return "basica"

    return "limitada"


def generar_ausencias(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    texto = obtener_texto(
        soup
    )

    enlaces = obtener_enlaces(
        soup
    )

    hallazgos = []

    evaluadores = (
        evaluar_login,
        evaluar_contacto,
        evaluar_privacidad,
        evaluar_blog,
        evaluar_empresa
    )

    for evaluador in evaluadores:

        try:

            evaluador(
                texto,
                enlaces,
                hallazgos
            )

        except Exception:

            continue

    madurez = calcular_madurez(
        hallazgos
    )

    return {

        "hallazgos": hallazgos,

        "indice_madurez": madurez,

        "nivel": clasificar_madurez(
            madurez
        )

    }
