def registrar_hipotesis(
    hipotesis,
    confianza,
    categoria,
    titulo,
    razonamiento
):

    try:

        confianza = int(
            confianza
        )

    except Exception:

        confianza = 0

    confianza = max(
        0,
        min(
            confianza,
            100
        )
    )

    categoria = str(
        categoria
    ).strip()

    titulo = str(
        titulo
    ).strip()

    razonamiento = str(
        razonamiento
    ).strip()

    if not titulo:

        return

    if not razonamiento:

        return

    hipotesis.append({

        "confianza": confianza,

        "categoria": categoria,

        "titulo": titulo,

        "razonamiento": razonamiento

    })


def inferir_orientacion(
    origen,
    hipotesis
):

    narrativa = str(
        origen.get(
            "narrativa",
            ""
        )
    ).lower()

    proposito = str(
        origen.get(
            "proposito",
            ""
        )
    ).lower()

    if (

        narrativa == "comercial"

        and

        proposito in (
            "venta",
            "captacion",
            "marketing"
        )

    ):

        registrar_hipotesis(

            hipotesis,

            92,

            "orientacion",

            "orientacion_comercial",

            "Narrativa y proposito convergen hacia actividades de promocion o captacion."

        )

    elif narrativa == "comercial":

        registrar_hipotesis(

            hipotesis,

            80,

            "orientacion",

            "orientacion_comercial",

            "La narrativa observada presenta rasgos asociados a comunicacion comercial."

        )

    if (

        narrativa == "educativa"

        and

        proposito in (
            "documentacion",
            "aprendizaje",
            "formacion"
        )

    ):

        registrar_hipotesis(

            hipotesis,

            92,

            "orientacion",

            "orientacion_educativa",

            "La narrativa y el proposito muestran una intencion consistente de transferencia de conocimiento."

        )

    elif narrativa == "educativa":

        registrar_hipotesis(

            hipotesis,

            80,

            "orientacion",

            "orientacion_educativa",

            "La narrativa observada contiene patrones propios de contenido formativo."

        )

    if proposito == "documentacion_tecnica":

        registrar_hipotesis(

            hipotesis,

            90,

            "orientacion",

            "orientacion_tecnica",

            "La arquitectura observada prioriza organizacion documental y consulta tecnica."

        )

def inferir_madurez(
    ausencias,
    hipotesis
):

    try:

        score = int(

            ausencias.get(
                "indice_madurez",
                0
            )

        )

    except Exception:

        score = 0

    hallazgos = ausencias.get(
        "hallazgos",
        []
    )

    total_ausencias = len(
        hallazgos
    )

    if score >= 85:

        registrar_hipotesis(

            hipotesis,

            85,

            "madurez",

            "presencia_web_madura",

            "La arquitectura observada mantiene una baja densidad de ausencias relevantes."

        )

    elif score >= 60:

        registrar_hipotesis(

            hipotesis,

            75,

            "madurez",

            "presencia_web_intermedia",

            "La estructura presenta una madurez funcional aunque conserva elementos pendientes de consolidacion."

        )

    else:

        registrar_hipotesis(

            hipotesis,

            70,

            "madurez",

            "presencia_web_en_desarrollo",

            "Las ausencias acumuladas sugieren una presencia digital aun en construccion."

        )

    if total_ausencias >= 8:

        registrar_hipotesis(

            hipotesis,

            78,

            "madurez",

            "fragmentacion_arquitectonica",

            "La cantidad de ausencias observadas indica posibles vacios estructurales distribuidos en multiples capas."

        )


def inferir_visibilidad(
    osint,
    hipotesis
):

    try:

        score = int(

            osint.get(
                "visibilidad",
                0
            )

        )

    except Exception:

        score = 0

    correos = len(
        osint.get(
            "correos",
            []
        )
    )

    telefonos = len(
        osint.get(
            "telefonos",
            []
        )
    )

    dominios = len(
        osint.get(
            "dominios",
            []
        )
    )

    redes = len(
        osint.get(
            "redes",
            {}
        )
    )

    señales = (

        correos +

        telefonos +

        dominios +

        redes

    )

    if score >= 70:

        registrar_hipotesis(

            hipotesis,

            80,

            "visibilidad",

            "alta_presencia_publica",

            "La convergencia de múltiples señales públicas sugiere una presencia digital ampliamente observable."

        )

    elif score >= 40:

        registrar_hipotesis(

            hipotesis,

            70,

            "visibilidad",

            "presencia_publica_moderada",

            "Se identifican canales públicos consistentes aunque con una exposición limitada."

        )

    else:

        registrar_hipotesis(

            hipotesis,

            60,

            "visibilidad",

            "presencia_publica_reducida",

            "La cantidad de señales públicas observables es relativamente baja."

        )

    if señales >= 15:

        registrar_hipotesis(

            hipotesis,

            78,

            "visibilidad",

            "ecosistema_digital_extenso",

            "La cantidad de entidades observadas sugiere una presencia distribuida en múltiples puntos públicos."

        )

    elif señales <= 3:

        registrar_hipotesis(

            hipotesis,

            72,

            "visibilidad",

            "huella_publica_limitada",

            "Las señales observadas indican una exposición digital contenida o poco distribuida."

        )


def inferir_estimulos(
    estimulos,
    hipotesis
):

    dominante = str(

        estimulos.get(
            "dominante",
            ""
        )

    ).lower().strip()

    mapa = estimulos.get(
        "huella",
        {}
    )

    autoridad = mapa.get(
        "autoridad",
        0
    )

    confianza = mapa.get(
        "confianza",
        0
    )

    prueba_social = mapa.get(
        "prueba_social",
        0
    )

    urgencia = mapa.get(
        "urgencia",
        0
    )

    if dominante == "autoridad":

        registrar_hipotesis(

            hipotesis,

            min(
                95,
                60 + autoridad // 2
            ),

            "estimulos",

            "busqueda_de_credibilidad",

            "La estrategia comunicativa parece apoyarse en experiencia, conocimiento o legitimidad percibida."

        )

    if dominante == "confianza":

        registrar_hipotesis(

            hipotesis,

            min(
                95,
                60 + confianza // 2
            ),

            "estimulos",

            "busqueda_de_confianza",

            "La narrativa observada intenta reducir incertidumbre mediante señales de transparencia o seguridad."

        )

    if dominante == "prueba_social":

        registrar_hipotesis(

            hipotesis,

            min(
                95,
                60 + prueba_social // 2
            ),

            "estimulos",

            "validacion_social",

            "La comunicación parece reforzarse mediante referencias externas o evidencia social."

        )

    if urgencia >= 50:

        registrar_hipotesis(

            hipotesis,

            min(
                90,
                50 + urgencia // 2
            ),

            "estimulos",

            "presion_temporal",

            "Se detectan señales orientadas a acelerar decisiones mediante referencias temporales."

        )

    if (

        autoridad >= 60

        and

        confianza >= 60

    ):

        registrar_hipotesis(

            hipotesis,

            85,

            "estimulos",

            "credibilidad_construida",

            "Las señales de autoridad y confianza aparecen de forma simultánea y consistente."

        )

    if (

        prueba_social >= 60

        and

        confianza >= 60

    ):

        registrar_hipotesis(

            hipotesis,

            82,

            "estimulos",

            "validacion_colectiva",

            "La narrativa combina evidencia social con mecanismos de generación de confianza."

        )


def inferir_arquitectura(
    origen,
    hipotesis
):

    navegacion = origen.get(
        "navegacion",
        []
    )

    if not isinstance(
        navegacion,
        list
    ):

        navegacion = []

    menu = " ".join(

        str(item)

        for item in navegacion

    ).lower()

    # ===================================
    # CONTENIDO
    # ===================================

    if any(

        palabra in menu

        for palabra in (

            "blog",
            "articulos",
            "noticias",
            "recursos",
            "contenido"

        )

    ):

        registrar_hipotesis(

            hipotesis,

            75,

            "arquitectura",

            "estrategia_de_contenido",

            "La navegación sugiere una arquitectura que favorece publicación, actualización o distribución de conocimiento."

        )

    # ===================================
    # CONTACTO
    # ===================================

    if any(

        palabra in menu

        for palabra in (

            "contacto",
            "contact",
            "soporte",
            "support",
            "ayuda"

        )

    ):

        registrar_hipotesis(

            hipotesis,

            70,

            "arquitectura",

            "apertura_comunicacional",

            "La estructura incorpora puntos visibles de interacción entre visitantes y organización."

        )

    # ===================================
    # SERVICIOS
    # ===================================

    if any(

        palabra in menu

        for palabra in (

            "servicios",
            "services",
            "soluciones",
            "solutions"

        )

    ):

        registrar_hipotesis(

            hipotesis,

            72,

            "arquitectura",

            "orientacion_a_servicios",

            "La navegación prioriza la presentación de capacidades, soluciones o propuestas de valor."

        )

    # ===================================
    # DOCUMENTACION
    # ===================================

    if any(

        palabra in menu

        for palabra in (

            "docs",
            "documentacion",
            "api",
            "developer"

        )

    ):

        registrar_hipotesis(

            hipotesis,

            82,

            "arquitectura",

            "arquitectura_documental",

            "La organización observada favorece consulta técnica, referencia o documentación estructurada."

        )


def inferir_consistencia(
    origen,
    ausencias,
    hipotesis
):

    try:

        confianza = int(
            origen.get(
                "confianza",
                0
            )
        )

    except Exception:

        confianza = 0

    try:

        madurez = int(
            ausencias.get(
                "indice_madurez",
                0
            )
        )

    except Exception:

        madurez = 0

    diferencia = abs(
        confianza - madurez
    )

    promedio = (

        confianza +

        madurez

    ) / 2

    if diferencia <= 10 and promedio >= 75:

        registrar_hipotesis(

            hipotesis,

            85,

            "consistencia",

            "alineacion_estructural",

            "La identidad proyectada y la madurez observada muestran una convergencia sólida."

        )

    elif diferencia <= 20:

        registrar_hipotesis(

            hipotesis,

            75,

            "consistencia",

            "estructura_consistente",

            "La arquitectura mantiene una relación razonablemente estable entre percepción y estructura."

        )

    else:

        registrar_hipotesis(

            hipotesis,

            65,

            "consistencia",

            "estructura_dispersa",

            "Existen diferencias relevantes entre la imagen proyectada y la madurez inferida."

        )


def ordenar_hipotesis(
    hipotesis
):

    hipotesis_validas = []

    for item in hipotesis:

        if not isinstance(
            item,
            dict
        ):
            continue

        confianza = item.get(
            "confianza",
            0
        )

        try:

            confianza = int(
                confianza
            )

        except Exception:

            confianza = 0

        item["confianza"] = max(
            0,
            min(
                confianza,
                100
            )
        )

        hipotesis_validas.append(
            item
        )

    return sorted(

        hipotesis_validas,

        key=lambda item: item.get(
            "confianza",
            0
        ),

        reverse=True

    )


def construir_matriz(
    hipotesis
):

    matriz = {}

    for item in hipotesis:

        categoria = str(

            item.get(
                "categoria",
                "desconocida"
            )

        ).strip().lower()

        confianza = item.get(
            "confianza",
            0
        )

        try:

            confianza = int(
                confianza
            )

        except Exception:

            confianza = 0

        if categoria not in matriz:

            matriz[categoria] = {

                "cantidad": 0,

                "confianza_total": 0,

                "confianza_media": 0

            }

        matriz[categoria][
            "cantidad"
        ] += 1

        matriz[categoria][
            "confianza_total"
        ] += confianza

    for categoria in matriz:

        cantidad = matriz[categoria][
            "cantidad"
        ]

        total = matriz[categoria][
            "confianza_total"
        ]

        matriz[categoria][
            "confianza_media"
        ] = round(
            total / cantidad,
            2
        )

    return matriz


def generar_inferencia(
    origen,
    estimulos,
    osint,
    ausencias
):

    hipotesis = []

    # ===================================
    # CAPA 1: ORIENTACIÓN
    # ===================================

    try:

        inferir_orientacion(
            origen,
            hipotesis
        )

    except Exception:

        pass

    # ===================================
    # CAPA 2: MADUREZ ESTRUCTURAL
    # ===================================

    try:

        inferir_madurez(
            ausencias,
            hipotesis
        )

    except Exception:

        pass

    # ===================================
    # CAPA 3: VISIBILIDAD OSINT
    # ===================================

    try:

        inferir_visibilidad(
            osint,
            hipotesis
        )

    except Exception:

        pass

    # ===================================
    # CAPA 4: ESTÍMULOS
    # ===================================

    try:

        inferir_estimulos(
            estimulos,
            hipotesis
        )

    except Exception:

        pass

    # ===================================
    # CAPA 5: ARQUITECTURA
    # ===================================

    try:

        inferir_arquitectura(
            origen,
            hipotesis
        )

    except Exception:

        pass

    # ===================================
    # CAPA 6: CONSISTENCIA GLOBAL
    # ===================================

    try:

        inferir_consistencia(
            origen,
            ausencias,
            hipotesis
        )

    except Exception:

        pass

    # ===================================
    # POST-PROCESO INFERENCIAL
    # ===================================

    hipotesis = ordenar_hipotesis(
        hipotesis
    )

    matriz = construir_matriz(
        hipotesis
    )

    return {

        "hipotesis": hipotesis,

        "matriz": matriz,

        "total": len(
            hipotesis
        )

    }


