import os
import time
import traceback
import requests

from renderer import (
    titulo,
    panel_adn,
    panel_origen,
    panel_estimulos,
    panel_osint,
    panel_forensia,
    panel_ausencias,
    panel_cognicion,
    panel_inferencia
)

from origen import generar_origen
from estimulos import generar_estimulos
from osint import generar_osint
from forensia import generar_forensia
from ausencias import generar_ausencias
from cognicion import generar_cognicion
from inferencia import generar_inferencia


VERSION = "2.0"


def limpiar():

    os.system(
        "cls" if os.name == "nt" else "clear"
    )


def efecto(texto):

    for caracter in texto:

        print(
            caracter,
            end="",
            flush=True
        )

        time.sleep(0.003)

    print()


def normalizar_url(url):

    url = url.strip()

    if not url.startswith(
        (
            "http://",
            "https://"
        )
    ):

        url = "https://" + url

    return url


def obtener_html(url):

    url = normalizar_url(url)

    respuesta = requests.get(
        url,
        timeout=20
    )

    respuesta.raise_for_status()

    return respuesta.text


def ejecutar_motores(html):

    resultado = {}

    efecto(
        "[ORIGEN] Interpretando identidad..."
    )

    resultado["origen"] = generar_origen(
        html
    )

    efecto(
        "[ESTIMULOS] Leyendo señales..."
    )

    resultado["estimulos"] = generar_estimulos(
        html
    )

    efecto(
        "[OSINT] Organizando exposición visible..."
    )

    resultado["osint"] = generar_osint(
        html
    )

    efecto(
        "[FORENSIA] Analizando huella documental..."
    )

    resultado["forensia"] = generar_forensia(
        html
    )

    efecto(
        "[AUSENCIAS] Buscando vacíos..."
    )

    resultado["ausencias"] = generar_ausencias(
        html
    )

    efecto(
        "[COGNICION] Construyendo mapa..."
    )

    resultado["cognicion"] = generar_cognicion(
        html
    )

    efecto(
        "[INFERENCIA] Correlacionando observaciones..."
    )

    resultado["inferencia"] = generar_inferencia(
        resultado["origen"],
        resultado["estimulos"],
        resultado["osint"],
        resultado["ausencias"]
    )

    return resultado


def renderizar(resultado):

    limpiar()


    panel_adn(
        resultado["origen"],
        resultado["estimulos"],
        resultado["ausencias"],
        resultado["cognicion"]
    )

    panel_origen(
        resultado["origen"]
    )

    panel_estimulos(
        resultado["estimulos"]
    )

    panel_osint(
        resultado["osint"]
    )

    panel_forensia(
        resultado["forensia"]
    )

    panel_cognicion(
        resultado["cognicion"]
    )

    panel_ausencias(
        resultado["ausencias"]
    )

    panel_inferencia(
        resultado["inferencia"]
    )


def ejecutar(url, modo_visual=True):

    limpiar()

    efecto("[DEVORIGENX] Iniciando observación...")

    html = obtener_html(url)

    resultado = ejecutar_motores(html)

    if modo_visual:
        renderizar(resultado)

    return resultado


def main():

    limpiar()

    titulo()

    while True:

        try:

            print()

            url = input(
                "DevOrigenX > "
            ).strip()

            if not url:

                continue

            ejecutar(
                url
            )

        except KeyboardInterrupt:

            print()
            print(
                "Sesion finalizada."
            )

            break

        except Exception as e:

            print()
            print(
                f"Error: {e}"
            )
            print()

            traceback.print_exc()


if __name__ == "__main__":

    main()