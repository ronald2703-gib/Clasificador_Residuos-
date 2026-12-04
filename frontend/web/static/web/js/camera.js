/* ==========================================
   ECOFILTRO - CÁMARA Y ENVÍO A LA API
   Usa las funciones de results.js:
   mostrarEstado, mostrarError, mostrarResultado
========================================== */

(function () {
    "use strict";

    const contenedor = document.querySelector("[data-backend-url]");
    const BACKEND = (contenedor ? contenedor.dataset.backendUrl : "").replace(/\/+$/, "");
    const URL_CLASIFICAR = `${BACKEND}/api/v1/waste/classify`;

    const video = document.getElementById("video");
    const canvas = document.getElementById("canvas");
    const boton = document.getElementById("btn-analizar");
    const estadoCamara = document.getElementById("camera-status");

    if (!video || !canvas || !boton) {
        console.error("camera.js: faltan elementos (video, canvas o btn-analizar).");
        return;
    }

    function textoEstado(texto) {
        if (estadoCamara) estadoCamara.textContent = texto;
    }

    // Despertar el backend (los servicios gratis se duermen).
    function despertarBackend() {
        if (!BACKEND) return;
        fetch(`${BACKEND}/health`).catch(() => {});
    }

    async function iniciarCamara() {
        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
            textoEstado("Cámara no disponible");
            window.mostrarError(
                "Tu navegador no permite usar la cámara. Abre la página con HTTPS o desde otro navegador."
            );
            return;
        }

        try {
            let stream;
            try {
                stream = await navigator.mediaDevices.getUserMedia({
                    video: { facingMode: { ideal: "environment" } },
                    audio: false
                });
            } catch (e) {
                stream = await navigator.mediaDevices.getUserMedia({
                    video: true,
                    audio: false
                });
            }
            video.srcObject = stream;
            await video.play().catch(() => {});
            textoEstado("Cámara lista");
            boton.disabled = false;
        } catch (e) {
            console.error(e);
            textoEstado("Sin acceso a la cámara");
            window.mostrarError(
                "No pudimos abrir la cámara. Revisa los permisos del navegador e inténtalo de nuevo."
            );
        }
    }

    function capturarFoto() {
        const ancho = video.videoWidth;
        const alto = video.videoHeight;

        if (!ancho || !alto) return Promise.resolve(null);

        // Reducir el tamaño para que la subida sea rápida.
        const maximo = 1024;
        const escala = Math.min(1, maximo / Math.max(ancho, alto));
        canvas.width = Math.round(ancho * escala);
        canvas.height = Math.round(alto * escala);
        canvas.getContext("2d").drawImage(video, 0, 0, canvas.width, canvas.height);

        return new Promise((resolver) => canvas.toBlob(resolver, "image/jpeg", 0.85));
    }

    const MENSAJES = {
        400: "El archivo enviado no es una imagen válida.",
        413: "La imagen es demasiado grande.",
        503: "El modelo no está disponible en este momento. Inténtalo en un minuto."
    };

    async function analizar() {
        boton.disabled = true;
        window.mostrarEstado("Analizando residuo...");

        try {
            const foto = await capturarFoto();
            if (!foto) {
                throw new Error("La cámara aún no está lista. Espera un segundo e inténtalo de nuevo.");
            }

            const datos = new FormData();
            datos.append("file", foto, "captura.jpg");

            const controlador = new AbortController();
            const limite = setTimeout(() => controlador.abort(), 90000);

            let respuesta;
            try {
                respuesta = await fetch(URL_CLASIFICAR, {
                    method: "POST",
                    body: datos,
                    signal: controlador.signal
                });
            } finally {
                clearTimeout(limite);
            }

            if (!respuesta.ok) {
                throw new Error(MENSAJES[respuesta.status] || `Error del servidor (${respuesta.status}).`);
            }

            const json = await respuesta.json();
            window.mostrarResultado(json);
        } catch (e) {
            console.error(e);
            const sinRed = e.name === "AbortError" || e instanceof TypeError;
            window.mostrarError(
                sinRed
                    ? "No pudimos conectar con el servidor. Puede estar despertando; espera un minuto e inténtalo otra vez."
                    : e.message
            );
        } finally {
            boton.disabled = false;
        }
    }

    boton.addEventListener("click", analizar);
    despertarBackend();
    iniciarCamara();
})();
