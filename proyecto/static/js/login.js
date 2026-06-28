document.addEventListener("DOMContentLoaded", function () {

    // Buscar el formulario de la página
    const form = document.querySelector("form");

    if (form) {
        // Cuando el usuario intenta enviar el formulario
        form.addEventListener("submit", function (e) {

            const usuario  = document.querySelector("input[name='usuario']").value.trim();
            const password = document.querySelector("input[name='password']").value.trim();

            // Verificar que ningún campo esté vacío
            if (!usuario || !password) {
                e.preventDefault(); // Cancela el envío del formulario
                mostrarError("Por favor complete todos los campos.");
            }
        });
    }

    // Hacer que los mensajes de error/éxito desaparezcan solos después de 3.5 segundos
    const flashMessages = document.querySelectorAll(".flash-msg");
    flashMessages.forEach(function (msg) {
        setTimeout(function () {
            msg.style.transition = "opacity 0.5s";
            msg.style.opacity = "0";
            setTimeout(() => msg.remove(), 500);
        }, 3500);
    });
});


// Función para mostrar un mensaje de error debajo del título
function mostrarError(texto) {
    // Si ya hay un error mostrado, lo borra primero
    let existente = document.querySelector(".error-js");
    if (existente) existente.remove();

    // Crear el div del mensaje
    const div = document.createElement("div");
    div.className = "error error-js";
    div.textContent = texto;

    // Insertarlo al inicio del formulario
    const form = document.querySelector("form");
    form.insertBefore(div, form.firstChild);

    // Se borra solo después de 3.5 segundos
    setTimeout(() => div.remove(), 3500);
}
