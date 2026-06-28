import os
from flask import Flask, render_template, request, redirect, url_for, flash
import openpyxl
from openpyxl import Workbook

app = Flask(__name__)
app.secret_key = "lamaison2026"  

# Credenciales del sistema 

USUARIO   = "admin"
CONTRASENA = "1234"


# donde se guarda el archivo Excel
# esta en la misma carpeta que este archivo


EXCEL_PATH = os.path.join(os.path.dirname(__file__), "contactos.xlsx")

# funciones para excel

def inicializar_excel():
    """
    Crea el archivo Excel con los encabezados si no existe todavía.
    También agrega 5 contactos de prueba.
    """
    if not os.path.exists(EXCEL_PATH):
        wb = Workbook()
        ws = wb.active
        ws.title = "Contactos"

        # encabezados de las columnas
        ws.append(["Nombre", "Apellido", "Telefono", "Correo",
                   "Direccion", "Categoria", "Favorito", "Estado", "Imagen"])

        # Contactos de prueba
        ws.append(["Sofía",    "Fernández", "88881111", "sofia@gmail.com",    "San José, Costa Rica",  "Cliente", "Sí", "Conectado",    ""])
        ws.append(["Carlos",   "Ramírez",   "88882222", "carlos@gmail.com",   "Alajuela, Costa Rica",  "Trabajo", "No", "Desconectado", ""])
        ws.append(["Valeria",  "Mora",      "88883333", "valeria@gmail.com",  "Heredia, Costa Rica",   "Amigo",   "Sí", "Conectado",    ""])
        ws.append(["Daniel",   "Solís",     "88884444", "daniel@gmail.com",   "Cartago, Costa Rica",   "Familia", "No", "Conectado",    ""])
        ws.append(["Isabella", "Jiménez",   "88885555", "isabella@gmail.com", "Liberia, Guanacaste",   "Cliente", "Sí", "Desconectado", ""])

        wb.save(EXCEL_PATH)


def leer_contactos():
    """
    Lee todos los contactos del Excel y los devuelve como lista de diccionarios.
    Cada diccionario tiene los datos de una fila.
    """
    inicializar_excel()
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active

    contactos = []

    # Empieza en la fila 2 para saltarse los encabezados
    for i, fila in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        if fila[0]:  # Solo si la fila tiene nombre 
            contactos.append({
                "fila":      i,         
                "nombre":    fila[0] or "",
                "apellido":  fila[1] or "",
                "telefono":  fila[2] or "",
                "correo":    fila[3] or "",
                "direccion": fila[4] or "",
                "categoria": fila[5] or "",
                "favorito":  fila[6] or "No",
                "estado":    fila[7] or "Desconectado",
                "imagen":    fila[8] or "",
            })
    return contactos


def obtener_contacto(fila_num):
    """
    Obtiene un solo contacto por su número de fila en el Excel.
    Se usa para cargar los datos en la pantalla de edición y detalle.
    """
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active
    fila = ws[fila_num]

    return {
        "fila":      fila_num,
        "nombre":    fila[0].value or "",
        "apellido":  fila[1].value or "",
        "telefono":  fila[2].value or "",
        "correo":    fila[3].value or "",
        "direccion": fila[4].value or "",
        "categoria": fila[5].value or "",
        "favorito":  fila[6].value or "No",
        "estado":    fila[7].value or "Desconectado",
        "imagen":    fila[8].value or "",
    }


def guardar_contacto(datos):
    """
    Agrega un nuevo contacto al final del Excel.
    Recibe un diccionario con todos los campos.
    """
    inicializar_excel()
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active

    # Agrega una fila nueva al final con los datos del contacto
    ws.append([
        datos["nombre"],
        datos["apellido"],
        datos["telefono"],
        datos["correo"],
        datos["direccion"],
        datos["categoria"],
        datos["favorito"],
        datos["estado"],
        datos["imagen"],
    ])
    wb.save(EXCEL_PATH)


def actualizar_contacto(fila_num, datos):
    """
    Modifica los datos de un contacto que ya existe.
    Busca la fila por número y reemplaza celda por celda.
    """
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active

    # Actualizar cada columna de la fila 
    ws.cell(row=fila_num, column=1, value=datos["nombre"])
    ws.cell(row=fila_num, column=2, value=datos["apellido"])
    ws.cell(row=fila_num, column=3, value=datos["telefono"])
    ws.cell(row=fila_num, column=4, value=datos["correo"])
    ws.cell(row=fila_num, column=5, value=datos["direccion"])
    ws.cell(row=fila_num, column=6, value=datos["categoria"])
    ws.cell(row=fila_num, column=7, value=datos["favorito"])
    ws.cell(row=fila_num, column=8, value=datos["estado"])
    ws.cell(row=fila_num, column=9, value=datos["imagen"])

    wb.save(EXCEL_PATH)


def eliminar_contacto(fila_num):
    """
    Elimina completamente una fila del Excel.
    Las filas de abajo suben automáticamente.
    """
    wb = openpyxl.load_workbook(EXCEL_PATH)
    ws = wb.active
    ws.delete_rows(fila_num)
    wb.save(EXCEL_PATH)


# Rutas de Flask — cada función es una pantalla
# pantalla de inicio de sesión

@app.route("/")
def login():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def validar_login():
    """Verifica el usuario y contraseña ingresados."""
    usuario  = request.form.get("usuario")
    password = request.form.get("password")

    if usuario == USUARIO and password == CONTRASENA:
        # Credenciales correctas va ir a la pantalla principal
        return redirect(url_for("inicio"))
    else:
        # Credenciales incorrectas, mostrar mensaje de error
        flash("Usuario o contraseña incorrectos.")
        return redirect(url_for("login"))



# lista de todos los contactos


@app.route("/inicio")
def inicio():
    """Muestra todos los contactos. Si se pasa ?ordenar=az los ordena alfabéticamente."""
    contactos = leer_contactos()
    ordenar   = request.args.get("ordenar")

    # Si se pidió ordenar se hace aquí antes de mandar a la vista
    if ordenar == "az":
        contactos = sorted(contactos, key=lambda c: c["nombre"].lower())

    return render_template("inicio.html", contactos=contactos, ordenar=ordenar)



# formulario para nuevo contacto

@app.route("/agregar")
def agregar():
    return render_template("agregar.html")


@app.route("/guardar", methods=["POST"])
def guardar():
    """Recibe los datos del formulario y los guarda en el Excel."""

    favorito = "Sí" if request.form.get("favorito") else "No"

    datos = {
        "nombre":    request.form.get("nombre",    "").strip(),
        "apellido":  request.form.get("apellido",  "").strip(),
        "telefono":  request.form.get("telefono",  "").strip(),
        "correo":    request.form.get("correo",    "").strip(),
        "direccion": request.form.get("direccion", "").strip(),
        "categoria": request.form.get("categoria", "").strip(),
        "favorito":  favorito,
        "estado":    "Desconectado",  
        "imagen":    "",              
    }

    guardar_contacto(datos)
    flash("Contacto agregado correctamente.")
    return redirect(url_for("inicio"))



# buscar contactos por nombre


@app.route("/buscar", methods=["GET", "POST"])
def buscar():
    """
    GET: muestra la pantalla de búsqueda vacía.
    POST: busca en la lista y devuelve los resultados.
    """
    resultados = []
    termino    = ""

    if request.method == "POST":
        termino = request.form.get("buscar", "").strip().lower()
        todos   = leer_contactos()

        # Filtra los contactos que contengan el texto en nombre o apellido
        resultados = [c for c in todos
                      if termino in c["nombre"].lower()
                      or termino in c["apellido"].lower()]

    return render_template("buscar.html", resultados=resultados, termino=termino)



# Ver toda la información de un contacto

@app.route("/detalle/<int:fila>")
def detalle(fila):
    """Muestra los datos completos de un contacto según su número de fila."""
    contacto = obtener_contacto(fila)
    return render_template("detalle.html", contacto=contacto)



#formulario para modificar un contacto

@app.route("/editar/<int:fila>")
def editar(fila):
    """Carga los datos del contacto para mostrarlos en el formulario de edición."""
    contacto = obtener_contacto(fila)
    return render_template("editar.html", contacto=contacto)


@app.route("/actualizar/<int:fila>", methods=["POST"])
def actualizar(fila):
    """Recibe el formulario de edición y guarda los cambios en el Excel."""

    favorito = "Sí" if request.form.get("favorito") else "No"

    # Conservar el estado e imagen 
    contacto_actual = obtener_contacto(fila)
    datos = {
        "nombre":    request.form.get("nombre",    "").strip(),
        "apellido":  request.form.get("apellido",  "").strip(),
        "telefono":  request.form.get("telefono",  "").strip(),
        "correo":    request.form.get("correo",    "").strip(),
        "direccion": request.form.get("direccion", "").strip(),
        "categoria": request.form.get("categoria", "").strip(),
        "favorito":  favorito,
        "estado":    contacto_actual.get("estado", "Desconectado"),
        "imagen":    contacto_actual.get("imagen", ""),
    }

    actualizar_contacto(fila, datos)
    flash("Contacto actualizado correctamente.")
    return redirect(url_for("detalle", fila=fila))



# borrar un contacto

@app.route("/eliminar/<int:fila>", methods=["POST"])
def eliminar(fila):
    """Elimina el contacto de la fila indicada del Excel."""
    eliminar_contacto(fila)
    flash("Contacto eliminado.")
    return redirect(url_for("inicio"))



# repote estadísticas generales

@app.route("/reporte")
def reporte():
    """
    Genera un reporte con:
    - Total de contactos
    - Cuántos son favoritos
    - Cuántos hay por categoría
    """
    contactos    = leer_contactos()
    total        = len(contactos)
    favoritos    = sum(1 for c in contactos if c["favorito"] == "Sí")

    # cuántos contactos hay en cada categoría
    por_categoria = {}
    for c in contactos:
        cat = c["categoria"] or "Sin categoría"
        por_categoria[cat] = por_categoria.get(cat, 0) + 1

    return render_template("reporte.html",
                           contactos=contactos,
                           total=total,
                           favoritos=favoritos,
                           por_categoria=por_categoria)


# ejecutar

if __name__ == "__main__":
    inicializar_excel()   # Crea el Excel si no existe
    app.run(debug=True)   # debug=True muestra errores en navegador
