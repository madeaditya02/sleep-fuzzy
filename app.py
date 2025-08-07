# from flask import Flask, request, jsonify
# from fuzzy_logic.fuzzy_sleep_quality import FuzzySleepQuality

# # Inisialisasi aplikasi Flask
# app = Flask(__name__)

# # Data dummy untuk menyimpan data terakhir dari setiap perangkat
# latest_sensor_data = {}

# @app.route('/', methods=['GET'])
# def home():
#     return jsonify({'message': 'Server Flask berhasil dijalankan'}), 200

# fuzzy_model = FuzzySleepQuality()

# @app.route('/api/kualitas-tidur', methods=['POST'])
# def kualitas_tidur():
#     data = request.get_json()

#     if not data or 'bpm' not in data:
#         return jsonify({"error": "Bad request, 'bpm' is required"}), 400

#     bpm = float(data['bpm'])
#     result = fuzzy_model.infer(bpm)

#     return jsonify(result), 200
# # if __name__ == '_main_':
#     # Menjalankan server agar bisa diakses dari perangkat lain di jaringan yang sama
#     # Gunakan Gunicorn untuk hosting produksi
# app.run(host='0.0.0.0', port=5000, debug=True)






# from flask import Flask, request, jsonify
# import numpy as np
# import skfuzzy as fuzz
# from skfuzzy import control as ctrl

# app = Flask(__name__)

# # === 1. Definisi fuzzy system ===

# # Variabel input/output
# detak_jantung = ctrl.Antecedent(np.arange(40, 121, 1), 'detak_jantung')
# kualitas_tidur = ctrl.Consequent(np.arange(0, 101, 1), 'kualitas_tidur')

# # Membership function input
# detak_jantung['sangat_rendah'] = fuzz.trimf(detak_jantung.universe, [40, 45, 50])
# detak_jantung['rendah'] = fuzz.trimf(detak_jantung.universe, [45, 52, 60])
# detak_jantung['normal'] = fuzz.trimf(detak_jantung.universe, [55, 65, 75])
# detak_jantung['tinggi'] = fuzz.trimf(detak_jantung.universe, [70, 80, 90])
# detak_jantung['sangat_tinggi'] = fuzz.trimf(detak_jantung.universe, [85, 100, 120])

# # Membership function output
# kualitas_tidur['buruk'] = fuzz.trimf(kualitas_tidur.universe, [0, 15, 30])
# kualitas_tidur['cukup_buruk'] = fuzz.trimf(kualitas_tidur.universe, [20, 35, 50])
# kualitas_tidur['cukup'] = fuzz.trimf(kualitas_tidur.universe, [40, 50, 60])
# kualitas_tidur['cukup_baik'] = fuzz.trimf(kualitas_tidur.universe, [55, 67, 80])
# kualitas_tidur['baik'] = fuzz.trimf(kualitas_tidur.universe, [75, 87, 100])

# # Aturan fuzzy
# rules = [
#     ctrl.Rule(detak_jantung['sangat_rendah'], kualitas_tidur['baik']),
#     ctrl.Rule(detak_jantung['rendah'], kualitas_tidur['cukup_baik']),
#     ctrl.Rule(detak_jantung['normal'], kualitas_tidur['cukup']),
#     ctrl.Rule(detak_jantung['tinggi'], kualitas_tidur['cukup_buruk']),
#     ctrl.Rule(detak_jantung['sangat_tinggi'], kualitas_tidur['buruk'])
# ]

# # Sistem dan simulasi
# kualitas_ctrl = ctrl.ControlSystem(rules)
# fuzzy_simulasi = ctrl.ControlSystemSimulation(kualitas_ctrl)

# # === 2. Endpoint utama ===
# @app.route('/')
# def home():
#     return jsonify({'message': 'Server Flask berhasil dijalankan'}), 200

# # === 3. Endpoint analisis kualitas tidur ===
# @app.route('/analisis-kualitas-tidur', methods=['POST'])
# def analisis_tidur():
#     data = request.get_json()

#     if 'detak_jantung' not in data:
#         return jsonify({'error': 'Field "detak_jantung" diperlukan'}), 400

#     bpm = data['detak_jantung']

#     try:
#         bpm = float(bpm)
#     except ValueError:
#         return jsonify({'error': 'Nilai detak_jantung harus numerik'}), 400

#     if bpm < 40 or bpm > 120:
#         return jsonify({'warning': 'Nilai detak_jantung di luar jangkauan fuzzy (40–120 bpm)'}), 400

#     # Jalankan fuzzy
#     fuzzy_simulasi.input['detak_jantung'] = bpm
#     fuzzy_simulasi.compute()
#     nilai_kualitas = fuzzy_simulasi.output['kualitas_tidur']

#     # Tentukan kategori kualitas tidur
#     if nilai_kualitas < 35:
#         kategori = 'Buruk'
#     elif nilai_kualitas < 50:
#         kategori = 'Cukup Buruk'
#     elif nilai_kualitas < 65:
#         kategori = 'Cukup'
#     elif nilai_kualitas < 80:
#         kategori = 'Cukup Baik'
#     else:
#         kategori = 'Baik'

#     return jsonify({
#         'detak_jantung': bpm,
#         'nilai_kualitas_tidur': round(nilai_kualitas, 2),
#         'kategori_kualitas_tidur': kategori
#     }), 200

# app.run(debug=True, host='0.0.0.0')  # Agar bisa diakses dari ESP di jaringan yang sama







from flask import Flask, request, jsonify
from fuzzy_logic.fuzzy_sleep_quality import FuzzyKualitasTidur

app = Flask(__name__)
fuzzy = FuzzyKualitasTidur()

@app.route('/')
def home():
    return jsonify({'message': 'Server Flask berhasil dijalankan'}), 200

@app.route('/sleep', methods=['POST'])
def analisis_tidur():
    data = request.get_json()

    if 'detak_jantung' not in data:
        return jsonify({'error': 'Field "detak_jantung" diperlukan'}), 400

    try:
        bpm = float(data['detak_jantung'])
    except ValueError:
        return jsonify({'error': 'Nilai detak_jantung harus numerik'}), 400

    if bpm < 40 or bpm > 120:
        return jsonify({'warning': 'Nilai detak_jantung di luar jangkauan fuzzy (40–120 bpm)'}), 400

    hasil = fuzzy.analisis(bpm)

    return jsonify({
        'detak_jantung': bpm,
        **hasil
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
