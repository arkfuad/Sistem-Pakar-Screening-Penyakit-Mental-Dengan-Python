#KELOMPOK 7
#25083010106 - Reza Cantika Putri
#25083010148 - Priyo Efrat Manurung
#25083010107 - Akram Fuadi
#25083010117 - Salma Aininditya

gejala = {
    "G1": "Kesedihan yang berlangsung lama",
    "G2": "Kehilangan minat pada aktivitas",
    "G3": "Kelelahan berlebihan",
    "G4": "Sulit tidur",
    "G5": "Cemas berlebihan",
    "G6": "Sulit berkonsentrasi",
    "G7": "Jantung berdebar",
    "G8": "Ketakutan tiba-tiba",
    "G9": "Perubahan mood ekstrem",
    "G10": "Trauma masa lalu",
    "G11": "Mimpi buruk",
    "G12": "Pikiran obsesif",
    "G13": "Perilaku kompulsif",
    "G14": "Kelelahan karena pekerjaan",
    "G15": "Sinisme terhadap pekerjaan",
    "G16": "Takut interaksi sosial",
    "G17": "Takut dinilai orang lain"
}

rules = {
    "Depresi": ["G1", "G2", "G3"],
    "Gangguan Kecemasan Umum": ["G5", "G6", "G4"],
    "Stres Berat": ["G3", "G4", "G6"],
    "Insomnia": ["G4", "G3", "G6"],
    "Gangguan Panik": ["G7", "G8", "G5"],
    "Bipolar": ["G9", "G3", "G6"],
    "PTSD": ["G10", "G11", "G8"],
    "OCD": ["G12", "G13", "G5"],
    "Burnout": ["G14", "G15", "G3"],
    "Gangguan Kecemasan Sosial": ["G16", "G17", "G5"]
}

jawaban_user = {}

print("===================================")
print(" SISTEM PAKAR SCREENING MENTAL ")
print(" Jawab dengan (y/n)")
print("===================================\n")

for kode, pertanyaan in gejala.items():
    jawaban = input(f"Apakah Anda mengalami {pertanyaan}? (y/n): ").lower()
    jawaban_user[kode] = True if jawaban == "y" else False

hasil = []

for penyakit, kondisi in rules.items():
    if all(jawaban_user[k] for k in kondisi):
        hasil.append(penyakit)

print("\n===================================")
print("         HASIL SCREENING           ")
print("===================================")

if hasil:
    print("Berdasarkan gejala yang Anda alami, kemungkinan Anda mengalami:")
    for h in hasil:
        print(f"- {h}")
else:
    print("Tidak ditemukan indikasi penyakit mental berdasarkan data yang diberikan.")

print("\nNoted: Ini hanya sistem diagnosis sederhana.")
print("Terima kasih telah menggunakan sistem ini.")
