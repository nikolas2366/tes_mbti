# mbti.py - VERSI SUPER RAPIH, PROFESIONAL, MUDAH DIBACA & DIPERLUAS

from collections import namedtuple   # Buat bikin tipe data sederhana kayak struct
from typing import List              # Biar kode lebih jelas (opsional, tapi pro)

# Kita buat "template" untuk satu pertanyaan
# Mirip kayak class, tapi lebih ringan dan cuma buat nyimpan data
Question = namedtuple("Question", ["text", "dimension", "direction"])
# Contoh: Question("Anda suka ngobrol", "EI", 1) → artinya: setuju = tambah skor E

class MBTIQuiz:
    """
    Class utama buat tes MBTI.
    Semua pertanyaan dipisah berdasarkan dimensi biar gampang diedit.
    """

    # ===================================================================
    # 1. EI - Extraversion vs Introversion
    # ===================================================================
    # Setuju → skor E naik (direction = 1)
    # Setuju → skor I naik (direction = -1)
    EI_QUESTIONS = [
        Question("Anda secara teratur mendapat teman baru", "EI", 1),                    # Setuju → E
        Question("Anda merasa gagasan membangun jaringan atau mempromosikan diri menakutkan", "EI", -1),  # Setuju → I
        Question("Anda merasa nyaman menghampiri seseorang asing untuk memulai percakapan", "EI", 1),       # Setuju → E
        Question("Anda jarang khawatir apakah membuat kesan baik pada orang baru", "EI", 1),                # Setuju → E
        Question("Anda senang berpartisipasi dalam aktivitas berbasis tim", "EI", 1),                       # Setuju → E
        Question("Anda lebih menikmati hobi pribadi daripada kegiatan berkelompok", "EI", -1),              # Setuju → I
        Question("Anda biasanya menunggu orang lain memperkenalkan diri lebih dulu", "EI", -1),             # Setuju → I
        Question("Teman menggambarkan Anda periang dan supel", "EI", 1),                                     # Setuju → E
        Question("Anda menghindari membuat panggilan telepon", "EI", -1),                                    # Setuju → I
        Question("Anda bisa dengan mudah terhubung dengan orang baru", "EI", 1),                            # Setuju → E
        Question("Anda lebih suka pekerjaan yang mengharuskan bekerja sendiri", "EI", -1),                   # Setuju → I
        Question("Anda lebih tertarik suasana ramai dan sibuk", "EI", 1),                                    # Setuju → E
    ]

    # ===================================================================
    # 2. SN - Sensing vs Intuition
    # ===================================================================
    SN_QUESTIONS = [
        Question("Ide kompleks dan baru lebih menggairahkan Anda daripada ide sederhana", "SN", 1),          # Setuju → N
        Question("Anda tidak terlalu tertarik diskusi interpretasi karya kreatif", "SN", -1),                # Setuju → S
        Question("Anda gemar bereksperimen dengan metode baru dan belum teruji", "SN", 1),                  # Setuju → N
        Question("Anda aktif mencari pengalaman dan bidang pengetahuan baru", "SN", 1),                     # Setuju → N
        Question("Anda tidak dapat membayangkan menulis cerita fiksi untuk hidup", "SN", -1),               # Setuju → S
        Question("Anda gemar berdebat mengenai dilema etika", "SN", 1),                                     # Setuju → N
        Question("Diskusi sangat teoritis mudah membuat Anda kehilangan minat", "SN", -1),                  # Setuju → S
        Question("Anda tertarik pada ekspresi kreatif seperti menulis", "SN", 1),                           # Setuju → N
        Question("Anda gemar menjelajah ide dan sudut pandang baru", "SN", 1),                              # Setuju → N
        Question("Anda tidak tertarik teori tentang masa depan dunia", "SN", -1),                           # Setuju → S
        Question("Anda percaya merenungkan pertanyaan filosofis abstrak membuang waktu", "SN", -1),         # Setuju → S
        Question("Anda lebih suka tugas kreatif daripada mengikuti langkah konkret", "SN", 1),              # Setuju → N
        Question("Anda lebih suka pakai cara yang sudah terbukti daripada coba hal baru", "SN", -1)         # setuju → S
    ]

    # ===================================================================
    # 3. TF - Thinking vs Feeling
    # ===================================================================
    TF_QUESTIONS = [
        Question("Anda biasanya lebih yakin pada hal yang beresonansi secara emosional daripada argumen faktual", "TF", -1),  # Setuju → F
        Question("Kisah dan emosi orang berbicara lebih keras daripada data", "TF", -1),                                       # Setuju → F
        Question("Anda mengutamakan fakta daripada perasaan saat menentukan tindakan", "TF", 1),                                       # Setuju → T
        Question("Kesalahan kecil bisa membuat Anda meragukan kemampuan Anda", "TF", -1),                                             # Setuju → F
        Question("Anda mengutamakan kepekaan daripada kejujuran penuh", "TF", -1),                                                    # Setuju → F
        Question("Anda mengutamakan efisiensi meski mengabaikan aspek emosional", "TF", 1),                                           # Setuju → T
        Question("Saat berselisih, Anda mengutamakan membuktikan pendapat Anda", "TF", 1),                                            # Setuju → T
        Question("Anda tidak mudah terpengaruh argumen emosional", "TF", 1),                                                          # Setuju → T
        Question("Ketika fakta dan perasaan bertentangan, Anda mengikuti kata hati", "TF", -1),                                       # Setuju → F
        Question("Anda jarang menyesali pilihan yang telah dibuat", "TF", 1),                                                         # Setuju → T
        Question("Anda mendasarkan pilihan pada fakta objektif, bukan kesan emosional", "TF", 1),                                     # Setuju → T
        Question("Anda jarang merasa tidak aman", "TF", 1),                                                                          # Setuju → T
        Question("Emosi Anda sering mengendalikan Anda", "TF", -1),                                                                   # Setuju → F
        Question("Saat mengambil keputusan, Anda lebih fokus perasaan orang daripada logika", "TF", -1),                             # Setuju → F
        Question("Jika keputusan terasa benar, Anda menindaklanjuti tanpa bukti", "TF", -1),                                         # Setuju → F
        Question("Anda mengandalkan intuisi emosional daripada logika", "TF", -1),                                                    # Setuju → F
    ]

    # ===================================================================
    # 4. JP - Judging vs Perceiving
    # ===================================================================
    JP_QUESTIONS = [
        Question("Ruang tinggal dan ruang kerja Anda tertata rapi", "JP", 1),                                 # Setuju → J
        Question("Anda biasanya tetap tenang bahkan di bawah tekanan", "JP", 1),                             # Setuju → J
        Question("Anda memprioritaskan tugas dan menyelesaikannya jauh sebelum batas waktu", "JP", 1),     # Setuju → J
        Question("Anda suka menggunakan jadwal atau daftar", "JP", 1),                                       # Setuju → J
        Question("Anda sering membiarkan hari berlalu tanpa jadwal", "JP", -1),                               # Setuju → P
        Question("Anda sering khawatir keadaan akan memburuk", "JP", -1),                                    # Setuju → P (kurang tenang = P)
        Question("Anda lebih suka menyelesaikan tugas sebelum bersantai", "JP", 1),                          # Setuju → J
        Question("Suasana hati Anda mudah berubah drastis", "JP", -1),                                       # Setuju → P
        Question("Anda sering melakukan sesuatu pada saat terakhir", "JP", -1),                              # Setuju → P
        Question("Anda sulit mempertahankan jadwal belajar/kerja konsisten", "JP", -1),                      # Setuju → P
        Question("Anda suka punya daftar tugas harian", "JP", 1),                                            # Setuju → J
        Question("Jika rencana terganggu, Anda langsung kembali ke jalur", "JP", 1),                         # Setuju → J
        Question("Anda masih terganggu oleh kesalahan lama", "JP", -1),                                      # Setuju → P (overthinking)
        Question("Gaya kerja Anda lebih spontan daripada terorganisasi", "JP", -1),                          # Setuju → P
        Question("Anda sering merasa kewalahan", "JP", -1),                                                  # Setuju → P
        Question("Anda menyelesaikan sesuatu secara metodis tanpa melewatkan langkah", "JP", 1),             # Setuju → J
        Question("Anda sulit menghadapi tenggat waktu", "JP", -1),                                           # Setuju → P
        Question("Anda yakin semuanya akan baik-baik saja", "JP", -1),                                       # Setuju → P (santai)
        Question("Jika seseorang menyukai Anda, Anda bertanya kapan mereka akan kecewa", "JP", -1),         # Setuju → P (overthinking)
    ]
    # Gabungkan semua pertanyaan jadi satu list besar
    ALL_QUESTIONS: List[Question] = EI_QUESTIONS + SN_QUESTIONS + TF_QUESTIONS + JP_QUESTIONS

    # ===================================================================
    # Constructor - dijalankan saat bikin object baru
    # ===================================================================
    def __init__(self):
        # Skor awal semua 0
        self.scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}

    # ===================================================================
    # Tambah jawaban user
    # ===================================================================
    def add_answer(self, idx: int, answer: int):
        """idx = nomor pertanyaan (mulai dari 1), answer = 1 sampai 5"""
        if not (1 <= idx <= len(self.ALL_QUESTIONS)):
            return  # Kalo nomornya salah, skip aja

        q = self.ALL_QUESTIONS[idx - 1]        # Ambil pertanyaannya
        point = (answer - 3) * q.direction     # Hitung poin: -2 sampai +2, dibalik kalo direction -1

        # Tentukan mau nambah skor ke mana
        if q.dimension == "EI":
            self.scores["E" if point > 0 else "I"] += abs(point)
        elif q.dimension == "SN":
            self.scores["N" if point > 0 else "S"] += abs(point)
        elif q.dimension == "TF":
            self.scores["T" if point > 0 else "F"] += abs(point)
        elif q.dimension == "JP":
            self.scores["J" if point > 0 else "P"] += abs(point)

    # ===================================================================
    # Ambil hasil akhir (contoh: "ENTJ")
    # ===================================================================
    def get_result(self) -> str:
        result = ""
        result += "E" if self.scores["E"] > self.scores["I"] else "I"
        result += "S" if self.scores["S"] > self.scores["N"] else "N"
        result += "T" if self.scores["T"] > self.scores["F"] else "F"
        result += "J" if self.scores["J"] > self.scores["P"] else "P"
        return result

    # ===================================================================
    # Bonus: Persentase tiap dimensi (misal: 78% E, 22% I)
    # ===================================================================
    def get_percentage(self) -> dict:
        def calc(a, b):
            total = self.scores[a] + self.scores[b]
            return 50 if total == 0 else round((self.scores[a] / total) * 100, 1)

        return {
            "EI": f"{calc('E','I')}% Extraversion" if self.scores["E"] > self.scores["I"] else f"{calc('I','E')}% Introversion",
            "SN": f"{calc('S','N')}% Sensing" if self.scores["S"] > self.scores["N"] else f"{calc('N','S')}% Intuition",
            "TF": f"{calc('T','F')}% Thinking" if self.scores["T"] > self.scores["F"] else f"{calc('F','T')}% Feeling",
            "JP": f"{calc('J','P')}% Judging" if self.scores["J"] > self.scores["P"] else f"{calc('P','J')}% Perceiving",
        }