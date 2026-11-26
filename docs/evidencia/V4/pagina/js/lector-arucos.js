(() => {
    const sala = new URLSearchParams(location.search).get("room") || "sala";
    const video = document.querySelector("#camara");
    const canvas = document.querySelector("#captura");
    const estado = document.querySelector("#estado");
    const seleccion = document.querySelector("#seleccion");
    const botonIniciar = document.querySelector("#iniciar");
    const botonDetener = document.querySelector("#detener");
    const volver = document.querySelector("#volver");
    const contexto = canvas.getContext("2d");
    const carrerasPorId = new Map([
        [0, { area: "Tecnología", career: "Ingeniería en Electricidad" }],
        [1, { area: "Tecnología", career: "Ingeniería en Prevención de Riesgos" }],
        [2, { area: "Salud", career: "Obstetricia y Puericultura" }],
        [3, { area: "Humanidades", career: "Filosofía" }],
        [4, { area: "Educación", career: "Pedagogía en Educación de Párvulos" }]
    ]);

    let stream = null;
    let escaneando = false;
    let ultimoId = null;
    let temporizador = null;

    volver.href = `./?room=${encodeURIComponent(sala)}`;

    function mostrarEstado(mensaje, error = false) {
        estado.textContent = mensaje;
        estado.classList.toggle("error", error);
    }

    async function publicarCarrera(carrera) {
        const respuesta = await fetch(`/api/state?room=${encodeURIComponent(sala)}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ selection: { type: "career", ...carrera } })
        });
        const resultado = await respuesta.json();
        if (!respuesta.ok) throw new Error(resultado.error || `El servidor respondió ${respuesta.status}.`);
    }

    async function procesarCuadro() {
        if (!escaneando) return;

        try {
            if (video.readyState < HTMLMediaElement.HAVE_CURRENT_DATA) {
                temporizador = window.setTimeout(procesarCuadro, 250);
                return;
            }

            const escala = Math.min(1, 640 / video.videoWidth);
            canvas.width = Math.round(video.videoWidth * escala);
            canvas.height = Math.round(video.videoHeight * escala);
            contexto.drawImage(video, 0, 0, canvas.width, canvas.height);
            const imagen = await new Promise(resolve => canvas.toBlob(resolve, "image/jpeg", 0.65));
            if (!imagen) throw new Error("No se pudo capturar un cuadro de la cámara.");

            const respuesta = await fetch("/api/detect", {
                method: "POST",
                headers: { "Content-Type": "image/jpeg" },
                body: imagen
            });
            const resultado = await respuesta.json();
            if (!respuesta.ok) throw new Error(resultado.error || `El servidor respondió ${respuesta.status}.`);
            if (!escaneando) return;

            if (resultado.ids.length === 0) {
                ultimoId = null;
                mostrarEstado("Enfoca un marcador ArUco.");
            } else if (resultado.ids.length !== 1) {
                ultimoId = null;
                mostrarEstado("Enfoca un solo marcador a la vez.");
            } else {
                const id = resultado.ids[0];
                if (id !== ultimoId) {
                    ultimoId = id;
                    const carrera = carrerasPorId.get(id);
                    if (!carrera) {
                        mostrarEstado(`El marcador ID ${id} aún no tiene una carrera asignada.`, true);
                    } else {
                        await publicarCarrera(carrera);
                        seleccion.textContent = `Seleccionada: ${carrera.career}`;
                        mostrarEstado(`Marcador ${id} leído. Puedes enfocar el siguiente.`);
                    }
                }
            }
        } catch (error) {
            mostrarEstado(`No se pudo leer o enviar el marcador: ${error.message}`, true);
        }

        if (escaneando) temporizador = window.setTimeout(procesarCuadro, 250);
    }

    async function iniciar() {
        if (!window.isSecureContext) {
            mostrarEstado("La cámara requiere HTTPS. Abre la dirección segura que muestra el servidor.", true);
            return;
        }
        if (!navigator.mediaDevices?.getUserMedia) {
            mostrarEstado("Este navegador no permite acceder a la cámara.", true);
            return;
        }

        botonIniciar.disabled = true;
        try {
            stream = await navigator.mediaDevices.getUserMedia({
                audio: false,
                video: {
                    facingMode: { ideal: "environment" },
                    width: { ideal: 640 },
                    height: { ideal: 480 }
                }
            });
            video.srcObject = stream;
            await video.play();
            escaneando = true;
            botonDetener.disabled = false;
            mostrarEstado("Cámara activa. Enfoca un marcador ArUco.");
            procesarCuadro();
        } catch (error) {
            detener();
            mostrarEstado(`No se pudo activar la cámara: ${error.message}`, true);
        } finally {
            botonIniciar.disabled = false;
        }
    }

    function detener() {
        escaneando = false;
        ultimoId = null;
        window.clearTimeout(temporizador);
        if (stream) {
            stream.getTracks().forEach(pista => pista.stop());
            stream = null;
        }
        video.srcObject = null;
        botonDetener.disabled = true;
        botonIniciar.disabled = false;
    }

    botonIniciar.addEventListener("click", iniciar);
    botonDetener.addEventListener("click", () => {
        detener();
        mostrarEstado("Cámara detenida.");
    });
    window.addEventListener("pagehide", detener);
})();
