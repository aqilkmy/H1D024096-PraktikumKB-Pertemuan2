import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Variabel input
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')

# Variabel output
kecepatan_kipas = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan_kipas')

# Himpunan fuzzy untuk suhu
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

# Himpunan fuzzy untuk kelembapan
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 40])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# Himpunan fuzzy untuk kecepatan kipas
kecepatan_kipas['lambat'] = fuzz.trimf(kecepatan_kipas.universe, [0, 0, 40])
kecepatan_kipas['sedang'] = fuzz.trimf(kecepatan_kipas.universe, [30, 50, 70])
kecepatan_kipas['cepat'] = fuzz.trimf(kecepatan_kipas.universe, [60, 100, 100])

# Aturan fuzzy
rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kecepatan_kipas['lambat'])
rule2 = ctrl.Rule(suhu['dingin'] & kelembapan['lembap'], kecepatan_kipas['sedang'])
rule3 = ctrl.Rule(suhu['normal'] & kelembapan['kering'], kecepatan_kipas['sedang'])
rule4 = ctrl.Rule(suhu['normal'] & kelembapan['lembap'], kecepatan_kipas['cepat'])
rule5 = ctrl.Rule(suhu['panas'] & kelembapan['kering'], kecepatan_kipas['cepat'])
rule6 = ctrl.Rule(suhu['panas'] & kelembapan['sedang'], kecepatan_kipas['cepat'])

# Bangun sistem kontrol fuzzy
sistem_kipas = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
simulasi_kipas = ctrl.ControlSystemSimulation(sistem_kipas)

# Fungsi prediksi kecepatan kipas

def hitung_kecepatan_kipas(nilai_suhu, nilai_kelembapan):
    simulasi = ctrl.ControlSystemSimulation(sistem_kipas)
    simulasi.input['suhu'] = nilai_suhu
    simulasi.input['kelembapan'] = nilai_kelembapan
    simulasi.compute()
    return simulasi.output['kecepatan_kipas']

# Contoh penggunaan
contoh_suhu = 32
contoh_kelembapan = 65
hasil = hitung_kecepatan_kipas(contoh_suhu, contoh_kelembapan)

print(f'Suhu: {contoh_suhu} °C')
print(f'Kelembapan: {contoh_kelembapan} %')
print(f'Kecepatan kipas yang disarankan: {hasil:.2f}')