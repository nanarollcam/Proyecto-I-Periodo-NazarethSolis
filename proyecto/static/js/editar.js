document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    if (form) {
        form.addEventListener("submit", function (e) {

            const nombre   = document.querySelector("input[name='nombre']").value.trim();
            const telefono = document.querySelector("input[name='telefono']").value.trim();
            const correo   = document.querySelector("input[name='correo']").value.trim();

            // Los tres campos son obligatorios
            if (!nombre || !telefono || !correo) {
                e.preventDefault();
                alert(" Los campos Nombre, Teléfono y Correo son obligatorios.");
                return;
            }

            // El teléfono debe tener exactamente 8 dígitos
            const regTel = /^\d{8}$/;
            if (!regTel.test(telefono)) {
                e.preventDefault();
                alert(" El número de teléfono debe tener exactamente 8 dígitos (solo números).");
                return;
            }

            // Formato de correo válido
            const regCorreo = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!regCorreo.test(correo)) {
                e.preventDefault();
                alert(" El correo electrónico no tiene un formato válido.\nEjemplo: usuario@dominio.com");
                return;
            }

            // Si los datos están bien, pedir confirmación antes de guardar
            e.preventDefault();
            const confirmar = confirm(
                "¿Está seguro/a que desea actualizar la información del contacto?\nEsta acción no puede ser revertida."
            );
            // Solo se envía si el usuario presiona "Aceptar"
            if (confirmar) {
                form.submit();
            }
        });
    }
});
