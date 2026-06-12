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


def observar_h1(soup):

    elementos = []

    h1_tags = soup.find_all("h1")

    for tag in h1_tags:

        # extracción segura + limpieza consistente
        texto = limpiar(tag.get_text(strip=True))

        # validación más explícita y robusta
        if texto and isinstance(texto, str):
            elementos.append(texto)

    return elementos


def observar_h2(soup):

    elementos = []

    h2_tags = soup.find_all("h2")

    for tag in h2_tags:

        texto = limpiar(tag.get_text(strip=True))

        if texto and isinstance(texto, str):
            elementos.append(texto)

    return elementos


def observar_cta(soup):

    palabras = {
        "comprar", "contacto", "contactar", "registrarse",
        "registro", "empezar", "comenzar", "probar",
        "solicitar", "cotizar", "suscribirse", "agendar"
    }

    encontrados = []

    for enlace in soup.find_all("a"):

        texto = limpiar(enlace.get_text(strip=True)).lower()

        if not texto:
            continue

        if any(palabra in texto for palabra in palabras):
            encontrados.append(texto)

    return encontrados


def observar_formularios(soup):

    forms = soup.find_all("form")

    resultado = {
        "total": len(forms),
        "login": 0,
        "contacto": 0,
        "registro": 0,
        "pago": 0,
        "otros": 0,
        "detalles": []  # opcional para expansión futura
    }

    for form in forms:

        texto = limpiar(form.get_text(" ", strip=True)).lower()

        inputs = form.find_all(["input", "textarea", "select"])

        # -------------------------
        # DETECCIÓN DE TIPO
        # -------------------------
        if any(k in texto for k in ["login", "iniciar", "entrar", "password", "contraseña"]):
            resultado["login"] += 1
            tipo = "login"

        elif any(k in texto for k in ["contacto", "mensaje", "escribenos", "correo"]):
            resultado["contacto"] += 1
            tipo = "contacto"

        elif any(k in texto for k in ["registro", "registrarse", "crear cuenta", "sign up"]):
            resultado["registro"] += 1
            tipo = "registro"

        elif any(k in texto for k in ["pago", "checkout", "tarjeta", "billing", "factura"]):
            resultado["pago"] += 1
            tipo = "pago"

        else:
            resultado["otros"] += 1
            tipo = "otros"

        # -------------------------
        # METADATOS (HOOKS FUTUROS)
        # -------------------------
        resultado["detalles"].append({
            "tipo": tipo,
            "inputs": len(inputs),
            "has_password": bool(form.find("input", {"type": "password"})),
            "has_email": bool(form.find("input", {"type": "email"}))
        })

    # IMPORTANTE:
    # siempre devolver INT compatible con el resto del sistema
    return resultado["total"]


def observar_bloques(soup):

    tipos = {
        "section": "estructura_general",
        "article": "contenido_principal",
        "main": "núcleo_documento",
        "aside": "contenido_secundario",
        "header": "cabecera",
        "footer": "pie_pagina",
        "nav": "navegación"
    }

    resultado = {
        "estructura": {},
        "total_bloques": 0,
        "score_estructura": 0,
        "perfil_pagina": "desconocido"
    }

    total = 0

    for tag, rol in tipos.items():

        elementos = soup.find_all(tag)
        cantidad = len(elementos)

        resultado["estructura"][tag] = {
            "cantidad": cantidad,
            "rol": rol
        }

        total += cantidad

    # -----------------------------
    # TOTAL DE BLOQUES
    # -----------------------------
    resultado["total_bloques"] = total

    # -----------------------------
    # SCORE ESTRUCTURAL (heurístico)
    # -----------------------------
    score = 0

    if resultado["estructura"]["main"]["cantidad"] > 0:
        score += 30

    if resultado["estructura"]["article"]["cantidad"] > 0:
        score += 20

    if resultado["estructura"]["header"]["cantidad"] > 0:
        score += 10

    if resultado["estructura"]["nav"]["cantidad"] > 0:
        score += 10

    if resultado["estructura"]["footer"]["cantidad"] > 0:
        score += 10

    if resultado["estructura"]["section"]["cantidad"] > 2:
        score += 20

    resultado["score_estructura"] = score

    # -----------------------------
    # INFERENCIA DE TIPO DE PÁGINA
    # -----------------------------
    if score >= 70:
        resultado["perfil_pagina"] = "estructura_optimizada"
    elif score >= 40:
        resultado["perfil_pagina"] = "estructura_media"
    else:
        resultado["perfil_pagina"] = "estructura_baja"

    return resultado


def detectar_ruta_atencion(h1, h2, ctas, formularios):

    resultado = {
        "etapas": [],
        "score_intencion": 0,
        "nivel_intencion": "bajo",
        "tipo_flujo": "informativo"
    }

    # -------------------------
    # CAPA 1: ATRACCIÓN (H1)
    # -------------------------
    if h1:
        resultado["etapas"].append("atraccion")
        resultado["score_intencion"] += 20

    # -------------------------
    # CAPA 2: EXPLICACIÓN (H2)
    # -------------------------
    if h2:
        resultado["etapas"].append("contexto")
        resultado["score_intencion"] += 15

    # -------------------------
    # CAPA 3: INTENCIÓN DE ACCIÓN (CTA)
    # -------------------------
    if ctas:
        resultado["etapas"].append("accion")
        resultado["score_intencion"] += 35

    # -------------------------
    # CAPA 4: CONVERSIÓN (FORMULARIOS)
    # -------------------------
    if formularios and formularios > 0:
        resultado["etapas"].append("conversion")
        resultado["score_intencion"] += 40

    # -------------------------
    # CLASIFICACIÓN DE INTENCIÓN
    # -------------------------
    score = resultado["score_intencion"]

    if score >= 80:
        resultado["nivel_intencion"] = "alto"
        resultado["tipo_flujo"] = "conversion_directa"

    elif score >= 50:
        resultado["nivel_intencion"] = "medio"
        resultado["tipo_flujo"] = "consideracion"

    else:
        resultado["nivel_intencion"] = "bajo"
        resultado["tipo_flujo"] = "informativo"

    return resultado


def calcular_densidad_atencion(h1, h2, ctas, formularios):

    # -----------------------------
    # MÉTRICAS BASE
    # -----------------------------
    h1_count = len(h1) if h1 else 0
    h2_count = len(h2) if h2 else 0
    cta_count = len(ctas) if ctas else 0
    form_count = formularios if formularios else 0

    # -----------------------------
    # SCORE BASE
    # -----------------------------
    score = (
        h1_count * 20 +
        h2_count * 5 +
        cta_count * 10 +
        form_count * 15
    )

    # -----------------------------
    # CAPA DE INTELIGENCIA (AJUSTES)
    # -----------------------------

    # saturación de CTA (exceso = ruido)
    if cta_count > 5:
        score -= (cta_count - 5) * 3

    # falta de estructura principal
    if h1_count == 0:
        score -= 15

    # exceso de formularios (fricción)
    if form_count > 2:
        score -= (form_count - 2) * 10

    # contenido sin jerarquía
    if h1_count and h2_count == 0:
        score -= 5

    # -----------------------------
    # NORMALIZACIÓN
    # -----------------------------
    score = max(0, min(score, 100))

    # -----------------------------
    # INTERPRETACIÓN INTELIGENTE
    # -----------------------------
    if score >= 80:
        nivel = "alta_atencion_optima"
    elif score >= 50:
        nivel = "atencion_balanceada"
    elif score >= 25:
        nivel = "atencion_fragmentada"
    else:
        nivel = "baja_atencion_confusa"

    # -----------------------------
    # RESULTADO FINAL
    # -----------------------------
    return {
        "score_atencion": score,
        "nivel": nivel,
        "estructura": {
            "h1": h1_count,
            "h2": h2_count,
            "ctas": cta_count,
            "formularios": form_count
        }
    }


def clasificar_enfoque(ctas, formularios):

    cta_count = len(ctas) if ctas else 0
    form_count = formularios if formularios else 0

    if form_count > 0 and cta_count > 0:
        return "orientado_a_conversion"

    if cta_count > 0:
        return "orientado_a_accion"

    return "orientado_a_informacion"

def calcular_coherencia(h1, h2):

    h1_count = len(h1) if h1 else 0
    h2_count = len(h2) if h2 else 0

    if h1_count == 0:
        return 30

    if h2_count >= 2:
        return 90

    if h2_count == 1:
        return 70

    return 50



def generar_cognicion(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    # =====================================
    # OBSERVACIÓN PRIMARIA
    # =====================================

    h1_data = observar_h1(soup)

    h2_data = observar_h2(soup)

    ctas_data = observar_cta(soup)

    formularios_data = observar_formularios(soup)

    bloques = observar_bloques(soup)

    # =====================================
    # COMPATIBILIDAD
    # =====================================

    h1 = (
        h1_data.get("total", 0)
        if isinstance(h1_data, dict)
        else h1_data
    )

    h2 = (
        h2_data.get("total", 0)
        if isinstance(h2_data, dict)
        else h2_data
    )

    ctas = (
        ctas_data.get("items", [])
        if isinstance(ctas_data, dict)
        else ctas_data
    )

    formularios = (
        formularios_data.get("total", 0)
        if isinstance(formularios_data, dict)
        else formularios_data
    )

    # =====================================
    # RUTA DE ATENCIÓN
    # =====================================

    ruta = detectar_ruta_atencion(
        h1,
        h2,
        ctas,
        formularios
    )

    densidad = calcular_densidad_atencion(
        h1,
        h2,
        ctas,
        formularios
    )

    # =====================================
    # ENFOQUE COGNITIVO
    # =====================================

    enfoque = clasificar_enfoque(
        ctas,
        formularios
    )

    coherencia = calcular_coherencia(
        h1,
        h2
    )

    # =====================================
    # MÉTRICAS FORENSES
    # =====================================

    metricas = {

        "cta_total": len(ctas),

        "formularios": formularios,

        "h1": h1,

        "h2": h2,

        "bloques": bloques.get(
            "total_bloques",
            0
        ),
        "score_estrctura": bloques.get(
            "score_estructura",
            0
        )

        if isinstance(
            bloques,
            dict
        )

        else 0
    }

    # =====================================
    # SALIDA UNIFICADA
    # =====================================

    return {

        "ruta": ruta,

        "enfoque": enfoque,

        "coherencia": coherencia,

        "densidad": densidad.get(
            "score_atencion",
            0
        ),

        "nivel_atencion": densidad.get(
            "nivel",
            "-"
        ),

        "estructura_atencion": densidad.get(
            "estructura",
            {}
        ),

        "h1": h1,

        "h2": h2,

        "ctas": ctas,

        "formularios": formularios,

        "bloques": bloques

}


