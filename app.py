"""
Examen Unidad III
Autor: [Marvin Rafael Arrieta Medina]
Fecha: [05/11/2025]

Descripción:
Objetivo del examen
Desarrollar una API básica con Flask que permita:

Crear un diccionario de dispositivos de red.
Agregar nuevos dispositivos.
Modificar dispositivos existentes.
Mostrar un listado de todos los dispositivos en formato HTML,
donde cada dispositivo se muestre en una <table> con nombre,
descripción y características

Ejemplo:
   
<table>
        <thead>
            <tr>id</tr>
        </thead>

        <tbody>
            <tr>router01</tr>
        </tbody>
</table>
       
Requisitos técnicos

Usar Flask.
Usar un diccionario como estructura principal de almacenamiento.
Implementar al menos tres rutas:

GET /dispositivos_html: muestra todos los dispositivos en HTML.
POST /dispositivos: agrega un nuevo dispositivo.
PUT /dispositivos/<id>: modifica un dispositivo existente.

Ejemplo del Diccionario de dispositivos: (Estos dispositivos no deben estar almecenas en el archivo, necesitas ser agregados usando postman)
{
  "id": "router01",
  "nombre": "Router Principal",
  "descripcion": "Router de borde para salida a Internet",
  "ip": "192.168.1.1",
  "mac": "00:1A:2B:3C:4D:5E",
  "ubicacion": "Sala de servidores",
  "tipo": "Router",
  "otros": ""
}

Recuerda tener al menos 3 commits en tu repositorio.

Para puntos extra
Puedes ocupar css para añadir puntos a tu examen, perzonalizalo con estilos como el siguiente:
<style>
    .dispositivo {
        border: 1px solid #ccc;
        padding: 10px;
        margin: 10px;
    }
</style>
También puedes añadir más css de la forma en la que prefieras.

Puntos extra para añador formula en el cmapo de otros
la formula es la siguente:

último octeto de la IP * 3 + longitud del nombre del dispositivo + ":" + nombre (Cambiando los espacios por _)

"""
from flask import Flask, jsonify, render_template_string, request, redirect, url_for

app = Flask(__name__)

dispositivos = {
    "router01": {
        "id": "router01",
        "nombre": "Router Principal",
        "descripcion": "Router de borde para salida a Internet",
        "ip": "192.168.1.1",
        "mac": "00:1A:2B:3C:4D:5E",
        "ubicacion": "Sala de servidores",
        "tipo": "Router",
        "otros": ""
    },
    "switch01": {
    "id": "switch01",
    "nombre": "Switch de Distribución",
    "descripcion": "Conecta los routers y equipos del área administrativa",
    "ip": "192.168.1.2",
    "mac": "00:1A:2B:3C:4D:6F",
    "ubicacion": "Rack 2 - Área de Redes",
    "tipo": "Switch",
    "otros": "24 puertos Gigabit Ethernet"
}
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Lista de Dispositivos</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 30px; }
        h1 { color: #333; }
        table { border-collapse: collapse; width: 50%; margin-bottom: 20px; }
        th, td { border: 1px solid #888; padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
        caption { font-weight: bold; margin-bottom: 5px; }
    </style>
</head>
<body>
    <h1>Lista de Dispositivos</h1>

    {% for clave, info in dispositivos.items() %}
    <table>
        <caption>{{ info.nombre }} ({{ clave }})</caption>
        <thead>
            <tr>
                <th>Campo</th>
                <th>Valor</th>
            </tr>
        </thead>
        <tbody>
            {% for campo, valor in info.items() %}
            <tr>
                <td>{{ campo }}</td>
                <td>{{ valor }}</td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
    {% endfor %}

</body>
</html>
"""

@app.route('/', methods=['GET'])
def test():
   return "Hola mundo"

@app.route("/dispositivos_html", methods=["GET"])
def dispositivos_html():
    return render_template_string(HTML_TEMPLATE, dispositivos=dispositivos)

@app.route("/dispositivos/<device_id>", methods=["PUT"])
def modificar_dispositivo(device_id):
    if device_id not in dispositivos:
        return jsonify({"mensaje": "Dispositivo no encontrado"}), 404
    
    datos = request.get_json()

    for campo, valor in datos.items():
        dispositivos[device_id][campo] = valor

    return jsonify({
        "mensaje": f"Dispositivo '{device_id}' modificado correctamente",
        "dispositivo": dispositivos[device_id]
    }), 200

@app.route("/dispositivos", methods=["POST"])
def agregar_dispositivo():
    nuevo_dispositivo = request.get_json()
    device_id = nuevo_dispositivo.get("id")
    if device_id in dispositivos:
        return jsonify({"mensaje": "Ese ID ya existe, usa otro."}), 400
    dispositivos[device_id] = nuevo_dispositivo
    return jsonify({
        "mensaje": "Dispositivo agregado correctamente",
        "dispositivo": nuevo_dispositivo
    }), 201
   
if __name__ == '__main__':
    app.run(debug=True)