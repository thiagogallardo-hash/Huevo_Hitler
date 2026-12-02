"""Bitácora digital de Huevo Hitler, Todo un dictador.

Aplicación desarrollada con Python y Streamlit con interfaz oscura tipo consola
de registro. Permite gestionar actividades, fechas y fotografías con rutas
relativas para despliegue y compartición en la nube.
"""

from array import array
from datetime import date
import hashlib
import json
from pathlib import Path
from typing import Any
import uuid

import streamlit as st

# ============================================================
# CONSTANTES Y CONFIGURACIÓN
# ============================================================
NOMBRE_HUEVO: str = "Huevo Hitler, Todo un dictador"
BASE_DIR: Path = Path(__file__).resolve().parent
ARCHIVO_ACTIVIDADES: Path = BASE_DIR / "actividades.json"
CARPETA_EVIDENCIAS: Path = BASE_DIR / "evidencias"
CARPETA_GALERIA: Path = BASE_DIR / "galeria"

FONDO_OSCURO: str = "#0F172A"
SUPERFICIE_TARJETA: str = "#1E293B"
BORDE_SUTIL: str = "#334155"
TEXTO_CLARO: str = "#F8FAFC"
TEXTO_APAGADO: str = "#94A3B8"
ACENTO_DIA: str = "#F59E0B"
ACENTO_NOCHE: str = "#38BDF8"

FORMATOS_FOTOGRAFIA: tuple[str, ...] = ("jpg", "jpeg", "png")
SECCIONES: tuple[str, ...] = (
    "Centro de control",
    "Doble carácter",
    "Registro de bitácora",
    "Galería visual",
    "Convivencia",
    "Cuidadores y cierre",
)

st.set_page_config(
    page_title=f"Consola · {NOMBRE_HUEVO}",
    page_icon="🥚",
    layout="wide",
)
CARPETA_EVIDENCIAS.mkdir(parents=True, exist_ok=True)
CARPETA_GALERIA.mkdir(parents=True, exist_ok=True)

# ============================================================
# DATOS INICIALES
# ============================================================
ACTIVIDADES_INICIALES: list[dict[str, Any]] = [
    {
        "titulo": "Inspección de física y calculadora (Día · Autoritario)",
        "descripcion": (
            "Supervisando diagramas de cuerpo libre y cálculos de tensión. "
            "Si el despeje sale mal, hay reprimenda inmediata."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 11.17.41 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Frente a las fauces del guardián (Día · Autoritario)",
        "descripcion": (
            "Demostrando cero miedo frente a la figura del perro. "
            "Autoridad máxima incluso en situaciones extremas."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 11.17.40 AM (1).jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Control de calidad en la guitarra (Día · Autoritario)",
        "descripcion": (
            "Apostado sobre la guitarra eléctrica exigiendo precisión en cada "
            "acorde y afinación sin margen de error."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 11.17.40 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Viaje nocturno en transporte público (Noche · Cariñoso)",
        "descripcion": (
            "Con las luces cálidas del bus y el trayecto de vuelta, baja la "
            "guardia y se deja llevar tranquilo en la mano."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 10.34.59 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Fiscalización en sala de cómputo (Día · Autoritario)",
        "descripcion": (
            "Vigilando el avance frente a las computadoras y el mate cerca del "
            "escritorio. Nadie se distrae."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 10.32.18 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Pausa viendo jugadas de Ronaldinho (Noche · Cariñoso)",
        "descripcion": (
            "Acomodado sobre su servilleta frente al teléfono disfrutando de "
            "highlights de fútbol con actitud mucho más relajada."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 10.29.50 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Revisión estricta de neuroanatomía (Día · Autoritario)",
        "descripcion": (
            "Montado en su vasito junto a los lentes y el libro de nervios "
            "craneales. Modo estricto de estudio activado."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 10.29.46 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Auditoría de señal en el osciloscopio (Día · Autoritario)",
        "descripcion": (
            "Controlando la onda y el protoboard en el laboratorio electrónico "
            "para que todo mida como debe."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 10.26.37 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Acompañando partidas difíciles (Noche · Cariñoso)",
        "descripcion": (
            "Presente junto a la laptop tras cientos de intentos en el juego, "
            "aportando calma y compañía nocturna."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 10.24.42 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Ronda de mates y termo en la mesa (Noche · Cariñoso)",
        "descripcion": (
            "Compartiendo la mesa con los mates, el termo con stickers y el árbol "
            "de fondo en un momento tranquilo y cercano."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 11.17.42 AM (1).jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Porte con cadena dorada en su base (Día · Autoritario)",
        "descripcion": (
            "Presidiendo la mesa sobre su soporte negro y luciendo cadena dorada "
            "con actitud de jefe indiscutible."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 11.17.42 AM.jpeg",
        "confirmada": True,
    },
    {
        "titulo": "Cara a cara con Spiderman tejido (Día · Autoritario)",
        "descripcion": (
            "Observando con seriedad a Spiderman colgando frente a su base, "
            "manteniendo el control del territorio."
        ),
        "fecha": "2026-12-01",
        "evidencia": "galeria/WhatsApp Image 2026-12-01 at 11.17.41 AM (1).jpeg",
        "confirmada": True,
    },
]


# ============================================================
# FUNCIONES PARA GESTIONAR DATOS
# ============================================================
def resolver_ruta_media(ruta_guardada: str) -> Path | None:
    """Resuelve rutas relativas o absolutas de evidencias y fotos."""
    if not ruta_guardada:
        return None
    candidata = Path(ruta_guardada)
    if candidata.is_absolute():
        return candidata
    return BASE_DIR / candidata


def cargar_actividades() -> list[dict[str, Any]]:
    """Carga las actividades guardadas o devuelve las actividades iniciales."""
    if not ARCHIVO_ACTIVIDADES.exists():
        return [actividad.copy() for actividad in ACTIVIDADES_INICIALES]

    try:
        with ARCHIVO_ACTIVIDADES.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if isinstance(datos, list):
            return datos
    except (OSError, json.JSONDecodeError):
        st.warning("No se pudo leer el registro. Se mostrarán las actividades iniciales.")

    return [actividad.copy() for actividad in ACTIVIDADES_INICIALES]


def guardar_actividades(actividades: list[dict[str, Any]]) -> bool:
    """Guarda todas las actividades en el archivo JSON."""
    try:
        with ARCHIVO_ACTIVIDADES.open("w", encoding="utf-8") as archivo:
            json.dump(actividades, archivo, ensure_ascii=False, indent=4)
        return True
    except OSError:
        st.error("No se pudieron guardar las actividades. Comprueba los permisos de la carpeta.")
        return False


def guardar_fotografia(fotografia: Any) -> str:
    """Guarda una fotografía con un nombre único y devuelve su ruta relativa."""
    if fotografia is None:
        return ""

    extension = Path(fotografia.name).suffix.lower()
    if extension not in {".jpg", ".jpeg", ".png"}:
        raise ValueError("El formato de la fotografía no está permitido.")

    nombre_archivo = f"actividad_{uuid.uuid4().hex}{extension}"
    ruta_fotografia = CARPETA_EVIDENCIAS / nombre_archivo

    try:
        ruta_fotografia.write_bytes(fotografia.getvalue())
    except OSError as error:
        raise OSError("No se pudo guardar la fotografía.") from error

    return f"evidencias/{nombre_archivo}"


def contar_actividades_confirmadas(actividades: list[dict[str, Any]]) -> int:
    """Cuenta las actividades marcadas como realizadas."""
    total: int = 0
    for actividad in actividades:
        if actividad.get("confirmada", False):
            total += 1
    return total


def crear_arreglo_de_evidencias(actividades: list[dict[str, Any]]) -> array:
    """Crea un arreglo numérico: 1 si hay fotografía y 0 si no la hay."""
    evidencias = array("i")
    for actividad in actividades:
        tiene_fotografia: bool = bool(actividad.get("evidencia"))
        evidencias.append(1 if tiene_fotografia else 0)
    return evidencias


# ============================================================
# ESTILO VISUAL (MODO NOCTURNO TIPO CONSOLA)
# ============================================================
def aplicar_tema_oscuro() -> None:
    """Aplica un diseño oscuro moderno con paneles y bordes en pizarra."""
    st.markdown(
        f"""
        <style>
            .stApp {{
                background-color: {FONDO_OSCURO};
                color: {TEXTO_CLARO};
            }}
            section[data-testid="stSidebar"] {{
                background-color: #111827;
                border-right: 1px solid {BORDE_SUTIL};
            }}
            h1, h2, h3, h4, p, span, label {{
                color: {TEXTO_CLARO};
            }}
            .hero-panel {{
                background: linear-gradient(135deg, #1E293B 0%, #172554 100%);
                border: 1px solid {BORDE_SUTIL};
                border-radius: 16px;
                padding: 24px 28px;
                margin-bottom: 18px;
            }}
            .pill-modo {{
                display: inline-block;
                padding: 4px 12px;
                border-radius: 999px;
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 0.6px;
                background-color: rgba(245, 158, 11, 0.16);
                color: {ACENTO_DIA};
                border: 1px solid rgba(245, 158, 11, 0.4);
                margin-bottom: 10px;
            }}
            .caja-faceta {{
                background-color: {SUPERFICIE_TARJETA};
                border: 1px solid {BORDE_SUTIL};
                border-radius: 14px;
                padding: 18px;
                height: 100%;
            }}
            .caja-dia {{
                border-top: 4px solid {ACENTO_DIA};
            }}
            .caja-noche {{
                border-top: 4px solid {ACENTO_NOCHE};
            }}
            .subtexto {{
                color: {TEXTO_APAGADO};
                font-size: 0.95rem;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# COMPONENTES VISUALES
# ============================================================
def mostrar_encabezado() -> None:
    """Muestra el panel superior en formato consola oscura."""
    st.markdown(
        f"""
        <div class="hero-panel">
            <div class="pill-modo">REGISTRO DE DOBLE PERSONALIDAD</div>
            <h1 style="margin:0;font-size:2.1rem;">🥚 {NOMBRE_HUEVO}</h1>
            <p class="subtexto" style="margin:8px 0 0;">
                Autoritario de día, cariñoso de noche — consola de seguimiento y evidencias.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def mostrar_centro_control(total_actividades: int, total_fotografias: int) -> None:
    """Muestra el resumen principal y métricas en columnas."""
    st.markdown("### Centro de control")
    st.write(
        "Monitoreo de **Huevo Hitler, Todo un dictador**: firme y autoritario durante "
        "el día, y tranquilo y cariñoso cuando cae la noche."
    )

    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Actividades registradas", total_actividades)
    col_b.metric("Fotografías guardadas", total_fotografias)
    col_c.metric("Estado del turno", "Día / Noche")

    st.success("Estado actual: ¡al mando de día y cariñoso de noche!")


def mostrar_personalidad() -> None:
    """Muestra en dos columnas el contraste entre el día autoritario y la noche cariñosa."""
    st.subheader("Doble carácter")
    col_dia, col_noche = st.columns(2)

    with col_dia:
        st.markdown(
            f"""
            <div class="caja-faceta caja-dia">
                <h4 style="margin-top:0;color:{ACENTO_DIA};">☀️ De día · Autoritario</h4>
                <p style="margin-bottom:0;">
                    Actúa como un pequeño dictador: supervisa cálculos, laboratorio,
                    estudio y música sin tolerar descuidos.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_noche:
        st.markdown(
            f"""
            <div class="caja-faceta caja-noche">
                <h4 style="margin-top:0;color:{ACENTO_NOCHE};">🌙 De noche · Cariñoso</h4>
                <p style="margin-bottom:0;">
                    Baja la guardia y se vuelve dulce y acompañante en trayectos,
                    ratitos de fútbol o partidas largas.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def mostrar_formulario_actividad(actividades: list[dict[str, Any]]) -> None:
    """Permite añadir una actividad, su fecha y una fotografía opcional."""
    st.subheader("➕ Añadir una actividad")
    st.write("Completa los datos y presiona Guardar. Puedes añadir todas las actividades que necesites.")

    with st.form("formulario_actividad", clear_on_submit=True):
        titulo = st.text_input("Nombre de la actividad", placeholder="Ej. Ronda nocturna (Noche · Cariñoso)")
        descripcion = st.text_area("Descripción", placeholder="¿Qué órdenes dio de día o qué cariño dio de noche?")
        fecha_actividad = st.date_input("Fecha de la actividad", value=date.today())
        fotografia = st.file_uploader(
            "Fotografía de evidencia (opcional)",
            type=list(FORMATOS_FOTOGRAFIA),
        )
        enviada = st.form_submit_button("Guardar actividad", use_container_width=True)

    if enviada:
        if not titulo.strip() or not descripcion.strip():
            st.error("Completa el nombre y la descripción de la actividad.")
            return

        try:
            ruta_fotografia = guardar_fotografia(fotografia)
        except (OSError, ValueError) as error:
            st.error(str(error))
            return

        nueva_actividad: dict[str, Any] = {
            "titulo": titulo.strip(),
            "descripcion": descripcion.strip(),
            "fecha": fecha_actividad.isoformat(),
            "evidencia": ruta_fotografia,
            "confirmada": True,
        }
        actividades.append(nueva_actividad)

        if guardar_actividades(actividades):
            st.success("¡La actividad se guardó correctamente!")
            st.rerun()


def mostrar_lista_actividades(actividades: list[dict[str, Any]]) -> None:
    """Muestra las actividades guardadas y sus fotografías."""
    st.subheader("📸 Actividades registradas")
    if not actividades:
        st.info("Todavía no hay actividades. ¡Añade la primera!")
        return

    for numero, actividad in enumerate(actividades, start=1):
        titulo = actividad.get("titulo", "Actividad sin título")
        descripcion = actividad.get("descripcion", "Sin descripción")
        estado = "Registrada" if actividad.get("confirmada", False) else "Por completar"

        with st.expander(f"[{numero:02d}] {titulo} · {estado}"):
            st.write(descripcion)
            fecha_guardada = actividad.get("fecha", "")
            if fecha_guardada:
                st.caption(f"Fecha: {fecha_guardada}")

            ruta_resuelta = resolver_ruta_media(actividad.get("evidencia", ""))
            if ruta_resuelta is not None and ruta_resuelta.is_file():
                st.image(str(ruta_resuelta), use_container_width=True)
            else:
                st.caption("Esta actividad todavía no tiene fotografía.")


def mostrar_actividades(actividades: list[dict[str, Any]]) -> None:
    """Organiza el formulario y la lista de actividades."""
    mostrar_formulario_actividad(actividades)
    st.divider()
    mostrar_lista_actividades(actividades)


def mostrar_galeria() -> None:
    """Permite subir fotografías y verlas en una cuadrícula."""
    st.subheader("📸 Galería visual")
    st.write("Selecciona las fotografías de las aventuras para agregarlas a la galería.")

    fotografias = st.file_uploader(
        "Agregar fotografías",
        type=list(FORMATOS_FOTOGRAFIA),
        accept_multiple_files=True,
        key="subir_fotos_galeria",
    )

    if fotografias:
        guardadas = 0
        for fotografia in fotografias:
            contenido = fotografia.getvalue()
            extension = Path(fotografia.name).suffix.lower()
            identificador = hashlib.sha256(contenido).hexdigest()[:16]
            ruta = CARPETA_GALERIA / f"foto_{identificador}{extension}"
            if not ruta.exists():
                ruta.write_bytes(contenido)
                guardadas += 1
        if guardadas:
            st.success(f"Se agregaron {guardadas} fotografía(s) a la galería.")

    imagenes = sorted(
        ruta for ruta in CARPETA_GALERIA.iterdir()
        if ruta.is_file() and ruta.suffix.lower() in {".jpg", ".jpeg", ".png"}
    )

    st.divider()
    if not imagenes:
        st.info("Todavía no hay fotografías. Usa el botón de arriba para agregar las primeras.")
        return

    st.caption(f"{len(imagenes)} fotografía(s) en la galería")
    columnas = st.columns(3)
    for indice, ruta in enumerate(imagenes):
        with columnas[indice % 3]:
            st.image(str(ruta), use_container_width=True)


def mostrar_experiencia() -> None:
    """Muestra la experiencia durante la convivencia."""
    st.subheader("Convivencia")
    st.write(
        "Convivir con él ha sido una experiencia divertida y contrastante: "
        "de día manda con mano firme, pero por la noche se muestra cariñoso."
    )
    st.write(
        "Cada jornada mezcla exigencia, risas y cuidado para que no pase nada, "
        "dejando registro de sus distintos momentos."
    )
    st.write(
        "El poder cuidar e huevo, estar atento de el nos hizo mas cercanos a nosostros lo cuidadores, y lo tenemos como una experiencia bonita"
        "y muy didactica, teniendo a nuestro pequeño dicatdor entre nosotros, nada le pasa y lo cuidamos como se merece, con mucho amor y cariño."
    )


def mostrar_cuidadores_y_reflexion() -> None:
    """Muestra los roles de seguimiento y la reflexión final."""
    st.subheader("Cuidadores y cierre")
    roles: list[str] = ["Leandro Alvarado", "Emmanuel Torrez", "Thiago Gallardo"]
    columnas = st.columns(len(roles))

    for columna, rol in zip(columnas, roles):
        with columna:
            st.markdown(
                f"""
                <div class="caja-faceta" style="text-align:center;">
                    <div style="font-size:26px;">🧐</div>
                    <b>{rol}</b>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()
    st.subheader("Reflexión")
    st.write(
        "Esta bitácora reúne los contrastes de su carácter: autoritario cuando "
        "sale el sol y cariñoso cuando cae la noche."
    )
    st.write(
        "Guardar cada foto y cada nota permite recordar con humor las jornadas "
        "de estudio, ocio y compañía."
    )
    st.write(
        "El cuidado de Huevo Hitler, Todo un dictador, nos enseñó a poder asumir una responsabilidad a cada uno en el dia a dia"
        "siendo una bonita experiencia durante este semestre."
    )


# ============================================================
# APLICACIÓN PRINCIPAL
# ============================================================
def main() -> None:
    """Controla la navegación lateral y renderiza la sección seleccionada."""
    aplicar_tema_oscuro()
    mostrar_encabezado()
    actividades = cargar_actividades()

    with st.sidebar:
        st.markdown(f"### 🥚 {NOMBRE_HUEVO}")
        st.caption("Navegación de la bitácora")
        seccion = st.radio(
            "Secciones",
            options=list(SECCIONES),
            label_visibility="collapsed",
        )

    total_actividades = contar_actividades_confirmadas(actividades)
    arreglo_evidencias = crear_arreglo_de_evidencias(actividades)
    total_fotografias = sum(arreglo_evidencias)

    if seccion == "Centro de control":
        mostrar_centro_control(total_actividades, total_fotografias)
    elif seccion == "Doble carácter":
        mostrar_personalidad()
    elif seccion == "Registro de bitácora":
        mostrar_actividades(actividades)
    elif seccion == "Galería visual":
        mostrar_galeria()
    elif seccion == "Convivencia":
        mostrar_experiencia()
    else:
        mostrar_cuidadores_y_reflexion()

    st.divider()
    st.caption(f"🥚 {NOMBRE_HUEVO} · Bitácora creada con Python y Streamlit")


if __name__ == "__main__":
    main()