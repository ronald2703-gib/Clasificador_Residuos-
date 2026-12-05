
/* ==========================================
   ECOFILTRO - RESULTADOS DEL CLASIFICADOR
========================================== */


/* MATERIALES DEL MODELO */

const MATERIAL_LABELS = {
    "green-glass": "Vidrio verde",
    "white-glass": "Vidrio blanco",
    "brown-glass": "Vidrio marrón",
    "plastic": "Plástico",
    "plastic_bottle": "Botella de plástico",
    "cardboard": "Cartón",
    "paper": "Papel",
    "metal": "Metal",
    "biological": "Residuo orgánico",
    "trash": "Residuo no aprovechable",
    "clothes": "Ropa",
    "shoes": "Calzado",
    "battery": "Pila"
};


/* CONFIGURACIÓN DE CANECAS */

const BIN_CONFIG = {
    blanca: {
        label: "Caneca Blanca",
        className: "result-bin--blanca",
        description: "Deposita aquí residuos aprovechables limpios y secos.",
        imageKey: "blanca"
    },

    verde: {
        label: "Caneca Verde",
        className: "result-bin--verde",
        description: "Deposita aquí residuos orgánicos aprovechables.",
        imageKey: "verde"
    },

    negra: {
        label: "Caneca Negra",
        className: "result-bin--negra",
        description: "Deposita aquí residuos no aprovechables.",
        imageKey: "negra"
    },

    ninguna: {
        label: "Sin caneca asignada",
        className: "result-bin--default",
        description: "No se asignó una caneca para este residuo.",
        imageKey: null
    }
};


/* ==========================================
   FUNCIONES AUXILIARES
========================================== */

function obtenerElemento(id) {
    return document.getElementById(id);
}


// Mostrar la sección completa de resultados.
function mostrarSeccionResultados() {
    const section = obtenerElemento("result-section");

    if (section) {
        section.hidden = false;
    }
}


// Controlar la visibilidad de los estados.
function actualizarVisibilidad({ loading, error, empty, card }) {
    const status = obtenerElemento("result-status");
    const errorElement = obtenerElemento("result-error");
    const emptyElement = obtenerElemento("result-empty");
    const cardElement = obtenerElemento("result-card");

    if (status) status.hidden = !loading;
    if (errorElement) errorElement.hidden = !error;
    if (emptyElement) emptyElement.hidden = !empty;
    if (cardElement) cardElement.hidden = !card;
}


// Traducir el material identificado.
function formatearMaterial(material) {
    const clave = String(material).trim().toLowerCase();

    if (MATERIAL_LABELS[clave]) {
        return MATERIAL_LABELS[clave];
    }

    return clave
        .replace(/[-_]+/g, " ")
        .replace(/\b\p{L}/gu, letra =>
            letra.toLocaleUpperCase("es-CO")
        );
}


// Obtener la configuración de la caneca.
function obtenerConfiguracionCaneca(binColor) {
    const clave = String(binColor ?? "")
        .trim()
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .toLowerCase();

    return BIN_CONFIG[clave] || BIN_CONFIG.ninguna;
}


/* ==========================================
   MOSTRAR ESTADO DE ANÁLISIS
========================================== */

function mostrarEstado(mensaje = "Analizando residuo...") {

    mostrarSeccionResultados();

    actualizarVisibilidad({
        loading: true,
        error: false,
        empty: false,
        card: false
    });

    const statusText = obtenerElemento("result-status-text");

    if (statusText) {
        statusText.textContent = mensaje;
    }
}


/* ==========================================
   MOSTRAR ERRORES
========================================== */

function mostrarError(mensaje) {

    mostrarSeccionResultados();

    actualizarVisibilidad({
        loading: false,
        error: true,
        empty: false,
        card: false
    });

    const errorText = obtenerElemento("result-error-text");

    if (errorText) {
        errorText.textContent =
            mensaje || "No se pudo analizar la imagen. Inténtalo nuevamente.";
    }
}


/* ==========================================
   ACTUALIZAR IMAGEN DE LA CANECA
========================================== */

function actualizarImagenCaneca(binConfig) {

    const bin = obtenerElemento("result-bin");
    const binVisual = obtenerElemento("result-bin-visual");
    const binImage = obtenerElemento("result-bin-image");

    if (!bin || !binVisual || !binImage) {
        console.error("No se encontraron los elementos de la ilustración.");
        return;
    }

    // Cuando no existe una caneca asignada.
    if (!binConfig.imageKey) {
        binVisual.hidden = true;
        bin.classList.add("result-bin--without-image");
        return;
    }

    // Buscar la imagen correspondiente al color.
    const imagePath = binImage.dataset[binConfig.imageKey];

    if (!imagePath) {
        console.error("No se encontró la ruta de la ilustración.");
        binVisual.hidden = true;
        return;
    }

    // Actualizar imagen.
    binImage.src = imagePath;
    binImage.alt = `Ilustración 3D de ${binConfig.label}`;

    binVisual.hidden = false;
    bin.classList.remove("result-bin--without-image");
}


/* ==========================================
   MOSTRAR RESULTADO DE LA IA
========================================== */

function mostrarResultado(datos) {

    // Validar respuesta recibida.
    if (
        !datos ||
        typeof datos !== "object" ||
        !datos.material ||
        !datos.bin_color ||
        typeof datos.recyclable !== "boolean" ||
        !Number.isFinite(Number(datos.confidence))
    ) {
        mostrarError(
            "La respuesta del servidor no tiene el formato esperado."
        );

        return false;
    }


    // Mostrar sección completa.
    mostrarSeccionResultados();


    // MATERIAL IDENTIFICADO.
    obtenerElemento("result-material").textContent =
        formatearMaterial(datos.material);

    obtenerElemento("result-material-key").textContent =
        datos.material;


    // RECICLABILIDAD.
    const recyclable = obtenerElemento("result-recyclable");

    recyclable.textContent = datos.recyclable
        ? "Sí, reciclable"
        : "No reciclable";

    recyclable.className = datos.recyclable
        ? "result-badge result-badge--yes"
        : "result-badge result-badge--no";


    // CANECA RECOMENDADA.
    const bin = obtenerElemento("result-bin");

    const binConfig = obtenerConfiguracionCaneca(datos.bin_color);

    bin.className = `result-bin ${binConfig.className}`;

    obtenerElemento("result-bin-name").textContent =
        binConfig.label;

    obtenerElemento("result-bin-description").textContent =
        binConfig.description;


    // ACTUALIZAR ILUSTRACIÓN 3D.
    actualizarImagenCaneca(binConfig);


    // CONFIANZA DEL MODELO.
    const confidence = Math.min(
        100,
        Math.max(0, Number(datos.confidence) * 100)
    );

    const confidenceFormat = new Intl.NumberFormat("es-CO", {
        minimumFractionDigits: 1,
        maximumFractionDigits: 1
    });

    obtenerElemento("result-confidence").textContent =
        `${confidenceFormat.format(confidence)} %`;

    const progress = obtenerElemento("result-progress");

    progress.setAttribute(
        "aria-valuenow",
        confidence.toFixed(1)
    );

    obtenerElemento("result-progress-bar").style.width =
        `${confidence}%`;


    // INSTRUCCIÓN DE DISPOSICIÓN.
    obtenerElemento("result-instruction").textContent =
        datos.instruction ||
        "Consulta las indicaciones para disponer este residuo.";


    // MOSTRAR TARJETA FINAL.
    actualizarVisibilidad({
        loading: false,
        error: false,
        empty: false,
        card: true
    });

    return true;
}


/* ==========================================
   FUNCIONES DISPONIBLES PARA MAEL
========================================== */

window.mostrarResultado = mostrarResultado;
window.mostrarError = mostrarError;
window.mostrarEstado = mostrarEstado;
