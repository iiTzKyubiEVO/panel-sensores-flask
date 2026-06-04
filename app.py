from flask import Flask, render_template
import random

app = Flask(__name__)

# Usamos la ruta raíz '/' para que cargue directo al entrar a la IP
@app.route('/')
def inicio():
    # Simulación de sensores
    temperatura = round(random.uniform(20, 35), 1)
    humedad = random.randint(40, 80)

    # Mensaje automático
    if temperatura > 30:
        mensaje = 'Temperatura alta'
    else:
        mensaje = 'Sistema normal'

    # Lista de eventos
    eventos = [
        'Sensor conectado',
        'WiFi OK',
        'Servidor Flask activo'
    ]

    return render_template(
        'info.html',
        temp=temperatura,
        hum=humedad,
        msg=mensaje,
        lista=eventos
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
