document.addEventListener("DOMContentLoaded", () => {
    cargarFechaHoraActual();
    cargarPacientes();
    cargarConsultas();

    document.getElementById("pacienteForm").addEventListener("submit", registrarPaciente);
    document.getElementById("consultaForm").addEventListener("submit", registrarConsulta);
});

function cargarFechaHoraActual() {
    const ahora = new Date();
    document.getElementById("fechaConsulta").value = ahora.toISOString().split("T")[0];
    document.getElementById("horaConsulta").value = ahora.toTimeString().slice(0, 5);
}

async function cargarPacientes() {
    const respuesta = await fetch("/api/pacientes");
    const pacientes = await respuesta.json();

    const lista = document.getElementById("listaPacientes");
    const select = document.getElementById("pacienteSelect");

    lista.innerHTML = "";
    select.innerHTML = '<option value="">Seleccione un paciente</option>';

    if (pacientes.length === 0) {
        lista.innerHTML = '<p class="alerta">No hay pacientes registrados.</p>';
        return;
    }

    pacientes.forEach(paciente => {
        lista.innerHTML += `
            <div class="item">
                <h3>${paciente.nombre}</h3>
                <p><strong>Edad:</strong> ${paciente.edad} años</p>
                <p><strong>Peso:</strong> ${paciente.peso} kg</p>
                <p><strong>Altura:</strong> ${paciente.altura} m</p>
                <p><strong>IMC:</strong> ${paciente.imc}</p>
                <p class="diagnostico">Diagnóstico: ${paciente.diagnostico}</p>
            </div>
        `;

        select.innerHTML += `
            <option value="${paciente.id}">${paciente.nombre} - IMC ${paciente.imc}</option>
        `;
    });
}

async function registrarPaciente(evento) {
    evento.preventDefault();

    const paciente = {
        nombre: document.getElementById("nombrePaciente").value.trim(),
        edad: document.getElementById("edadPaciente").value,
        peso: document.getElementById("pesoPaciente").value,
        altura: document.getElementById("alturaPaciente").value
    };

    const respuesta = await fetch("/api/pacientes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(paciente)
    });

    if (!respuesta.ok) {
        const error = await respuesta.json();
        alert(error.error);
        return;
    }

    document.getElementById("pacienteForm").reset();
    await cargarPacientes();
    alert("Paciente registrado correctamente.");
}

async function registrarConsulta(evento) {
    evento.preventDefault();

    const consulta = {
        paciente_id: document.getElementById("pacienteSelect").value,
        fecha: document.getElementById("fechaConsulta").value,
        hora: document.getElementById("horaConsulta").value,
        evolucion: document.getElementById("evolucion").value.trim(),
        plan: document.getElementById("plan").value.trim()
    };

    const respuesta = await fetch("/api/consultas", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(consulta)
    });

    if (!respuesta.ok) {
        const error = await respuesta.json();
        alert(error.error);
        return;
    }

    document.getElementById("consultaForm").reset();
    cargarFechaHoraActual();
    await cargarConsultas();
    alert("Consulta guardada correctamente.");
}

async function cargarConsultas() {
    const respuesta = await fetch("/api/consultas");
    const consultas = await respuesta.json();

    const historial = document.getElementById("historialConsultas");
    historial.innerHTML = "";

    if (consultas.length === 0) {
        historial.innerHTML = '<p class="alerta">No hay consultas registradas.</p>';
        return;
    }

    consultas.forEach(consulta => {
        historial.innerHTML += `
            <div class="item">
                <h3>${consulta.paciente_nombre}</h3>
                <p><strong>Fecha:</strong> ${consulta.fecha}</p>
                <p><strong>Hora:</strong> ${consulta.hora}</p>
                <p><strong>Nutriólogo:</strong> ${consulta.nutriologo}</p>
                <p><strong>Evolución:</strong> ${consulta.evolucion}</p>
                <p><strong>Plan de alimentación:</strong> ${consulta.plan}</p>
            </div>
        `;
    });
}
