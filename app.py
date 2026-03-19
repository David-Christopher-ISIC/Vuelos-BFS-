from flask import Flask, request, render_template
from Vuelos_BFS import CONEXIONES, buscar_solucion_BFS, reconstruir_ruta

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    error = None
    estado_inicial = ''
    solucion = ''

    if request.method == 'POST':
        estado_inicial = request.form.get('estado_inicial', '').strip()
        solucion = request.form.get('solucion', '').strip()

        if not estado_inicial or not solucion:
            error = 'Ingresa estado inicial y solución.'
        elif estado_inicial not in CONEXIONES or solucion not in CONEXIONES:
            error = 'Estado inicial o solución no están en las ciudades disponibles.'
        else:
            nodo_solucion = buscar_solucion_BFS(CONEXIONES, estado_inicial, solucion)
            if nodo_solucion:
                resultado = reconstruir_ruta(nodo_solucion)
            else:
                error = 'No se encontró ruta.'

    return render_template('index.html', resultado=resultado, error=error,
                           estado_inicial=estado_inicial, solucion=solucion,
                           conexiones=CONEXIONES)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
