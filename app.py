from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model = joblib.load('model.pkl')

@app.route('/')
def home():
    return "Flask ML API aktif!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    kehadiran = float(data['kehadiran'])
    nilai = float(data['nilai'])
    sikap = int(data['sikap'])

    input_data = [[kehadiran, nilai, sikap]]

    hasil = model.predict(input_data)

    return jsonify({
        'risiko': hasil[0]
    })

if __name__ == '__main__':
    app.run(debug=True)