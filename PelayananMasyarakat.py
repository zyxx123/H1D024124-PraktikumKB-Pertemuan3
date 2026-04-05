import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

Informasi = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_informasi')
Persyaratan = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_persyaratan')
Petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'kemampuan_petugas')
Sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'ketersediaan_sarpras')
Kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan_pelayanan')

for var in [Informasi, Persyaratan, Petugas, Sarpras]:
    var['tidak_memuaskan'] = fuzz.trapmf(var.universe, [0, 0, 60, 75])
    var['cukup_memuaskan'] = fuzz.trimf(var.universe, [60, 75, 90])
    var['memuaskan'] = fuzz.trapmf(var.universe, [75, 90, 100, 100])

Kepuasan['tidak_memuaskan'] = fuzz.trapmf(Kepuasan.universe, [0, 0, 50, 75])
Kepuasan['kurang_memuaskan'] = fuzz.trapmf(Kepuasan.universe, [50, 75, 100, 150])
Kepuasan['cukup_memuaskan'] = fuzz.trapmf(Kepuasan.universe, [100, 150, 250, 275])
Kepuasan['memuaskan'] = fuzz.trapmf(Kepuasan.universe, [250, 275, 325, 350])
Kepuasan['sangat_memuaskan'] = fuzz.trapmf(Kepuasan.universe, [325, 350, 400, 400])

rules = [
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['tidak_memuaskan'] & Sarpras['tidak_memuaskan'], Kepuasan['tidak_memuaskan']),
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['tidak_memuaskan'] & Sarpras['cukup_memuaskan'], Kepuasan['tidak_memuaskan']),
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['tidak_memuaskan'] & Sarpras['memuaskan'], Kepuasan['tidak_memuaskan']),
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['cukup_memuaskan'] & Sarpras['tidak_memuaskan'], Kepuasan['tidak_memuaskan']),
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['cukup_memuaskan'] & Sarpras['cukup_memuaskan'], Kepuasan['tidak_memuaskan']),
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['cukup_memuaskan'] & Sarpras['memuaskan'], Kepuasan['cukup_memuaskan']),
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['memuaskan'] & Sarpras['tidak_memuaskan'], Kepuasan['tidak_memuaskan']),
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['memuaskan'] & Sarpras['cukup_memuaskan'], Kepuasan['cukup_memuaskan']),
    ctrl.Rule(Informasi['tidak_memuaskan'] & Persyaratan['tidak_memuaskan'] & Petugas['memuaskan'] & Sarpras['memuaskan'], Kepuasan['cukup_memuaskan']),
    ctrl.Rule(Informasi['cukup_memuaskan'] & Persyaratan['cukup_memuaskan'] & Petugas['cukup_memuaskan'] & Sarpras['memuaskan'], Kepuasan['memuaskan']),
    ctrl.Rule(Informasi['cukup_memuaskan'] & Persyaratan['cukup_memuaskan'] & Petugas['memuaskan'] & Sarpras['memuaskan'], Kepuasan['memuaskan']),
    ctrl.Rule(Informasi['cukup_memuaskan'] & Persyaratan['memuaskan'] & Petugas['memuaskan'] & Sarpras['memuaskan'], Kepuasan['sangat_memuaskan']),
    ctrl.Rule(Informasi['memuaskan'] & Persyaratan['memuaskan'] & Petugas['memuaskan'] & Sarpras['memuaskan'], Kepuasan['sangat_memuaskan'])
]

rule_tambahan = ctrl.Rule(Informasi['cukup_memuaskan'] & Petugas['tidak_memuaskan'], Kepuasan['kurang_memuaskan'])
rules.append(rule_tambahan)

kepuasan_ctrl = ctrl.ControlSystem(rules)
kepuasan_simulasi = ctrl.ControlSystemSimulation(kepuasan_ctrl)

kepuasan_simulasi.input['kejelasan_informasi'] = 80
kepuasan_simulasi.input['kejelasan_persyaratan'] = 60
kepuasan_simulasi.input['kemampuan_petugas'] = 50
kepuasan_simulasi.input['ketersediaan_sarpras'] = 90

kepuasan_simulasi.compute()

print("=== HASIL STUDI KASUS 2 (Pelayanan Masyarakat) ===")
print(f"Nilai Input: Informasi=80, Persyaratan=60, Petugas=50, Sarpras=90")
print(f"Tingkat Kepuasan Pelayanan: {kepuasan_simulasi.output['kepuasan_pelayanan']:.2f} / 400.00")

Informasi.view()
Persyaratan.view()
Petugas.view()
Sarpras.view()
Kepuasan.view(sim=kepuasan_simulasi)

plt.show()