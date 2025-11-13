from flask import Flask, render_template, request
import pickle
import pandas as pd
app = Flask(__name__)
# Cargar el modelo entrenado
with open("ba_wpp.pkl", "rb") as archivo:
    modelo = pickle.load(archivo)
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/predict', methods=['POST'])
def predict():
    try:
        ph = float(request.form['ph'])
        hardness = float(request.form['hardness'])
        solids = float(request.form['solids'])
        chloramines = float(request.form['chloramines'])
        sulfate = float(request.form['sulfate'])
        conductivity = float(request.form['conductivity'])
        organic_carbon = float(request.form['organic_carbon'])
        trihalomethanes = float(request.form['trihalomethanes'])
        turbidity = float(request.form['turbidity'])

        features = pd.DataFrame([{
            'ph': ph,
            'Hardness': hardness,
            'Solids': solids,
            'Chloramines': chloramines,
            'Sulfate': sulfate,
            'Conductivity': conductivity,
            'Organic_carbon': organic_carbon,
            'Trihalomethanes': trihalomethanes,
            'Turbidity': turbidity
        }])
        resultado = modelo.predict(features)
        if resultado[0] == 1:
            mensaje = "El agua NO es potable."
        else:
            mensaje = "El agua SI es potable."
        return render_template('index.html', prediction_text=mensaje)
    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {str(e)}")
if __name__ == '__main__':
    app.run(debug=True)
