from flask import Flask, render_template, request, session, redirect, url_for
from mbti import MBTIQuiz
from personality import PersonalityInfo

app = Flask(__name__)
# Kunci rahasia untuk session (biarkan saja seperti ini)
app.secret_key = "363vJI62eOWK5pyHEKulephSrpA_6m7VmwqsR6U6TDsw3Rx44"

# Ambil semua pertanyaan dari class MBTIQuiz
QUESTIONS = MBTIQuiz.ALL_QUESTIONS

@app.route("/")
def index():
    # Halaman utama (landing page)
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start_test():
    """
    Fungsi ini dipanggil saat tombol 'Mulai Tes' di Modal diklik.
    Tugasnya menyimpan Nama dan Gender ke session, lalu pindah ke halaman tes.
    """
    # 1. Ambil data dari form input
    fullname = request.form.get("fullname")
    gender = request.form.get("gender")
    gender_other = request.form.get("gender_other")

    # 2. Cek logika gender: Jika pilih "Lainnya", pakai isi text box gender_other
    if gender == "Lainnya" and gender_other:
        final_gender = gender_other
    else:
        final_gender = gender

    # 3. Simpan data ke session (memori sementara browser)
    session["user_name"] = fullname
    session["user_gender"] = final_gender
    
    # 4. Reset jawaban lama jika ada, biar mulai dari nol
    session["answers"] = {}
    
    # 5. Arahkan ke halaman pertanyaan
    return redirect(url_for("test"))

@app.route("/test", methods=["GET", "POST"])
def test():
    # Cek apakah user sudah input nama? Jika belum, kembalikan ke home
    if "user_name" not in session:
        return redirect(url_for("index"))

    if "answers" not in session:
        session["answers"] = {}

    if request.method == "POST":
        # Simpan jawaban yang dikirim user
        for i in range(1, len(QUESTIONS) + 1):
            val = request.form.get(f"q{i}")
            if val:
                session["answers"][str(i)] = int(val)
        
        session.modified = True

        # Jika semua terjawab, pindah ke result
        if len(session["answers"]) == len(QUESTIONS):
            return redirect(url_for("result"))

    answered = len(session["answers"])
    return render_template("test.html",
                           questions=enumerate(QUESTIONS, 1),
                           answers=session["answers"],
                           answered=answered,
                           total=len(QUESTIONS))

@app.route("/result")
def result():
    # Pastikan kuis sudah selesai
    if len(session.get("answers", {})) != len(QUESTIONS):
        return redirect(url_for("test"))

    # Hitung skor
    quiz = MBTIQuiz()
    for i in range(1, len(QUESTIONS) + 1):
        ans = session["answers"].get(str(i), 3)
        quiz.add_answer(i, ans)

    result_type = quiz.get_result()
    percentage = quiz.get_percentage()
    
    # Ambil deskripsi kepribadian
    info = PersonalityInfo.get_info(result_type)
    
    # Ambil Nama User yang tadi disimpan untuk ditampilkan
    user_name = session.get("user_name", "Teman")

    # Hapus data jawaban agar jika refresh tidak error/bisa tes ulang
    # session.pop("answers", None) 
    # (Opsional: biarkan dulu agar user bisa refresh halaman result tanpa hilang data)
    
    return render_template("result.html",
                           type=result_type,
                           percentage=percentage,
                           info=info,
                           user_name=user_name)

if __name__ == "__main__":
    print("MBTI Test jalan di http://127.0.0.1:5000")
    app.run(debug=True)