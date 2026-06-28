
document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    if (form) {
        // Interceptar el envío del formulario para validar primero
        form.addEventListener("submit", function (e) {

            const nombre   = document.getElementById("nombre").value.trim();
            const telefono = document.getElementById("telefono").value.trim();
            const correo   = document.getElementById("correo").value.trim();

            // Los tres campos son obligatorios
            if (!nombre || !telefono || !correo) {
                e.preventDefault();
                alert(" Los campos Nombre, Teléfono y Correo son obligatorios.");
                return;
            }

            // El teléfono debe tener exactamente 8 dígitos numéricos
            const regTel = /^\d{8}$/;
            if (!regTel.test(telefono)) {
                e.preventDefault();
                alert(" El número de teléfono debe tener exactamente 8 dígitos (solo números).");
                return;
            }

            // El correo debe tener formato válido: algo@algo.algo
            const regCorreo = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!regCorreo.test(correo)) {
                e.preventDefault();
                alert(" El correo electrónico no tiene un formato válido.\nEjemplo: usuario@dominio.com");
                return;
            }

            // Si todo está bien, el formulario se envía normalmente
        });
    }
});
