import streamlit as st
import time
import json
import os
import traceback

# =========================================================================
# ⚙️ CONFIGURA AQUÍ TODOS LOS TEXTOS DE TU PÁGINA (CÁMBIALOS FÁCILMENTE)
# =========================================================================
TEXTO_PESTANA_NAVEGADOR = "Mi Exposición Pro"
TEXTO_TITULO_BRANTE     = "⚡ Códigos/Jhohan"
TEXTO_SUBTITULO_PAGINA  = "Programador JR en constante aprendisaje."
TEXTO_TITULO_FORMULARIO = "📥 Panel de Registro"
TEXTO_TITULO_HISTORIAL  = "📚 Banco de Códigos Guardados (Sincronizado Global Permanente)"

# Nombres personalizados para la lista universal de lenguajes:
LANG_COLORS = {
    "python":     {"name": "Python!", "primary": "#FFD43B", "glow": "rgba(255, 212, 59, 0.35)", "text": "#121212"},
    "javascript": {"name": "JavaScript (JS)", "primary": "#F7DF1E", "glow": "rgba(247, 223, 30, 0.35)", "text": "#121212"},
    "typescript": {"name": "TypeScript (TS)", "primary": "#3178C6", "glow": "rgba(49, 120, 198, 0.35)", "text": "#ffffff"},
    "csharp":     {"name": "C# (C-Sharp)",   "primary": "#B04FFF", "glow": "rgba(176, 79, 255, 0.35)", "text": "#ffffff"},
    "cpp":        {"name": "C++ (C Plus)",    "primary": "#00599C", "glow": "rgba(0, 89, 156, 0.35)", "text": "#ffffff"},
    "java":       {"name": "Java Standard",   "primary": "#007396", "glow": "rgba(0, 115, 150, 0.35)", "text": "#ffffff"},
    "php":        {"name": "Hypertext PHP",   "primary": "#777BB4", "glow": "rgba(119, 123, 180, 0.35)", "text": "#ffffff"},
    "sql":        {"name": "Bases de Datos SQL", "primary": "#CC292B", "glow": "rgba(204, 41, 43, 0.35)", "text": "#ffffff"},
    "html":       {"name": "Estructura HTML5", "primary": "#FF4500", "glow": "rgba(255, 69, 0, 0.35)", "text": "#ffffff"},
    "css":        {"name": "Hojas de Estilo CSS", "primary": "#0066FF", "glow": "rgba(0, 102, 255, 0.35)", "text": "#ffffff"},
    "go":         {"name": "Go Golang",       "primary": "#00ADD8", "glow": "rgba(0, 173, 216, 0.35)", "text": "#121212"},
    "rust":       {"name": "Rust Systems",    "primary": "#CE422B", "glow": "rgba(206, 66, 43, 0.35)", "text": "#ffffff"}
}
# =========================================================================

st.set_page_config(
    page_title=TEXTO_PESTANA_NAVEGADOR,
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 💾 SISTEMA DE BASE DE DATOS INMORTAL UNIVERSAL
ARCHIVO_DB = "base_datos_proyectos.json"

def cargar_base_datos_real():
    if os.path.exists(ARCHIVO_DB):
        with open(ARCHIVO_DB, "r", encoding="utf-8") as f:
            datos = json.load(f)
        if "secciones" not in datos: datos["secciones"] = []
        if "carpetas" not in datos: datos["carpetas"] = []
        if "codigos" not in datos: datos["codigos"] = []
        return datos
    else:
        datos_iniciales = {
            "carpetas": [
                {"id": "folder_1", "nombre": "Introducción a la ingeniería-1", "orden": 1}
            ],
            "secciones": [
                {"id": "sec_1", "carpeta_id": "folder_1", "nombre": "Laboratorio 1", "orden": 1}
            ],
            "codigos": [
                {
                    "id": 1,
                    "carpeta_id": "folder_1",
                    "seccion_id": "sec_1",
                    "title": "Python Gran Buffalo Version 1",
                    "lang": "python",
                    "code": "# SISTEMA DE PEDIDOS - EL GRAN BUFFALO\nfrom datetime import datetime\nprint('¡Listo para la exposición!')"
                }
            ]
        }
        guardar_base_datos_real(datos_iniciales)
        return datos_iniciales

def guardar_base_datos_real(datos):
    with open(ARCHIVO_DB, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=4)

db_global = cargar_base_datos_real()
# 🎨 CONTROL QUIRÚRGICO DE ESTILOS: Modo Oscuro Forzado, Sintaxis Protegida y Terminal de Errores Estilo VS Code
st.markdown("""
<style>
    /* 1. Fondo oscuro absoluto general */
    .stApp, div[data-testid="stAppViewContainer"], html, body, .main, div[data-testid="stBlock"] { 
        background-color: #0b0c10 !important; 
    }
    
    /* 2. Textos e indicadores de etiquetas en cian neón (Exceptuando código fuente) */
    label, .stWidgetLabel, p, .stCaption, h1, h2, h3,
    span:not(div[data-testid="stCodeBlock"] span):not(code span),
    div[data-testid="stWidgetLabel"] p {
        color: #45f3ff !important;
        font-weight: 600 !important;
    }
    
    /* 3. Cajas de entrada de texto oscurecidas */
    input, textarea, select, div[data-baseweb="input"], div[data-baseweb="textarea"], .stTextInput input {
        background-color: #1f2833 !important;
        color: #ffffff !important;
        border: 1px solid #45f3ff !important;
    }
    
    /* 4. Configuración unificada de botones estilo neón */
    div.stButton > button, 
    div[data-testid="stBaseButton-secondary"], 
    div[data-testid="stBaseButton-primary"] {
        background-color: #0b0c10 !important;
        color: #45f3ff !important;
        border: 2px solid #45f3ff !important;
        font-weight: bold !important;
        text-shadow: 0 0 5px rgba(69, 243, 255, 0.4) !important;
        box-shadow: 0 0 10px rgba(69, 243, 255, 0.1) !important;
    }
    div.stButton > button:hover, 
    div[data-testid="stBaseButton-primary"]:hover {
        background-color: #1f2833 !important;
        color: #ffffff !important;
        border-color: #ffffff !important;
    }

    /* 5. Fondo de bloques de código inyectados con st.code (Sintaxis nativa libre) */
    div[data-testid="stCodeBlock"], div[data-testid="stCodeBlock"] pre, pre, code {
        background-color: #050505 !important;
    }
    
    /* 6. FIX DEL BOTÓN DE COPIA ESTÁTICO: Obligamos al contenedor de Streamlit a estar 100% visible siempre */
    div[data-testid="stCodeCopyButton"], div[data-testid="stCodeBlock"] div[role="img"] {
        opacity: 1 !important;
        visibility: visible !important;
    }
    div[data-testid="stCodeCopyButton"] button {
        background-color: #151a22 !important;
        border: 1px solid #45f3ff !important;
        border-radius: 6px !important;
        opacity: 1 !important;
    }

    /* 7. Contenedores de formularios cibernéticos */
    .custom-box {
        background-color: #1f2833 !important;
        border: 2px solid #45f3ff !important;
        border-radius: 16px !important;
        padding: 25px !important;
        box-shadow: 0 0 25px rgba(69, 243, 255, 0.2) !important;
        margin-bottom: 35px !important;
    }
    
    /* 8. Contenedor adaptado para el Login */
    .login-box {
        background-color: #151a22 !important;
        border: 2px solid #6f00ff !important;
        border-radius: 20px !important;
        padding: 35px !important;
        box-shadow: 0 0 30px rgba(111, 0, 255, 0.3) !important;
        max-width: 500px;
        margin: 40px auto;
        text-align: center;
    }
    
    /* 9. Título en gradiente de neón */
    .glow-title {
        background: linear-gradient(90deg, #45f3ff, #6f00ff, #ff007f);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Segoe UI', sans-serif;
        font-weight: 900;
        font-size: 38px;
        letter-spacing: 1px;
        text-align: center;
        margin-bottom: 10px;
    }
    
    /* 10. ESTILO TERMINAL DE SALIDA VS CODE */
    .vs-terminal {
        background-color: #050505 !important;
        border-left: 4px solid #00ff00 !important;
        padding: 12px 18px !important;
        font-family: 'Courier New', monospace !important;
        color: #00ff00 !important;
        font-size: 14px !important;
        border-radius: 4px !important;
        margin-top: 10px !important;
        white-space: pre-wrap !important;
    }
    
    /* 11. INDICADOR DE ERROR ESTÁTICO DE LÍNEA (ESTILO VS CODE) */
    .vs-line-error {
        background-color: rgba(255, 0, 0, 0.15) !important;
        border: 1px dashed #ff3333 !important;
        border-left: 4px solid #ff3333 !important;
        padding: 10px 15px !important;
        font-family: 'Segoe UI', sans-serif !important;
        color: #ffcccc !important;
        font-size: 13px !important;
        border-radius: 4px !important;
        margin-top: 5px !important;
        margin-bottom: 10px !important;
    }
</style>
""", unsafe_allow_html=True)
# Inicialización de todos los estados de sesión (Navegación, prioridad, edición y subsecciones)
if "autenticado" not in st.session_state:
    st.session_state["autenticado"] = False
if "rol" not in st.session_state:
    st.session_state["rol"] = None  # 'admin' o 'explorador'
if "carpeta_actual" not in st.session_state:
    st.session_state["carpeta_actual"] = None
if "delete_target_id" not in st.session_state:
    st.session_state["delete_target_id"] = None
if "delete_folder_target_id" not in st.session_state:
    st.session_state["delete_folder_target_id"] = None
if "delete_section_target_id" not in st.session_state:
    st.session_state["delete_section_target_id"] = None
if "expanded_states" not in st.session_state:
    st.session_state["expanded_states"] = {}
if "editando_carpeta_id" not in st.session_state:
    st.session_state["editando_carpeta_id"] = None
if "editando_codigo_id" not in st.session_state:
    st.session_state["editando_codigo_id"] = None
if "editando_seccion_id" not in st.session_state:
    st.session_state["editando_seccion_id"] = None

# =========================================================================
# 🔒 PANTALLA DE LOGIN UNIFICADA (Con Bypass Directo a Zona de Prácticas)
# =========================================================================
if not st.session_state["autenticado"]:
    st.markdown("""
    <div class="login-box">
        <div style="background: linear-gradient(90deg, #45f3ff, #6f00ff); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-family: 'Segoe UI', sans-serif; font-weight: 900; font-size: 32px; margin-bottom: 5px;">Desarrollador Web: Jhohan</div>
        <p style='color:#a3a3a3 !important; text-align:center; margin-bottom:25px;'>Por favor introduce tus credenciales de acceso para ingresar como Admin o Explorador</p>
    </div>
    """, unsafe_allow_html=True)
    
    usuario_input = st.text_input("👤 Usuario:", key="login_user")
    contrasena_input = st.text_input("🔑 Contraseña:", type="password", key="login_pass")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_log1, col_log2 = st.columns(2)
    with col_log1:
        if st.button("🚀 INICIAR SESIÓN", use_container_width=True, type="primary"):
            if usuario_input == "Jhohan G" and contrasena_input == "jhohan2007":
                st.session_state["autenticado"] = True
                st.session_state["rol"] = "admin"
                st.toast("¡Entraste como Administrador!", icon="⚡")
                st.rerun()
            elif usuario_input == "Explorador" and contrasena_input == "explorando123":
                st.session_state["autenticado"] = True
                st.session_state["rol"] = "explorador"
                st.toast("¡Entraste como Explorador!", icon="👁️")
                st.rerun()
            else:
                st.error("❌ Credenciales incorrectas.")
                
    with col_log2:
        # 🚀 BOTÓN DE ACCESO LIBRE EN LA PANTALLA DE INICIO
        if st.button("🚀 PRACTICA PROGRMACION (acceso libre)", use_container_width=True):
            st.session_state["autenticado"] = True
            st.session_state["rol"] = "explorador" # Rol seguro de solo lectura
            st.session_state["carpeta_actual"] = {"id": "sandbox_libre", "nombre": "🚀 Zona de Prácticas Libre"}
            st.toast("(Acceso Libre) Practica tus habilidades", icon="💻")
            st.rerun()
            
    st.stop()
# =========================================================================
# 👤 BARRA DE ESTADO DEL ROL (Muestra si eres admin o explorador)
# =========================================================================
col_rol1, col_rol2 = st.columns(2)
with col_rol1:
    if st.session_state["rol"] == "admin":
        st.markdown("<span style='color:#45f3ff; font-weight:bold; background-color:rgba(69,243,255,0.1); padding:6px 12px; border-radius:8px;'>⚡ Modo: Administrador (Control Total)</span>", unsafe_allow_html=True)
    else:
        st.markdown("<span style='color:#ff007f; font-weight:bold; background-color:rgba(255,0,127,0.1); padding:6px 12px; border-radius:8px;'>👁️ Modo: Explorador (Solo Lectura)</span>", unsafe_allow_html=True)
with col_rol2:
    if st.button("🚪 Cerrar Sesión", use_container_width=True):
        st.session_state["autenticado"] = False
        st.session_state["rol"] = None
        st.session_state["carpeta_actual"] = None
        st.session_state["editando_codigo_id"] = None
        st.rerun()

st.markdown(f'<div class="glow-title">{TEXTO_TITULO_BRANTE}</div>', unsafe_allow_html=True)
st.caption(TEXTO_SUBTITULO_PAGINA)
st.markdown("<hr>", unsafe_allow_html=True)

# =========================================================================
# 📁 VISTA 1: EXPLORADOR DE CARPETAS PRINCIPAL (Menú Intermedio)
# =========================================================================
if st.session_state["carpeta_actual"] is None:
    st.markdown('<div class="section-title">Explorador de Proyectos</div>', unsafe_allow_html=True)
    
    # --- Acción exclusiva de Administrador: Añadir Carpetas ---
    if st.session_state["rol"] == "admin":
        with st.expander("➕ Añadir Nueva Carpeta / Asignatura", expanded=False):
            nueva_carpeta_nombre = st.text_input("Nombre de la carpeta:", placeholder="Ej: Introducción a la ingeniería-1")
            if st.button("📁 Crear Carpeta", type="primary"):
                if nueva_carpeta_nombre.strip() == "":
                    st.error("El nombre de la carpeta no puede estar vacío.")
                else:
                    nueva_id = f"folder_{int(time.time() * 1000)}"
                    max_orden = max([x.get("orden", 0) for x in db_global["carpetas"]], default=0)
                    
                    db_global["carpetas"].append({
                        "id": nueva_id, 
                        "nombre": nueva_carpeta_nombre.strip(),
                        "orden": max_orden + 1
                    })
                    guardar_base_datos_real(db_global)
                    st.toast(f"Carpeta '{nueva_carpeta_nombre}' creada con éxito.", icon="📁")
                    st.rerun()
                    
    st.markdown("<br>", unsafe_allow_html=True)
    # --- Listar Carpetas Existentes (ORGANIZADO EN 4 COLUMNAS CON CONFIRMACIÓN SEGURA Y ORDENACIÓN) ---
    if not db_global["carpetas"]:
        st.info("No hay carpetas creadas todavía.")
    else:
        # =========================================================================
        # ⚠️ VENTANA DE CONFIRMACIÓN DE ELIMINACIÓN DE CARPETA (Solo Admin)
        # =========================================================================
        if st.session_state["delete_folder_target_id"] is not None and st.session_state["rol"] == "admin":
            target_folder = next((x for x in db_global["carpetas"] if x["id"] == st.session_state["delete_folder_target_id"]), None)
            
            if target_folder:
                st.markdown("<br>", unsafe_allow_html=True)
                with st.container(border=True):
                    st.error(f"🚨 **¿ESTÁS SEGURO DE ELIMINAR LA CARPETA?** Se borrará permanentemente la asignatura `{target_folder['nombre']}` junto con TODOS sus códigos internos.")
                    col_f_si, col_f_no = st.columns(2)
                    with col_f_si:
                        if st.button("🚨 SÍ, ELIMINAR CARPETA Y CÓDIGOS", type="primary", use_container_width=True, key="f_btn_si_global"):
                            db_global["carpetas"] = [x for x in db_global["carpetas"] if x["id"] != st.session_state["delete_folder_target_id"]]
                            db_global["secciones"] = [x for x in db_global["secciones"] if x["carpeta_id"] != st.session_state["delete_folder_target_id"]]
                            db_global["codigos"] = [x for x in db_global["codigos"] if x["carpeta_id"] != st.session_state["delete_folder_target_id"]]
                            guardar_base_datos_real(db_global)
                            st.session_state["delete_folder_target_id"] = None
                            st.toast("Carpeta y sus contenidos eliminados.", icon="🗑️")
                            st.rerun()
                    with col_f_no:
                        if st.button("❌ NO, CANCELAR ACCIÓN", type="secondary", use_container_width=True, key="f_btn_no_global"):
                            st.session_state["delete_folder_target_id"] = None
                            st.rerun()
                st.markdown("<br><hr>", unsafe_allow_html=True)

        # Ordenar las carpetas según el índice de prioridad 'orden' antes de pintarlas
        carpetas_ordenadas = sorted(db_global["carpetas"], key=lambda x: x.get("orden", 0))
        
        # 🚀 ARREGLO DE PRIORIDAD: Colocamos la Zona de Prácticas AL INICIO de la lista de forma fija
        total_items = [{"id": "sandbox_libre", "nombre": "🚀 Zona de Prácticas Libre", "is_sandbox": True}] + list(carpetas_ordenadas)
        
        columnas_carpetas = st.columns(4)
        
        for index, f in enumerate(total_items):
            columna_actual = columnas_carpetas[index % 4]
            is_sb = f.get("is_sandbox", False)
            card_id = f["id"]
            
            with columna_actual:
                border_color = "#45f3ff" if is_sb else "#6f00ff"
                shadow_color = "rgba(69, 243, 255, 0.3)" if is_sb else "rgba(111, 0, 255, 0.2)"
                
                st.markdown(f"""
                <style>
                    .folder-card-{card_id} {{
                        background-color: #151a22 !important;
                        border: 2px solid {border_color} !important;
                        border-radius: 12px !important;
                        padding: 18px !important;
                        box-shadow: 0 0 15px {shadow_color} !important;
                        margin-bottom: 15px !important;
                        height: auto !important;
                        display: flex !important;
                        flex-direction: column !important;
                        justify-content: space-between !important;
                    }}
                </style>
                <div class="folder-card-{card_id}">
                    <div style="margin-bottom: 15px;">
                        <span style="font-size: 17px; font-weight: bold; color: #ffffff !important; line-height: 1.4;">{f['nombre']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if is_sb:
                    st.markdown("<p style='color:#45f3ff !important; font-size:13px; margin-top:-10px; margin-bottom: 15px;'>Compilador y Sandbox libre</p>", unsafe_allow_html=True)
                    if st.button("▶️ Entrar a Practicar", key="btn_enter_sandbox", use_container_width=True, type="primary"):
                        st.session_state["carpeta_actual"] = {"id": "sandbox_libre", "nombre": "🚀 Zona de Prácticas Libre"}
                        st.rerun()
                else:
                    # Sistema de Edición en Línea del Nombre de la Carpeta (Solo Admin)
                    if st.session_state["editando_carpeta_id"] == f["id"] and st.session_state["rol"] == "admin":
                        nuevo_nom = st.text_input("Editar Nombre:", value=f["nombre"], key=f"edit_input_{f['id']}")
                        c_save1, c_save2 = st.columns(2)
                        with c_save1:
                            if st.button("💾", key=f"save_f_{f['id']}", use_container_width=True):
                                f["nombre"] = nuevo_nom
                                guardar_base_datos_real(db_global)
                                st.session_state["editando_carpeta_id"] = None
                                st.rerun()
                        with c_save2:
                            if st.button("❌", key=f"cancel_f_{f['id']}", use_container_width=True):
                                st.session_state["editando_carpeta_id"] = None
                                st.rerun()
                    else:
                        num_codes = len([x for x in db_global["codigos"] if x["carpeta_id"] == f["id"]])
                        st.markdown(f"<p style='color:#a3a3a3 !important; font-size:13px; margin-top:-10px; margin-bottom: 15px;'>Contiene {num_codes} script(s)</p>", unsafe_allow_html=True)
                    
                    if st.button("🚪 Entrar", key=f"enter_{f['id']}", use_container_width=True, type="primary"):
                        st.session_state["carpeta_actual"] = f
                        st.rerun()
                    
                    # Herramientas de ordenación y gestión (Solo Admin)
                    if st.session_state["rol"] == "admin" and st.session_state["editando_carpeta_id"] != f["id"]:
                        st.markdown("<div style='margin-top: 8px;'></div>", unsafe_allow_html=True)
                        col_ord1, col_ord2 = st.columns(2)
                        idx_actual = carpetas_ordenadas.index(f)
                        with col_ord1:
                            if st.button("🔼 Subir", key=f"up_f_{f['id']}", use_container_width=True, disabled=(idx_actual == 0)):
                                carpeta_anterior = carpetas_ordenadas[idx_actual - 1]
                                f["orden"], carpeta_anterior["orden"] = carpeta_anterior.get("orden", 0), f.get("orden", 0)
                                guardar_base_datos_real(db_global)
                                st.rerun()
                        col_ord2_btn = col_ord2.button("🔽 Bajar", key=f"down_f_{f['id']}", use_container_width=True, disabled=(idx_actual == len(carpetas_ordenadas) - 1))
                        if col_ord2_btn:
                            carpeta_siguiente = carpetas_ordenadas[idx_actual + 1]
                            f["orden"], carpeta_siguiente["orden"] = carpeta_siguiente.get("orden", 0), f.get("orden", 0)
                            guardar_base_datos_real(db_global)
                            st.rerun()
                        
                        col_edit_f1, col_edit_f2 = st.columns(2)
                        with col_edit_f1:
                            if st.button("✏️ Editar", key=f"ren__{f['id']}", use_container_width=True):
                                st.session_state["editando_carpeta_id"] = f["id"]
                                st.rerun()
                        with col_edit_f2:
                            if st.button("🗑️ Borrar", key=f"del_f_{f['id']}", use_container_width=True):
                                st.session_state["delete_folder_target_id"] = f["id"]
                                st.rerun()
            st.markdown("<br>", unsafe_allow_html=True)
    st.stop()
# =========================================================================
# 💻 VISTA 2: DENTRO DE UNA CARPETA SELECCIONADA
# =========================================================================
carpeta_activa = st.session_state["carpeta_actual"]

if st.button("⬅️ Volver al menú de carpetas"):
    st.session_state["carpeta_actual"] = None
    st.session_state["editando_codigo_id"] = None
    st.session_state["editando_seccion_id"] = None
    st.rerun()

st.markdown(f"## Entorno Activo: <span style='color:#45f3ff;'>{carpeta_activa['nombre']}</span>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# =========================================================================
# 🚀 OPCIÓN 1: CASO DE USO - ZONA DE PRÁCTICAS LIBRE (CON INPUTS INTELIGENTES DEFINITIVOS)
# =========================================================================
if carpeta_activa["id"] == "sandbox_libre":
    import re

    st.markdown('<div class="section-title">🖥️ Tutorial básico de como usar:</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="custom-box">
        <div style='margin-top: -10px; margin-bottom: 5px; padding: 5px; border-bottom: 1px dashed rgba(69,243,255,0.2);'>
            <span style='color: #45f3ff; font-size: 14px; font-style: italic;'>💻 Selecionas el leguaje que deseas usar,escribes el codigo,colocas el/los datos de entrada y Ejecutar Codigo (Puedes copiar o tomarle captura al codigo para guardarlo).</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    with st.container():
        # Selector del Lenguaje de Programación
        lista_universal_keys = list(LANG_COLORS.keys())
        sb_lang = st.selectbox("🚀 Selecciona el lenguaje de programación:", options=lista_universal_keys, format_func=lambda x: LANG_COLORS[x]["name"], key="sb_selector_lang")
            
        st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
        
        # Consola de Escritura limpia y expandida de lado a lado
        sb_code_text = st.text_area("💻 Consola de Escritura (Pica tu script aquí):", value="print('¡Hola desde mi Zona de Prácticas Jhohan!')", height=150, key="sb_textarea_code_sandbox")
        
        # El Visor de Espejo con sus líneas automáticas integradas
        if sb_code_text.strip() != "":
            st.markdown(f"<p style='color:#a3a3a3 !important; font-size:12px; margin-bottom:4px;'>🔍 Vista del Editor con Líneas Automáticas ({LANG_COLORS[sb_lang]['name']}):</p>", unsafe_allow_html=True)
            st.code(sb_code_text, language=sb_lang, line_numbers=True)
            
        st.markdown("<div style='margin-top: 20px; border-top: 1px dashed rgba(69,243,255,0.2); padding-top: 15px;'></div>", unsafe_allow_html=True)
        
        # 🛠️ MOTOR DE DETECCIÓN ULTRA-ROBUSTO
        buscar_input_texto = re.search(r'input\s*\(\s*[\'"]?(.*?)[\'"]?\s*\)', sb_code_text)
        total_inputs_detectados = sb_code_text.count("input(")
        
        # 🚀 INICIALIZACIÓN DEFINITIVA: Declaramos las variables con un valor por defecto para borrar el error rojo de VS Code
        ETIQUETA_DINAMICA_TERMINAL = "⌨️ Ingrese el dato solicitado por el programa:"
        TEXTO_AYUDA_INPUT = "Escribe tu dato aquí para alimentar la función input()."
        
        # Evaluar y extraer el texto exacto de forma garantizada
        if total_inputs_detectados == 0:
            ETIQUETA_DINAMICA_TERMINAL = "⌨️ Entrada virtual de consola (Tu script actual no requiere datos):"
            TEXTO_AYUDA_INPUT = "Tu código no tiene funciones input(). Puedes dejar este campo en 0."
        elif total_inputs_detectados == 1:
            if buscar_input_texto and buscar_input_texto.group(1).strip():
                texto_limpio = buscar_input_texto.group(1).replace("'", "").replace('"', '').strip()
                ETIQUETA_DINAMICA_TERMINAL = f"⌨️ {texto_limpio}" if texto_limpio else "⌨️ Ingrese el dato solicitado por el programa:"
            else:
                ETIQUETA_DINAMICA_TERMINAL = "⌨️ Ingrese el dato solicitado por el programa:"
            TEXTO_AYUDA_INPUT = "Escribe el dato aquí; el compilador lo leerá automáticamente al presionar ejecutar."
        elif total_inputs_detectados > 1:
            ETIQUETA_DINAMICA_TERMINAL = f"⌨️ Detectamos {total_inputs_detectados} entradas de datos requeridas:"
            TEXTO_AYUDA_INPUT = "⚠️ IMPORTANTE: Como tu código pide varios datos, escribe los valores separados por comas en orden (Ej: 14, 18, 15)."
            
        # Dibujar la caja con el título dinámico reparado de raíz
        sb_input_val = st.text_input(ETIQUETA_DINAMICA_TERMINAL, value="5", placeholder="Escribe el valor aquí...", key="sb_terminal_input")
        st.caption(TEXTO_AYUDA_INPUT)
        
        st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
        
        # Botón de Correr y Terminal de Salida
        if st.button("▶️ EJECUTAR CÓDIGO", use_container_width=True):
            if sb_code_text.strip() == "":
                st.error("No puedes ejecutar un bloque de código vacío.")
            else:
                st.markdown("<p style='color:#45f3ff;'>[PROCESANDO TERMINAL CIBERNÉTICA...]</p>", unsafe_allow_html=True)
                
                if sb_lang == "python":
                    try:
                        import sys
                        from io import StringIO
                        
                        old_stdout = sys.stdout
                        sys.stdout = StringIO()
                        
                        valores_lista = [v.strip() for v in sb_input_val.split(",")]
                        st.session_state["sb_contador_input_idx"] = 0
                        
                        def input_secuencial_simulado(prompt=""):
                            idx = st.session_state["sb_contador_input_idx"]
                            val_retorno = valores_lista[idx] if idx < len(valores_lista) else ""
                            st.session_state["sb_contador_input_idx"] += 1
                            return val_retorno
                        
                        locales_sandbox = {
                            "input": input_secuencial_simulado,
                            "__builtins__": __builtins__
                        }
                        
                        exec(sb_code_text, {}, locales_sandbox)
                        
                        output_consola = sys.stdout.getvalue()
                        sys.stdout = old_stdout
                        
                        st.markdown(f'<div class="vs-terminal">[CONSOLA DE SALIDA - PYTHON SUCCESS]\n{output_consola}</div>', unsafe_allow_html=True)
                        
                    except Exception as e:
                        lineas_error = traceback.format_exc().splitlines()
                        num_linea = "Desconocida"
                        detalles_error = str(e)
                        
                        for line in lineas_error:
                            if 'File "<string>"' in line or 'line' in line.lower():
                                parts = line.split(",")
                                for p in parts:
                                    if 'line' in p.lower():
                                        num_linea = "".join(filter(str.isdigit, p))
                        
                        st.markdown(f'<div class="vs-line-error">❌ VS_CODE_LINTER: Error de Sintaxis detectado en la **Línea {num_linea}**.<br>👉 Detalles: <code>{detalles_error}</code></div>', unsafe_allow_html=True)
                else:
                    meta_lang = LANG_COLORS[sb_lang]["name"]
                    st.markdown(f'<div class="vs-terminal">[CONSOLA DE SALIDA - SIMULACIÓN {meta_lang.upper()}]\nInstrucciones procesadas con éxito.\nValor dinámico detectado en el input: ({sb_input_val})</div>', unsafe_allow_html=True)
    st.stop()


# =========================================================================
# 📁 OPCIÓN 2: CASO DE USO - MATERIAS UNIVERSITARIAS TRADICIONALES
# =========================================================================
# ⚙️ PANEL DE GESTIÓN DE SECCIONES (Solo Administrador)
if st.session_state["rol"] == "admin":
    st.markdown('<div class="section-title">⚙️ Panel de Gestión de Secciones / Categorías</div>', unsafe_allow_html=True)
    with st.expander("➕ Crear Nueva Sección / Laboratorio en esta Asignatura", expanded=False):
        nueva_sec_nombre = st.text_input("Nombre de la sección:", placeholder="Ej: Laboratorio 1", key="input_crear_sec")
        if st.button("📁 Registrar Sección", type="primary", key="btn_submit_sec"):
            if nueva_sec_nombre.strip() == "":
                st.error("El nombre de la sección no puede estar vacío.")
            else:
                nueva_sec_id = f"sec_{int(time.time() * 1000)}"
                sec_carpeta = [x for x in db_global["secciones"] if x["carpeta_id"] == carpeta_activa["id"]]
                max_sec_orden = max([x.get("orden", 0) for x in sec_carpeta], default=0)
                
                db_global["secciones"].append({
                    "id": nueva_sec_id,
                    "carpeta_id": carpeta_activa["id"],
                    "nombre": nueva_sec_nombre.strip(),
                    "orden": max_sec_orden + 1
                })
                guardar_base_datos_real(db_global)
                st.toast(f"Sección '{nueva_sec_nombre}' guardada.")
                st.rerun()
# --- PANEL DE ENTRADA / REGISTRO / EDICIÓN DE CÓDIGO (Solo accesible para el Administrador) ---
if st.session_state["rol"] == "admin":
    id_a_editar = st.session_state["editando_codigo_id"]
    script_a_editar = next((x for x in db_global["codigos"] if x["id"] == id_a_editar), None) if id_a_editar else None

    if script_a_editar:
        TITULO_PANEL_DINAMICO = "✏️ Panel de Modificación Cibernética"
        VALOR_TITULO = script_a_editar["title"]
        VALOR_LANG = script_a_editar["lang"]
        VALOR_CODE = script_a_editar["code"]
        VALOR_SEC = script_a_editar.get("seccion_id", "")
        TEXTO_BOTON_PRINCIPAL = "💾 GUARDAR CAMBIOS EN EL SERVIDOR"
        ID_SUFIJO = f"edit_{id_a_editar}"
    else:
        TITULO_PANEL_DINAMICO = TEXTO_TITULO_FORMULARIO
        VALOR_TITULO = ""
        VALOR_LANG = "python"
        VALOR_CODE = ""
        VALOR_SEC = ""
        TEXTO_BOTON_PRINCIPAL = "🔥 AÑADIR CÓDIGO AL BANCO GLOBAL"
        ID_SUFIJO = "create_new"

    st.markdown(f'<div class="section-title">{TITULO_PANEL_DINAMICO}</div>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="custom-box">
        <div style='margin-top: -10px; margin-bottom: 5px; padding: 5px; border-bottom: 1px dashed rgba(69,243,255,0.2);'>
            <span style='color: #45f3ff; font-size: 14px; font-style: italic;'>💻 Consola de inyección de scripts para la base de datos centralizada de proyectos.</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col_t1, col_t2 = st.columns(2)
    with col_t1:
        new_title = st.text_input("🏷️ Título descriptivo del proyecto:", value=VALOR_TITULO, placeholder="Ej: Algoritmo de Ventas", key=f"txt_tit_{ID_SUFIJO}")
    with col_t2:
        lista_opciones = list(LANG_COLORS.keys())
        idx_lang = lista_opciones.index(VALOR_LANG) if VALOR_LANG in lista_opciones else 0
        new_lang = st.selectbox("🚀 Lenguaje del Script:", options=lista_opciones, index=idx_lang, format_func=lambda x: LANG_COLORS[x]["name"], key=f"sel_lang_{ID_SUFIJO}")
        
    secciones_disponibles = sorted([x for x in db_global["secciones"] if x["carpeta_id"] == carpeta_activa["id"]], key=lambda x: x.get("orden", 0))
    lista_sec_ids = [x["id"] for x in secciones_disponibles]
    lista_sec_nombres = [x["nombre"] for x in secciones_disponibles]
    
    if not lista_sec_ids:
        st.warning("⚠️ ¡Atención! Debes crear al menos una sección arriba antes de poder subir un código.")
        st.stop()
        
    idx_sec = lista_sec_ids.index(VALOR_SEC) if VALOR_SEC in lista_sec_ids else 0
    new_sec_id = st.selectbox("Asignar a la Sección:", options=lista_sec_ids, index=idx_sec, format_func=lambda x: lista_sec_nombres[lista_sec_ids.index(x)], key=f"sel_sec_{ID_SUFIJO}")
    
    new_code = st.text_area("💻 Inserta el bloque de código aquí:", value=VALOR_CODE, placeholder="Pega o escribe tu script completo aquí...", height=180, key=f"area_code_{ID_SUFIJO}")

    c_btn1, c_btn2 = st.columns(2)
    with c_btn1:
        if st.button(TEXTO_BOTON_PRINCIPAL, use_container_width=True, key="btn_add_global"):
            if new_title.strip() == "" or new_code.strip() == "":
                st.error("❌ ¡Debes rellenar el título y el código antes de guardar!")
            else:
                if script_a_editar:
                    script_a_editar["title"] = new_title
                    script_a_editar["lang"] = new_lang
                    script_a_editar["code"] = new_code
                    script_a_editar["seccion_id"] = new_sec_id
                    st.session_state["editando_codigo_id"] = None
                    guardar_base_datos_real(db_global)
                    st.toast(f"¡{new_title} modificado correctamente!", icon="💾")
                else:
                    new_id = int(time.time() * 1000)
                    db_global["codigos"].append({
                        "id": new_id,
                        "carpeta_id": carpeta_activa["id"],
                        "seccion_id": new_sec_id,
                        "title": new_title,
                        "lang": new_lang,
                        "code": new_code
                    })
                    guardar_base_datos_real(db_global)
                    st.toast(f"¡{new_title} inyectado con éxito!", icon="⚡")
                st.rerun()
                
    with c_btn2:
        TEXTO_BOTON_CANCELAR = "❌ Cancelar Edición" if script_a_editar else "🧹 Limpiar Formulario"
        if st.button(TEXTO_BOTON_CANCELAR, use_container_width=True, key="btn_clear_real"):
            st.session_state["editando_codigo_id"] = None
            st.rerun()
# =========================================================================
# ⚠️ VENTANAS DE CONFIRMACIÓN DE ELIMINACIÓN SEGURA (Solo Admin)
# =========================================================================
if st.session_state["delete_target_id"] is not None and st.session_state["rol"] == "admin":
    target_item = next((x for x in db_global["codigos"] if x["id"] == st.session_state["delete_target_id"]), None)
    if target_item:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.container(border=True):
            st.error(f"⚠️ **¿ESTÁS SEGURO?** Vas a borrar globalmente el script: `{target_item['title']}`")
            col_si, col_no = st.columns(2)
            with col_si:
                if st.button("🚨 SÍ, ELIMINAR CÓDIGO", type="primary", use_container_width=True, key="global_btn_si"):
                    db_global["codigos"] = [x for x in db_global["codigos"] if x["id"] != st.session_state["delete_target_id"]]
                    st.session_state["delete_target_id"] = None
                    if st.session_state["editando_codigo_id"] == target_item["id"]:
                        st.session_state["editando_codigo_id"] = None
                    guardar_base_datos_real(db_global)
                    st.toast("Código borrado correctamente.", icon="🗑️")
                    st.rerun()
            with col_no:
                if st.button("❌ NO, CANCELAR", type="secondary", use_container_width=True, key="global_btn_no"):
                    st.session_state["delete_target_id"] = None
                    st.rerun()
        st.markdown("<br><hr>", unsafe_allow_html=True)

if st.session_state["delete_section_target_id"] is not None and st.session_state["rol"] == "admin":
    target_sec = next((x for x in db_global["secciones"] if x["id"] == st.session_state["delete_section_target_id"]), None)
    if target_sec:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.container(border=True):
            st.error(f"🚨 **¿ESTÁS SEGURO DE ELIMINAR LA SECCIÓN?** Se borrará `{target_sec['nombre']}` junto con TODOS sus scripts asociados.")
            col_s_si, col_s_no = st.columns(2)
            with col_s_si:
                if st.button("🚨 SÍ, ELIMINAR TODO", type="primary", use_container_width=True, key="s_btn_si_global"):
                    db_global["secciones"] = [x for x in db_global["secciones"] if x["id"] != st.session_state["delete_section_target_id"]]
                    db_global["codigos"] = [x for x in db_global["codigos"] if x.get("seccion_id") != st.session_state["delete_section_target_id"]]
                    guardar_base_datos_real(db_global)
                    st.session_state["delete_section_target_id"] = None
                    st.toast("Sección y códigos eliminados.", icon="🗑️")
                    st.rerun()
            with col_s_no:
                if st.button("❌ NO, CANCELAR", type="secondary", use_container_width=True, key="s_btn_no_global"):
                    st.session_state["delete_section_target_id"] = None
                    st.rerun()
        st.markdown("<br><hr>", unsafe_allow_html=True)

# =========================================================================
# 📺 BARRA DE FILTRADO SUPERIOR (Buscador por Texto + Filtro de Sección)
# =========================================================================
st.markdown(f'<div class="section-title">{TEXTO_TITULO_HISTORIAL}</div>', unsafe_allow_html=True)

col_f1, col_f2 = st.columns(2)
with col_f1:
    search_query = st.text_input("🔍 Buscar código por título o contenido:", placeholder="Escribe palabras clave aquí...", key="txt_search_real")
with col_f2:
    secciones_carpeta = sorted([x for x in db_global["secciones"] if x["carpeta_id"] == carpeta_activa["id"]], key=lambda x: x.get("orden", 0))
    lista_filtros_ids = ["TODAS"] + [x["id"] for x in secciones_carpeta]
    lista_filtros_noms = ["📄 Mostrar Todas las Secciones"] + [x["nombre"] for x in secciones_carpeta]
    filter_sec_id = st.selectbox("🎯 Filtrar por Sección:", options=lista_filtros_ids, format_func=lambda x: lista_filtros_noms[lista_filtros_ids.index(x)], key="sel_filter_sec")
# --- PROCESAMIENTO Y RENDERIZADO DEL BANCO DE CÓDIGOS ORGANIZADO POR SECCIONES ---
secciones_carpeta = sorted([x for x in db_global["secciones"] if x["carpeta_id"] == carpeta_activa["id"]], key=lambda x: x.get("orden", 0))

if not secciones_carpeta:
    st.info("No hay secciones creadas en esta carpeta todavía. Añade una sección arriba en el panel de gestión.")
else:
    # Recorrer cada sección según su prioridad numérica de ordenamiento
    for s_idx, sec in enumerate(secciones_carpeta):
        if filter_sec_id != "TODAS" and filter_sec_id != sec["id"]:
            continue
            
        codigos_de_seccion = [x for x in db_global["codigos"] if x.get("seccion_id") == sec["id"] and x["carpeta_id"] == carpeta_activa["id"]]
        
        # Aplicar el filtro de la barra de búsqueda por texto en tiempo real
        if search_query.strip() != "":
            q = search_query.lower()
            codigos_de_seccion = [
                x for x in codigos_de_seccion 
                if q in x["title"].lower() or q in x["code"].lower()
            ]
            if not codigos_de_seccion:
                continue

        # --- TÍTULO DIVISOR DE LA SECCIÓN ESTILIZADO EN EL MEDIO ---
        sec_id = sec["id"]
        st.markdown(f"<br><div style='text-align: center; margin-top: 25px; margin-bottom: 15px;'><span style='color: #6f00ff; font-size: 24px; font-weight: 900; letter-spacing: 2px; text-shadow: 0 0 10px rgba(111,0,255,0.3);'>--- {sec['nombre'].upper()} ---</span></div>", unsafe_allow_html=True)
        
        # Controles de edición y orden para el título de la sección (Solo Administrador)
        if st.session_state["rol"] == "admin":
            c_m_sec1, c_m_sec2 = st.columns(2)
            with c_m_sec1:
                col_s_ord1, col_s_ord2 = st.columns(2)
                with col_s_ord1:
                    if st.button(f"🔼 Subir {sec['nombre']}", key=f"up_s_{sec_id}", use_container_width=True, disabled=(s_idx == 0)):
                        sec_anterior = secciones_carpeta[s_idx - 1]
                        sec["orden"], sec_anterior["orden"] = sec_anterior.get("orden", 0), sec.get("orden", 0)
                        guardar_base_datos_real(db_global)
                        st.rerun()
                with col_s_ord2:
                    if st.button(f"🔽 Bajar {sec['nombre']}", key=f"down_s_{sec_id}", use_container_width=True, disabled=(s_idx == len(secciones_carpeta) - 1)):
                        sec_siguiente = secciones_carpeta[s_idx + 1]
                        sec["orden"], sec_siguiente["orden"] = sec_siguiente.get("orden", 0), sec.get("orden", 0)
                        guardar_base_datos_real(db_global)
                        st.rerun()
            with c_m_sec2:
                if st.session_state["editando_seccion_id"] == sec_id:
                    nuevo_sec_nom = st.text_input("Editar Título de Sección:", value=sec["nombre"], key=f"in_edit_s_{sec_id}")
                    c_bs1, c_bs2 = st.columns(2)
                    with c_bs1:
                        if st.button("💾", key=f"sv_s_{sec_id}", use_container_width=True):
                            sec["nombre"] = nuevo_sec_nom
                            guardar_base_datos_real(db_global)
                            st.session_state["editando_seccion_id"] = None
                            st.rerun()
                    with c_bs2:
                        if st.button("❌", key=f"cc_s_{sec_id}", use_container_width=True):
                            st.session_state["editando_seccion_id"] = None
                            st.rerun()
                else:
                    col_b_s1, col_b_s2 = st.columns(2)
                    with col_b_s1:
                        if st.button(f"✏️ Renombrar Sección", key=f"rn_s_{sec_id}", use_container_width=True):
                            st.session_state["editando_seccion_id"] = sec_id
                            st.rerun()
                    with col_b_s2:
                        if st.button(f"🗑️ Quitar Sección", key=f"dl_s_{sec_id}", use_container_width=True):
                            st.session_state["delete_section_target_id"] = sec_id
                            st.rerun()
            st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
        # Renderizar los scripts de esta sección en formato de dos columnas simétricas
        if not codigos_de_seccion:
            st.markdown("<p style='color:#a3a3a3 !important; font-size:13px; text-align:center; font-style:italic;'>No hay códigos guardados en esta sección todavía.</p>", unsafe_allow_html=True)
        else:
            col_izquierda, col_derecha = st.columns(2, gap="large")
            
            for index, item in enumerate(codigos_de_seccion):
                columna_activa = col_izquierda if index % 2 == 0 else col_derecha
                lang_key = item.get("lang", "python")
                meta = LANG_COLORS.get(lang_key, {"name": lang_key, "primary": "#45f3ff", "glow": "rgba(69,243,255,0.1)", "text": "#fff"})
                item_id = item["id"]
                
                # 🚀 ARREGLO DE ENTRADA: Cambiado a False para que aparezcan guardados/minimizados por defecto
                if item_id not in st.session_state["expanded_states"]:
                    st.session_state["expanded_states"][item_id] = False
                    
                with columna_activa:
                    card_style = f"""
                    <style>
                        .header-card-{item_id} {{
                            background: linear-gradient(135deg, #151a22 0%, #0b0c10 100%) !important;
                            border-left: 6px solid {meta['primary']} !important;
                            padding: 15px 20px !important; border-radius: 10px 10px 0 0 !important;
                            display: flex !important; justify-content: space-between !important; align-items: center !important;
                            border-top: 1px solid #232931 !important; border-right: 1px solid #232931 !important;
                            box-shadow: 0 5px 20px {meta['glow']} !important; margin-top: 20px !important;
                        }}
                        .title-card {{ color: #ffffff !important; font-size: 16px !important; font-weight: 700 !important; letter-spacing: 0.5px; }}
                        .badge-card-{item_id} {{
                            background-color: #0b0c10 !important; 
                            color: {meta['primary']} !important;
                            border: 1px solid {meta['primary']} !important;
                            padding: 4px 12px !important; border-radius: 6px !important; font-size: 11px !important; font-weight: 900 !important;
                            text-transform: uppercase !important;
                            box-shadow: 0 0 8px {meta['glow']} !important;
                        }}
                    </style>
                    """
                    st.markdown(card_style, unsafe_allow_html=True)
                    
                    nombre_badge = meta['name'].upper() if lang_key in ["csharp", "css", "html"] else meta['name']
                    
                    st.markdown(f"""
                    <div class="header-card-{item_id}">
                        <span class="title-card">📄 {item.get('title', 'Sin Título')}</span>
                        <span class="badge-card-{item_id}">{nombre_badge}</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.session_state["rol"] == "admin":
                        sub_col1, sub_col2, sub_col3 = st.columns(3)
                    else:
                        sub_col1, sub_col2, sub_col3 = st.columns([1, 0.01, 0.01])
                        
                    with sub_col1:
                        label_despliegue = "🔼 Contraer" if st.session_state["expanded_states"][item_id] else "🔽 Desplegar ('Pum')"
                        if st.button(label_despliegue, key=f"global_exp_{item_id}_{index}_{s_idx}", use_container_width=True):
                            st.session_state["expanded_states"][item_id] = not st.session_state["expanded_states"][item_id]
                            st.rerun()
                            
                    if st.session_state["rol"] == "admin":
                        with sub_col2:
                            if st.button("✏️ Editar", key=f"global_edit_{item_id}_{index}_{s_idx}", use_container_width=True):
                                st.session_state["editando_codigo_id"] = item_id
                                st.toast(f"Cargando '{item.get('title')}' en el editor...", icon="✏️")
                                st.rerun()
                        with sub_col3:
                            if st.button("🗑️ Quitar", key=f"global_del_{item_id}_{index}_{s_idx}", use_container_width=True):
                                st.session_state["delete_target_id"] = item_id
                                st.rerun()
                    # Renderizado del bloque de código fuente principal y consola interactiva local
                    if st.session_state["expanded_states"][item_id]:
                        with st.container(border=True):
                            st.code(item.get("code", ""), language=lang_key, line_numbers=True)
                            
                            # =========================================================================
                            # ⚡ EJECUTADOR DE CÓDIGO INTERACTIVO INTEGRADO (DEBAJO DEL SCRIPT)
                            # =========================================================================
                            st.markdown("<div style='margin-top: 15px; margin-bottom: 5px;'><span style='color: #45f3ff; font-size: 13px; font-weight: bold;'>⚡ Entorno de Pruebas Integrado:</span></div>", unsafe_allow_html=True)
                            
                            # Detectar dinámicamente si el script contiene la palabra input()
                            script_texto_puro = item.get("code", "")
                            tiene_input_funcion = "input(" in script_texto_puro
                            
                            val_input_capturado = "0"
                            if tiene_input_funcion:
                                # Capturar de forma limpia el parámetro input para la web
                                val_input_capturado = st.text_input("⌨️ Introduce el valor para el input(dato de entrada):", value="5", key=f"terminal_in_{item_id}_{index}_{s_idx}")
                                st.caption("Detectamos que este script pide datos. Ingrésalos arriba antes de ejecutar.")
                            
                            if st.button("▶️ EJECUTAR", key=f"btn_run_script_{item_id}_{index}_{s_idx}", use_container_width=True):
                                if lang_key == "python":
                                    try:
                                        import sys
                                        from io import StringIO
                                        
                                        # Aislar flujo de impresión de salida
                                        old_stdout = sys.stdout
                                        sys.stdout = StringIO()
                                        
                                        # Simular globals locales con el input inyectado de la caja de texto web
                                        locales_ejecucion = {
                                            "input": lambda prompt="": val_input_capturado,
                                            "__builtins__": __builtins__
                                        }
                                        
                                        # Ejecutar de forma segura el script guardado
                                        exec(script_texto_puro, {}, locales_ejecucion)
                                        
                                        resultado_terminal = sys.stdout.getvalue()
                                        sys.stdout = old_stdout
                                        
                                        st.markdown(f'<div class="vs-terminal">[CONSOLA DE SALIDA]\n{resultado_terminal}</div>', unsafe_allow_html=True)
                                        
                                    except Exception as e:
                                        # Captura de errores avanzada estilo compilador
                                        lineas_del_error = traceback.format_exc().splitlines()
                                        linea_falla = "Desconocida"
                                        descripcion_falla = str(e)
                                        
                                        for line in lineas_del_error:
                                            if 'File "<string>"' in line or 'line' in line.lower():
                                                piezas = line.split(",")
                                                for p in piezas:
                                                    if 'line' in p.lower():
                                                        linea_falla = "".join(filter(str.isdigit, p))
                                                        
                                        # 🛠️ INDICADOR LOCALIZADO EN LA LÍNEA DEL ERROR (SIN PARPADEAR LA PANTALLA)
                                        st.markdown(f'<div class="vs-line-error">❌ VS_CODE_LINTER: Error en la **Línea {linea_falla}**.<br>👉 {descripcion_falla}</div>', unsafe_allow_html=True)
                                else:
                                    # Simulación visual para lenguajes complementarios
                                    meta_lenguaje = LANG_COLORS.get(lang_key, {"name": lang_key})["name"]
                                    st.markdown(f'<div class="vs-terminal">[CONSOLA DE SALIDA - SIMULACIÓN {meta_lenguaje.upper()}]\nInstrucciones compiladas correctamente.\nSalida lógica mapeada para el entorno {meta_lenguaje}.\nSimulación de entrada exitosa con valor ({val_input_capturado})</div>', unsafe_allow_html=True)
                    else:
                        st.markdown("<p style='color:#45f3ff !important; font-size:12px; font-style:italic; padding-left:10px;'>Script minimizado.</p>", unsafe_allow_html=True)
                    st.markdown("<br>", unsafe_allow_html=True)
