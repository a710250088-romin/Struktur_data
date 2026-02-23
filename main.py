mahasiswa = [
    {"nim": "A710250078", "nama": "Safa", "prodi": "PTI"},
    {"nim": "A710250072", "nama": "Zaki", "prodi": "PTI"},
    {"nim": "A710250088", "nama": "Romin", "prodi": "PTI"},
    {"nim": "A710250093", "nama": "Sasti", "prodi": "PTI"}
]

# Menampilkan data
print("Data Mahasiswa:")
for mhs in mahasiswa:
    print(mhs["nim"], "-", mhs["nama"], "-", mhs["prodi"])
