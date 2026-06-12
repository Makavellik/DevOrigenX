import re
from bs4 import BeautifulSoup


ESTIMULOS = {

    "autoridad": [
        "experto",
        "certificado",
        "lider",
        "líder",
        "profesional",
        "oficial",
        "especialista",
        "empresa",
        "años",
        "experiencia"
    ],

    "confianza": [
        "seguro",
        "garantia",
        "garantía",
        "privacidad",
        "proteccion",
        "protección",
        "verificado",
        "transparencia",
        "confianza"
    ],

    "urgencia": [
        "ahora",
        "hoy",
        "última oportunidad",
        "ultima oportunidad",
        "tiempo limitado",
        "urgente",
        "finaliza"
    ],

    "escasez": [
        "quedan",
        "últimos",
        "ultimos",
        "disponibles",
        "stock",
        "plazas",
        "cupos"
    ],

    "prueba_social": [
        "clientes",
        "usuarios",
        "reseñas",
        "opiniones",
        "casos de éxito",
        "casos de exito",
        "testimonios"
    ],

    "curiosidad": [
        "descubre",
        "revela",
        "secreto",
        "sorprendente",
        "oculto",
        "nunca",
        "increíble",
        "increible"
    ]
}


def extraer_texto_visible(soup):

    bloques = []

    for elemento in soup.find_all(string=True):

        padre = elemento.parent.name

        if padre in {
            "script",
            "style",
            "meta",
            "head",
            "noscript"
        }:
            continue

        texto = elemento.strip()

        if texto:
            bloques.append(texto)

    return " ".join(bloques)


def normalizar(texto):

    texto = texto.lower()

    texto = re.sub(
        r"\s+",
        " ",
        texto
    )

    return texto


def calcular_estimulo(
    texto,
    palabras
):

    score = 0

    encontrados = []

    for palabra in palabras:

        ocurrencias = texto.count(
            palabra.lower()
        )

        if ocurrencias > 0:

            encontrados.append({
                "termino": palabra,
                "ocurrencias": ocurrencias
            })

            score += ocurrencias

    return score, encontrados


def analizar_estimulos(texto):

    resultados = {}

    total = 0

    for categoria, palabras in ESTIMULOS.items():

        score, encontrados = calcular_estimulo(
            texto,
            palabras
        )

        resultados[categoria] = {
            "score": score,
            "hallazgos": encontrados
        }

        total += score

    if total == 0:
        total = 1

    for categoria in resultados:

        valor = resultados[categoria]["score"]

        porcentaje = round(
            (valor / total) * 100,
            2
        )

        resultados[categoria]["porcentaje"] = porcentaje

    return resultados


def detectar_estimulo_dominante(
    resultados
):

    mejor = None

    mejor_score = -1

    for categoria, datos in resultados.items():

        if datos["score"] > mejor_score:

            mejor_score = datos["score"]

            mejor = categoria

    return mejor


def construir_huella(
    resultados
):

    vector = {}

    for categoria, datos in resultados.items():

        vector[categoria] = datos["porcentaje"]

    return vector


def generar_estimulos(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    texto = extraer_texto_visible(
        soup
    )

    texto = normalizar(
        texto
    )

    resultados = analizar_estimulos(
        texto
    )

    dominante = detectar_estimulo_dominante(
        resultados
    )

    huella = construir_huella(
        resultados
    )

    return {
        "estimulos": resultados,
        "dominante": dominante,
        "huella": huella
    }


