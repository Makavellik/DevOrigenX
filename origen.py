from bs4 import BeautifulSoup
from collections import Counter
import re


PALABRAS_VACIAS = {
    "de", "la", "el", "los", "las", "un", "una",
    "y", "o", "en", "para", "por", "con", "a",
    "the", "and", "of", "to", "is", "are"
}


def limpiar_texto(texto):
    if not texto:
        return ""

    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()


def obtener_texto_visible(soup):
    elementos = soup.find_all(
        text=True
    )

    bloques = []

    for elemento in elementos:

        padre = elemento.parent.name

        if padre in {
            "script",
            "style",
            "noscript",
            "svg",
            "meta",
            "head"
        }:
            continue

        contenido = limpiar_texto(
            str(elemento)
        )

        if contenido:
            bloques.append(
                contenido
            )

    return " ".join(bloques)


def observar_titulo(soup):

    titulo = ""

    if soup.title:
        titulo = limpiar_texto(
            soup.title.get_text()
        )

    palabras = titulo.split()

    return {
        "valor": titulo,
        "longitud": len(titulo),
        "palabras": len(palabras)
    }


def observar_descripcion(soup):

    descripcion = ""

    meta = soup.find(
        "meta",
        attrs={"name": "description"}
    )

    if meta:
        descripcion = limpiar_texto(
            meta.get("content", "")
        )

    return {
        "valor": descripcion,
        "longitud": len(descripcion)
    }


def observar_encabezados(soup):

    resultado = {}

    for nivel in (
        "h1",
        "h2",
        "h3"
    ):

        elementos = soup.find_all(
            nivel
        )

        resultado[nivel] = [
            limpiar_texto(
                item.get_text()
            )
            for item in elementos
        ]

    return resultado


def observar_navegacion(soup):

    enlaces = []

    for link in soup.find_all("a"):

        texto = limpiar_texto(
            link.get_text()
        )

        if texto:
            enlaces.append(
                texto
            )

    conteo = Counter(
        enlaces
    )

    principales = [
        item[0]
        for item in conteo.most_common(15)
    ]

    return principales


def observar_palabras_clave(texto):

    tokens = re.findall(
        r"\b[a-zA-ZáéíóúÁÉÍÓÚñÑ]{3,}\b",
        texto.lower()
    )

    tokens = [
        palabra
        for palabra in tokens
        if palabra not in PALABRAS_VACIAS
    ]

    conteo = Counter(tokens)

    return [
        palabra
        for palabra, _
        in conteo.most_common(15)
    ]


def observar_entidades_basicas(texto):

    entidades = []

    patron = re.findall(
        r"\b[A-Z][a-zA-Z0-9]+\b",
        texto
    )

    for entidad in patron:

        if len(entidad) > 2:
            entidades.append(
                entidad
            )

    return list(
        set(entidades)
    )[:30]


def observar_narrativa(
    titulo,
    descripcion,
    texto
):

    contenido = (
        titulo +
        " " +
        descripcion +
        " " +
        texto
    ).lower()

    reglas = {
        "comercial": [
            "comprar",
            "precio",
            "producto",
            "servicio",
            "cliente"
        ],
        "educativa": [
            "curso",
            "aprender",
            "guía",
            "tutorial",
            "formación"
        ],
        "corporativa": [
            "empresa",
            "nosotros",
            "equipo",
            "misión",
            "visión"
        ],
        "documentacion": [
            "api",
            "docs",
            "reference",
            "developer",
            "sdk"
        ]
    }

    puntuaciones = {}

    for categoria, palabras in reglas.items():

        score = 0

        for palabra in palabras:

            if palabra in contenido:
                score += 1

        puntuaciones[categoria] = score

    categoria = max(
        puntuaciones,
        key=puntuaciones.get
    )

    return categoria


def observar_proposito(
    narrativa,
    navegacion
):

    menu = " ".join(
        navegacion
    ).lower()

    if narrativa == "comercial":
        return "captacion_comercial"

    if narrativa == "educativa":
        return "formacion"

    if narrativa == "documentacion":
        return "documentacion_tecnica"

    if "contacto" in menu:
        return "presentacion_institucional"

    return "proposito_indeterminado"


def calcular_confianza(
    titulo,
    descripcion,
    encabezados
):

    score = 0

    if titulo:
        score += 30

    if descripcion:
        score += 30

    if encabezados.get("h1"):
        score += 20

    if encabezados.get("h2"):
        score += 20

    return min(
        score,
        100
    )


def generar_origen(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    texto_visible = obtener_texto_visible(
        soup
    )

    titulo = observar_titulo(
        soup
    )

    descripcion = observar_descripcion(
        soup
    )

    encabezados = observar_encabezados(
        soup
    )

    navegacion = observar_navegacion(
        soup
    )

    palabras_clave = observar_palabras_clave(
        texto_visible
    )

    entidades = observar_entidades_basicas(
        texto_visible
    )

    narrativa = observar_narrativa(
        titulo["valor"],
        descripcion["valor"],
        texto_visible
    )

    proposito = observar_proposito(
        narrativa,
        navegacion
    )

    confianza = calcular_confianza(
        titulo["valor"],
        descripcion["valor"],
        encabezados
    )

    return {
        "identidad": narrativa,
        "narrativa": narrativa,
        "proposito": proposito,
        "titulo": titulo,
        "descripcion": descripcion,
        "arquitectura": encabezados,
        "navegacion": navegacion,
        "palabras_clave": palabras_clave,
        "entidades": entidades,
        "confianza": confianza
    }


