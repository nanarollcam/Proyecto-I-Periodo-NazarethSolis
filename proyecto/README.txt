¿Qué hace esta aplicación?

Es una agenda de contactos donde podés agregar, buscar,
editar y eliminar personas, los datos se guardan en un
archivo de Excel (contactos.xlsx) usando la librería openpyxl.

¿Cómo instalar las librerías?

Antes de correr el proyecto, necesitás tener Python instalado.
Luego abrís la terminal y ejecutás el siguiente comando:

  pip install flask openpyxl

Si ya tenés pip3 en lugar de pip, usá:

  pip3 install flask openpyxl

¿Cómo correr la aplicación?
1. Abrís la terminal (o símbolo del sistema en Windows)
2. Te ubicás en la carpeta del proyecto con:
   cd ruta/del/proyecto

3. Ejecutás el archivo principal:
   python app.py

4. Abrís el navegador y vas a:
   http://127.0.0.1:5000

¿Cómo iniciar sesión?
  Usuario:    admin
  Contraseña: 1234

Estructura de carpetas

proyecto/
app.py              Archivo principal con toda la lógica
contactos.xlsx      Base de datos (se crea solo si no existe)
README.txt          Este archivo
static/
 css/             Estilos de cada pantalla
 js/              Validaciones y alertas en JavaScript
 img/            Logo e imágenes del sistema
 templates/          Pantallas HTML
     index.html      Login
     inicio.html     Lista de contactos
     agregar.html    Formulario para agregar
     buscar.html     Búsqueda de contactos
     editar.html     Formulario para editar
     detalle.html    Ver información completa
     reporte.html    Estadísticas generales

Notas 
- El archivo contactos.xlsx ya viene con 5 contactos de prueba.
- Si borrás el archivo, se vuelve a crear con los datos de prueba.
- Para detener el servidor presioná Ctrl+C en la terminal.


