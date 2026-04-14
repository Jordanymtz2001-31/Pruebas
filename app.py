import logging # Importamos el módulo logging para manejar los logs
import requests # Importamos el módulo requests para realizar solicitudes HTTP
from flask import Flask, jsonify # Importamos la clase Flask y la función jsonify para devolver respuestas JSON

app = Flask(__name__) # Creamos la aplicación Flask con el nombre de app

logging.basicConfig(
    filename="app.log", # Guardamos los logs en un archivo llamado app.log
    level=logging.INFO, # Configuramos el nivel de log es decir el tipo de información que queremos guardar
    format="%(asctime)s - %(levelname)s - %(message)s" # Configuramos el formato de los logs

    #Es decir que vamos a guardar la fecha y hora, el nivel de log, y el mensaje
)

# Definimos la URL de la API
URL = "https://jsonplaceholder.typicode.com/users/1"

# Creamos una función para obtener los datos del usuario
def obtener_usuario():
    response = requests.get(URL, timeout=10) # Realizamos una solicitud GET a la URL
    response.raise_for_status() # Verificamos que la solicitud fue exitosa
    return response.json() # Devolvemos los datos del usuario


# Creamos una ruta para obtener los datos del usuario
@app.route("/usuario", methods=["GET"])

#Cuando se llame a la ruta /usuario se ejecutará la función usuario
def usuario():
    data = obtener_usuario() # Obtenemos los datos del usuario, es decir el id y el nombre para manejarlos

    #Creamos una variable para almacenar el mensaje
    mensaje = f"Soy el usuario con el id {data['id']}, y tengo el nombre {data['name']}"
    
    print(mensaje) # Imprimimos el mensaje en la consola

    logging.info(mensaje) # Guardamos el mensaje en el archivo app.log

    # Devolvemos una respuesta JSON al cliente con el mensaje y los datos del usuario
    return jsonify({ 
        "mensaje": mensaje,
        "usuario": data
    })

if __name__ == "__main__": # Si el archivo se está ejecutando directamente
    app.run(debug=True)