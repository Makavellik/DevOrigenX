from rich.console import Console
import os
import threading
import psutil
import time
import random



console = Console()


def linea():

    console.print(
        "═" * console.width,
        style="bright_black"
    )



# -----------------------------
# CONFIGURACIÓN DEL SISTEMA
# -----------------------------


RUNNING = True

NEON_COLORS = [
    "\033[96m",
    "\033[95m",
    "\033[94m",
    "\033[92m",
    "\033[97m"
]

RESET = "\033[0m"

CPU_USAGE = 0

LINES = [
    "DEVORIGENX",
    "OBSERVATION CORE",
    "WILLIAM AYALA",
    "BYMAKAVELIW",
    "REALITY IS INTERPRETED DATA"
]


# ----------------------------------
# CPU
# ----------------------------------

def monitor_cpu():

    global CPU_USAGE

    while RUNNING:

        try:

            CPU_USAGE = int(
                psutil.cpu_percent(
                    interval=0.5
                )
            )

        except:

            CPU_USAGE = 0


# ----------------------------------
# RENDER
# ----------------------------------

def render_loop():

    global RUNNING

    while RUNNING:

        color = random.choice(
            NEON_COLORS
        )

        os.system(
            "cls"
            if os.name == "nt"
            else "clear"
        )

        print()

        print(
            color +
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            + RESET
        )

        print()

        for line in LINES:

            marker = random.choice(
                [
                    "●",
                    "◉",
                    "○",
                    "◈"
                ]
            )

            print(
                color +
                f"{marker} {line}"
                + RESET
            )

        print()

        print(
            color +
            f"CPU SIGNAL : {CPU_USAGE}%"
            + RESET
        )

        print()

        print(
            color +
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            + RESET
        )

        print()
        print(
            "Presiona ENTER para acceder..."
        )

        time.sleep(
            0.25
        )


# ----------------------------------
# TITULO
# ----------------------------------

def titulo():

    global RUNNING

    RUNNING = True

    cpu_thread = threading.Thread(
        target=monitor_cpu,
        daemon=True
    )

    render_thread = threading.Thread(
        target=render_loop,
        daemon=True
    )

    cpu_thread.start()

    render_thread.start()

    input()

    RUNNING = False

    render_thread.join(
        timeout=1
    )

    os.system(
        "cls"
        if os.name == "nt"
        else "clear"
    )

    console.print()

    console.print(
        "[bold bright_cyan]William Ayala[/bold bright_cyan]"
    )

    console.print(
        "[bold bright_magenta]ByMakaveliW[/bold bright_magenta]"
    )

    console.print()

    time.sleep(
        1
    )

def barra(valor):

    valor = max(
        0,
        min(
            100,
            int(valor)
        )
    )

    bloques = int(valor / 5)

    return (
        "█" * bloques
        + "░" * (20 - bloques)
    )


def seccion(nombre, color):

    console.print()

    console.print(
        "═" * 80,
        style=f"bold {color}"
    )

    console.print(
        f" {nombre}",
        style=f"bold {color}"
    )

    console.print(
        "═" * 80,
        style=f"bold {color}"
    )

    console.print()


def panel_adn(

    origen,
    estimulos,
    ausencias,
    cognicion

):

    seccion(
        "ADN DIGITAL",
        "bright_cyan"
    )

    identidad = origen.get(
        "confianza",
        0
    )

    madurez = ausencias.get(
        "indice_madurez",
        0
    )

    coherencia = cognicion.get(
        "coherencia",
        0
    )

    densidad = cognicion.get(
        "densidad",
        0
    )

    try:
        identidad = int(identidad)
    except Exception:
        identidad = 0

    try:
        madurez = int(madurez)
    except Exception:
        madurez = 0

    try:
        coherencia = int(coherencia)
    except Exception:
        coherencia = 0

    try:
        densidad = int(densidad)
    except Exception:
        densidad = 0

    # =====================================
    # NUCLEO ADN
    # =====================================

    metricas = [

        ("IDENTIDAD", identidad),

        ("MADUREZ", madurez),

        ("COHERENCIA", coherencia),

        ("DENSIDAD", densidad)

    ]

    for nombre, valor in metricas:

        console.print(

            f"{nombre:<12} "
            f"{barra(valor)} "
            f"{valor}%"

        )

    console.print()

    # =====================================
    # PERFIL ADN
    # =====================================

    promedio = int(

        (
            identidad +
            madurez +
            coherencia +
            densidad
        ) / 4

    )

    console.print(
        "[bold cyan]PERFIL GENÉTICO DIGITAL[/bold cyan]"
    )

    console.print(
        f"  Índice global : {promedio}%"
    )

    # =====================================
    # IDENTIDAD
    # =====================================

    if identidad >= 80:

        identidad_txt = "Identidad definida"

    elif identidad >= 60:

        identidad_txt = "Identidad parcialmente definida"

    else:

        identidad_txt = "Identidad difusa"

    console.print(
        f"  • {identidad_txt}"
    )

    # =====================================
    # MADUREZ
    # =====================================

    if madurez >= 80:

        madurez_txt = "Arquitectura madura"

    elif madurez >= 60:

        madurez_txt = "Madurez intermedia"

    else:

        madurez_txt = "Madurez limitada"

    console.print(
        f"  • {madurez_txt}"
    )

    # =====================================
    # COHERENCIA
    # =====================================

    if coherencia >= 80:

        coherencia_txt = "Narrativa consistente"

    elif coherencia >= 60:

        coherencia_txt = "Consistencia moderada"

    else:

        coherencia_txt = "Fragmentación narrativa"

    console.print(
        f"  • {coherencia_txt}"
    )

    # =====================================
    # DENSIDAD
    # =====================================

    if densidad >= 80:

        densidad_txt = "Alta complejidad estructural"

    elif densidad >= 60:

        densidad_txt = "Complejidad media"

    else:

        densidad_txt = "Estructura simple"

    console.print(
        f"  • {densidad_txt}"
    )

    console.print()

    # =====================================
    # LECTURA FINAL
    # =====================================

    if promedio >= 85:

        lectura = (
            "Ecosistema sólido, consistente "
            "y altamente definido."
        )

    elif promedio >= 70:

        lectura = (
            "Ecosistema estable con señales "
            "claras de organización."
        )

    elif promedio >= 50:

        lectura = (
            "Ecosistema funcional con "
            "áreas de mejora visibles."
        )

    else:

        lectura = (
            "Estructura poco consolidada "
            "y con baja definición."
        )

    console.print(
        "[bold cyan]LECTURA ADN[/bold cyan]"
    )

    console.print(
        f"  {lectura}"
    )

    console.print()

def panel_origen(data):

    seccion(
        "ORIGEN",
        "cyan"
    )

    console.print(
        f"[bold]IDENTIDAD[/bold]\n"
        f"  {data.get('identidad','desconocida')}"
    )

    console.print()

    console.print(
        f"[bold]PROPOSITO[/bold]\n"
        f"  {data.get('proposito','indeterminado')}"
    )

    console.print()

    console.print(
        f"[bold]NARRATIVA[/bold]\n"
        f"  {data.get('narrativa','sin datos')}"
    )

    palabras = data.get(
        "palabras_clave",
        []
    )

    if palabras:

        console.print()

        console.print(
            "[bold]PALABRAS RELEVANTES[/bold]"
        )

        for palabra in palabras[:20]:

            console.print(
                f"  • {palabra}"
            )

    entidades = data.get(
        "entidades",
        []
    )

    if entidades:

        console.print()

        console.print(
            "[bold]ENTIDADES OBSERVADAS[/bold]"
        )

        for entidad in entidades[:20]:

            console.print(
                f"  • {entidad}"
            )


def panel_estimulos(data):

    seccion(
        "ESTIMULOS",
        "magenta"
    )

    huella = data.get(
        "huella",
        {}
    )

    if not huella:

        console.print(
            "Sin datos."
        )

        return

    for nombre, valor in sorted(
        huella.items(),
        key=lambda x: x[1],
        reverse=True
    ):

        console.print(
            f"{nombre:<25} "
            f"{barra(valor)} "
            f"{valor}"
        )


def panel_osint(data):

    seccion(
        "OSINT",
        "green"
    )

    correos_data = data.get(
        "correos",
        {}
    )

    telefonos_data = data.get(
        "telefonos",
        {}
    )

    dominios = data.get(
        "dominios",
        []
    )

    redes = data.get(
        "redes",
        {}
    )

    metricas = data.get(
        "metricas",
        {}
    )

    meta_enlaces = data.get(
        "meta_enlaces",
        {}
    )

    resumen = data.get(
        "resumen",
        ""
    )

    correos = correos_data.get(
        "items",
        []
    )

    telefonos = telefonos_data.get(
        "items",
        []
    )

    # =====================================
    # RESUMEN GLOBAL
    # =====================================

    console.print(
        f"Correos    : {metricas.get('correos', len(correos))}"
    )

    console.print(
        f"Telefonos  : {metricas.get('telefonos', len(telefonos))}"
    )

    console.print(
        f"Dominios   : {metricas.get('dominios', len(dominios))}"
    )

    console.print(
        f"Redes      : {metricas.get('redes', 0)}"
    )

    console.print(
        f"Enlaces    : {metricas.get('enlaces', 0)}"
    )

    console.print()

    # =====================================
    # CORREOS
    # =====================================

    if correos:

        console.print(
            "[bold green]INTELIGENCIA DE CORREOS[/bold green]"
        )

        console.print(
            f"Total observados : {correos_data.get('total', len(correos))}"
        )

        console.print()

        for correo in correos[:15]:

            console.print(
                f"  ✉ {correo}"
            )

        if len(correos) > 15:

            console.print(
                f"  ... +{len(correos)-15}"
            )

        dominios_correo = correos_data.get(
            "dominios",
            {}
        )

        if dominios_correo:

            console.print()

            console.print(
                "[cyan]DOMINIOS OBSERVADOS[/cyan]"
            )

            for dominio, cantidad in list(

                dominios_correo.items()

            )[:10]:

                console.print(
                    f"  {dominio:<35} {cantidad}"
                )

        roles = correos_data.get(
            "roles",
            {}
        )

        if roles:

            console.print()

            console.print(
                "[cyan]ROLES DETECTADOS[/cyan]"
            )

            for rol, cantidad in roles.items():

                if cantidad:

                    console.print(
                        f"  {rol:<15} {cantidad}"
                    )

        console.print()

    # =====================================
    # TELEFONOS
    # =====================================

    if telefonos:

        console.print(
            "[bold green]INTELIGENCIA TELEFONICA[/bold green]"
        )

        for telefono in telefonos[:15]:

            console.print(
                f"  ☎ {telefono}"
            )

        if len(telefonos) > 15:

            console.print(
                f"  ... +{len(telefonos)-15}"
            )

        meta_tel = telefonos_data.get(
            "meta",
            {}
        )

        if meta_tel:

            console.print()

            console.print(
                "[cyan]PATRONES OBSERVADOS[/cyan]"
            )

            console.print(
                f"  Internacionales : {meta_tel.get('internacionales',0)}"
            )

            console.print(
                f"  Locales         : {meta_tel.get('locales',0)}"
            )

            console.print(
                f"  Longitud media  : {meta_tel.get('longitud_media',0)}"
            )

            console.print(
                f"  Longitud mínima : {meta_tel.get('min_longitud',0)}"
            )

            console.print(
                f"  Longitud máxima : {meta_tel.get('max_longitud',0)}"
            )

        console.print()

    # =====================================
    # ENLACES
    # =====================================

    if meta_enlaces:

        console.print(
            "[bold green]SEÑALES DE INTERACCION[/bold green]"
        )

        console.print(
            f"  CTA          : {meta_enlaces.get('cta',0)}"
        )

        console.print(
            f"  Sociales     : {meta_enlaces.get('social',0)}"
        )

        console.print(
            f"  Documentos   : {meta_enlaces.get('documentos',0)}"
        )

        console.print(
            f"  Login/Auth   : {meta_enlaces.get('login',0)}"
        )

        console.print(
            f"  Contacto     : {meta_enlaces.get('contacto',0)}"
        )

        console.print()

    # =====================================
    # ECOSISTEMA
    # =====================================

    if dominios:

        console.print(
            "[bold green]ECOSISTEMA DIGITAL[/bold green]"
        )

        for dominio in dominios[:20]:

            console.print(
                f"  • {dominio}"
            )

        if len(dominios) > 20:

            console.print(
                f"  ... +{len(dominios)-20}"
            )

        console.print()

    # =====================================
    # REDES
    # =====================================

    if redes:

        console.print(
            "[bold green]PRESENCIA SOCIAL[/bold green]"
        )

        for red, urls in redes.items():

            console.print(
                f"  {red.upper()} ({len(urls)})"
            )

            for url in urls[:5]:

                console.print(
                    f"     └─ {url}"
                )

        console.print()

    # =====================================
    # LECTURA FINAL
    # =====================================

    if resumen:

        console.print(
            "[bold green]LECTURA OSINT[/bold green]"
        )

        console.print(
            f"  {resumen}"
        )

        console.print()


def panel_forensia(data):

    seccion(
        "FORENSIA",
        "yellow"
    )

    console.print(

        f"HUELLA DOCUMENTAL : "
        f"{data.get('huella',0)}"

    )

    console.print(

        f"NIVEL             : "
        f"{data.get('nivel','desconocido')}"

    )

    console.print()

    # =====================================
    # METADATOS
    # =====================================

    metadatos = data.get(
        "metadatos",
        {}
    )

    if metadatos:

        console.print(
            "[bold yellow]METADATOS[/bold yellow]"
        )

        for clave, valor in metadatos.items():

            estado = "✓" if valor else "✗"

            console.print(
                f"  {estado} {clave}"
            )

        console.print()

    # =====================================
    # ENCABEZADOS
    # =====================================

    encabezados = data.get(
        "encabezados",
        {}
    )

    if encabezados:

        console.print(
            "[bold yellow]JERARQUIA DOCUMENTAL[/bold yellow]"
        )

        for nivel, cantidad in encabezados.items():

            console.print(
                f"  {nivel.upper():<8} {cantidad}"
            )

        console.print()

    # =====================================
    # SEMANTICA
    # =====================================

    semantica = data.get(
        "semantica",
        {}
    )

    if semantica:

        console.print(
            "[bold yellow]SEMANTICA[/bold yellow]"
        )

        for clave, valor in semantica.items():

            console.print(
                f"  {clave:<15} {valor}"
            )

        console.print()

    # =====================================
    # MULTIMEDIA
    # =====================================

    multimedia = data.get(
        "multimedia",
        {}
    )

    if multimedia:

        console.print(
            "[bold yellow]MULTIMEDIA[/bold yellow]"
        )

        console.print(
            f"  Imagenes : {multimedia.get('imagenes',0)}"
        )

        console.print(
            f"  Videos   : {multimedia.get('videos',0)}"
        )

        console.print(
            f"  Audios   : {multimedia.get('audios',0)}"
        )

        console.print()

    # =====================================
    # NAVEGACION
    # =====================================

    navegacion = data.get(
        "navegacion",
        {}
    )

    if navegacion:

        console.print(
            "[bold yellow]NAVEGACION[/bold yellow]"
        )

        console.print(
            f"  Total enlaces : "
            f"{navegacion.get('total',0)}"
        )

        console.print(
            f"  Internos      : "
            f"{navegacion.get('internos',0)}"
        )

        console.print()

    # =====================================
    # FORMULARIOS
    # =====================================

    formularios = data.get(
        "formularios",
        []
    )

    if formularios:

        console.print(
            "[bold yellow]FORMULARIOS[/bold yellow]"
        )

        for indice, formulario in enumerate(

            formularios,

            start=1

        ):

            console.print(

                f"  Formulario {indice:<3} "
                f"Campos: "
                f"{formulario.get('campos',0)}"

            )

        console.print()


def panel_ausencias(data):

    seccion(
        "AUSENCIAS",
        "red"
    )

    hallazgos = data.get(
        "hallazgos",
        []
    )

    if not hallazgos:

        console.print(
            "No se registraron ausencias."
        )

        return

    # ===================================
    # RESUMEN CONTEXTUAL
    # ===================================

    console.print()

    console.print(
        f"[bold red]TOTAL AUSENCIAS:[/bold red] {len(hallazgos)}"
    )

    console.print()

    # ===================================
    # DETALLE DE HALLAZGOS
    # ===================================

    for item in hallazgos:

        categoria = item.get(
            "categoria",
            "sin categoria"
        )

        ausencia = item.get(
            "ausencia",
            "sin nombre"
        )

        impacto = item.get(
            "impacto",
            "desconocido"
        )

        observacion = item.get(
            "observacion",
            ""
        )

        console.print()

        console.print(
            f"[bold]{ausencia}[/bold]"
        )

        console.print(
            f"[red]Categoría:[/red] {categoria}"
        )

        console.print(
            f"[yellow]Impacto:[/yellow] {impacto}"
        )

        if observacion:

            console.print(
                f"[dim]{observacion}[/dim]"
            )

        if "interpretacion" in item:

            console.print(
                f"[cyan]{item['interpretacion']}[/cyan]"
            )

        console.print(
            "─" * 60
        )
        
        
def panel_cognicion(data):

    seccion(
        "COGNICION",
        "blue"
    )

    enfoque = data.get(
        "enfoque",
        "-"
    )

    coherencia = data.get(
        "coherencia",
        0
    )

    densidad = data.get(
        "densidad",
        0
    )

    ruta = data.get(
        "ruta",
        []
    )

    ctas = data.get(
        "ctas",
        []
    )

    formularios = data.get(
        "formularios",
        0
    )

    bloques = data.get(
        "bloques",
        {}
    )

    estructura = bloques.get(
        "estructura",
        {}
    )

    total_bloques = bloques.get(
        "total_bloques",
        0
    )

    score_estructura = bloques.get(
        "score_estructura",
        0
    )

    perfil_pagina = bloques.get(
        "perfil_pagina",
        "desconocido"
    )

    # =====================================
    # PERFIL COGNITIVO
    # =====================================

    console.print(
        "[bold blue]PERFIL COGNITIVO[/bold blue]"
    )

    console.print(
        f"Enfoque principal : {enfoque}"
    )

    console.print(
        f"Coherencia        : {coherencia}"
    )

    console.print(
        f"Densidad          : {densidad}"
    )

    console.print()

    # =====================================
    # LECTURA COGNITIVA
    # =====================================

    if coherencia >= 80:

        lectura_coherencia = (
            "Flujo altamente consistente"
        )

    elif coherencia >= 60:

        lectura_coherencia = (
            "Flujo parcialmente consistente"
        )

    else:

        lectura_coherencia = (
            "Flujo fragmentado"
        )

    if densidad >= 80:

        lectura_densidad = (
            "Alta concentración informativa"
        )

    elif densidad >= 60:

        lectura_densidad = (
            "Carga informativa equilibrada"
        )

    else:

        lectura_densidad = (
            "Estructura ligera"
        )

    console.print(
        "[bold blue]LECTURA COGNITIVA[/bold blue]"
    )

    console.print(
        f"  • {lectura_coherencia}"
    )

    console.print(
        f"  • {lectura_densidad}"
    )

    console.print()

    # =====================================
    # RUTA DE ATENCIÓN
    # =====================================

    if ruta:

        console.print(
            "[bold blue]RUTA DE ATENCIÓN[/bold blue]"
        )

        for indice, paso in enumerate(
            ruta,
            start=1
        ):

            console.print(
                f"  [{indice}] → {paso}"
            )

        console.print()

    # =====================================
    # INTENCIONES OBSERVADAS
    # =====================================

    if ctas:

        console.print(
            "[bold blue]INTENCIONES DE ACCIÓN[/bold blue]"
        )

        for cta in ctas[:15]:

            console.print(
                f"  • {cta}"
            )

        if len(ctas) > 15:

            console.print(
                f"  ... +{len(ctas)-15}"
            )

        console.print()

        console.print(
            f"CTA DETECTADOS : {len(ctas)}"
        )

        console.print()

    # =====================================
    # CAPTURA DE INTERACCIÓN
    # =====================================

    console.print(
        "[bold blue]CAPTURA DE INTERACCIÓN[/bold blue]"
    )

    console.print(
        f"Formularios observados : {formularios}"
    )

    console.print()

    # =====================================
    # ARQUITECTURA DEL DOCUMENTO
    # =====================================

    if estructura:

        console.print(
            "[bold blue]ARQUITECTURA DEL DOCUMENTO[/bold blue]"
        )

        for nombre, info in estructura.items():

            cantidad = info.get(
                "cantidad",
                0
            )

            rol = info.get(
                "rol",
                "-"
            )

            console.print(
                f"  • {nombre:<10} "
                f"{cantidad:<4} "
                f"{rol}"
            )

        console.print()

        console.print(
            f"Bloques detectados : {total_bloques}"
        )

        console.print(
            f"Score estructural  : {score_estructura}"
        )

        console.print(
            f"Perfil inferido    : {perfil_pagina}"
        )

        console.print()

    # =====================================
    # INTERPRETACIÓN ESTRUCTURAL
    # =====================================

    console.print(
        "[bold blue]LECTURA ESTRUCTURAL[/bold blue]"
    )

    if score_estructura >= 80:

        lectura_estructura = (
            "Arquitectura altamente organizada "
            "con separación clara de funciones."
        )

    elif score_estructura >= 50:

        lectura_estructura = (
            "Arquitectura funcional con una "
            "estructura parcialmente optimizada."
        )

    else:

        lectura_estructura = (
            "Arquitectura limitada con poca "
            "segmentación semántica."
        )

    console.print(
        f"  {lectura_estructura}"
    )

    console.print()

    # =====================================
    # RESUMEN COGNITIVO
    # =====================================

    if coherencia >= 80 and densidad >= 70:

        lectura = (
            "La estructura dirige la atención "
            "de forma consistente y mantiene "
            "una narrativa bien organizada."
        )

    elif coherencia >= 60:

        lectura = (
            "Existe una intención clara de "
            "guiar al usuario aunque aparecen "
            "algunas rupturas en el flujo."
        )

    else:

        lectura = (
            "La atención se distribuye de forma "
            "fragmentada y la narrativa pierde "
            "continuidad."
        )

    console.print(
        "[bold blue]RESUMEN COGNITIVO[/bold blue]"
    )

    console.print(
        f"  {lectura}"
    )

    console.print()
    
    
def panel_inferencia(data):

    seccion(
        "INFERENCIA",
        "bright_white"
    )

    hipotesis = data.get(
        "hipotesis",
        []
    )

    matriz = data.get(
        "matriz",
        {}
    )

    total = data.get(
        "total",
        len(hipotesis)
    )

    if not hipotesis:

        console.print(
            "Sin hipotesis."
        )

        return

    console.print(
        f"HIPOTESIS GENERADAS : {total}"
    )

    console.print()

    # ======================================
    # RESUMEN ESTRATÉGICO
    # ======================================

    altas = len(
        [
            h
            for h in hipotesis
            if h.get(
                "confianza",
                0
            ) >= 85
        ]
    )

    medias = len(
        [
            h
            for h in hipotesis
            if 70 <= h.get(
                "confianza",
                0
            ) < 85
        ]
    )

    bajas = len(
        [
            h
            for h in hipotesis
            if h.get(
                "confianza",
                0
            ) < 70
        ]
    )

    console.print(
        "[bold cyan]PANORAMA INFERENCIAL[/bold cyan]"
    )

    console.print(
        f"  Alta confianza   : {altas}"
    )

    console.print(
        f"  Media confianza  : {medias}"
    )

    console.print(
        f"  Baja confianza   : {bajas}"
    )

    console.print()

    # ======================================
    # MATRIZ
    # ======================================

    if matriz:

        console.print(
            "[bold cyan]MATRIZ INFERENCIAL[/bold cyan]"
        )

        for categoria, info in matriz.items():

            console.print(
                f"[yellow]{categoria.upper()}[/yellow]"
            )

            console.print(
                f"  Hipotesis : {info.get('cantidad',0)}"
            )

            console.print(
                f"  Confianza : {info.get('confianza_media',0)}"
            )

            console.print(
                f"  Peso      : {info.get('peso',0)}"
            )

        console.print()

    # ======================================
    # HALLAZGOS PRIORITARIOS
    # ======================================

    console.print(
        "[bold green]HALLAZGOS PRIORITARIOS[/bold green]"
    )

    for item in hipotesis[:10]:

        confianza = item.get(
            "confianza",
            0
        )

        categoria = item.get(
            "categoria",
            "-"
        )

        titulo = item.get(
            "titulo",
            "-"
        )

        if confianza >= 85:

            color = "bright_green"

        elif confianza >= 70:

            color = "yellow"

        else:

            color = "red"

        console.print(
            f"[{color}]"
            f"{confianza}%"
            f"[/{color}] "
            f"{categoria.upper()} "
            f"→ "
            f"{titulo}"
        )

    console.print()

    # ======================================
    # DETALLE COMPLETO
    # ======================================

    console.print(
        "[bold white]DESGLOSE INFERENCIAL[/bold white]"
    )

    for item in hipotesis[:15]:

        confianza = item.get(
            "confianza",
            0
        )

        categoria = item.get(
            "categoria",
            "-"
        )

        titulo = item.get(
            "titulo",
            "-"
        )

        razonamiento = item.get(
            "razonamiento",
            ""
        )

        descripcion = item.get(
            "descripcion",
            ""
        )

        if confianza >= 85:

            color = "bright_green"

        elif confianza >= 70:

            color = "yellow"

        else:

            color = "red"

        console.print(
            f"[{color}]"
            f"▣ {confianza}% | "
            f"{categoria.upper()} | "
            f"{titulo}"
            f"[/{color}]"
        )

        if razonamiento:

            console.print(
                f"[dim]{razonamiento}[/dim]"
            )

        if descripcion:

            console.print(
                f"[cyan]{descripcion}[/cyan]"
            )

        console.print(
            "─" * 70
        )