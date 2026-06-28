document.addEventListener("DOMContentLoaded", function () {

    // Buscar el botón de eliminar en la página
    const btnEliminar = document.getElementById("btn-eliminar");

    if (btnEliminar) {
        btnEliminar.addEventListener("click", function (e) {
            e.preventDefault(); // Evita que se elimine sin confirmar

            // Mostrar cuadro de confirmación al usuario
            const confirmar = confirm(
                "¿Está seguro/a que desea eliminar al contacto?\nEsta acción no puede ser revertida."
            );

            // Solo se elimina si el usuario presiona "Aceptar"
            if (confirmar) {
                document.getElementById("form-eliminar").submit();
            }
        });
    }
});
