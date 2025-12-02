# personality.py
from typing import Dict

class PersonalityInfo:
    """
    Class yang nyimpen semua info detail 16 tipe MBTI
    Biar pas di result.html bisa langsung tampil deskripsi keren
    """

    DATA: Dict[str, Dict] = {
  "INTJ": {
    "nickname": "The Architect",
    "description": "kamu adalah orang-orang yang dapat dengan cepat memahami pola atas suatu peristiwa yang tengah terjadi, kemudian menyusun perspektif dalam jangka panjang. "
    "kamu mandiri, terorganisir, serta memiliki standar kompetensi dan kinerja yang tinggi untuk diri sendiri dan orang lain.",
    "best_careers": [
      "Insinyur Sistem", "Data Scientist", "Programmer", "Ahli Strategi Bisnis",
      "Konsultan IT", "Peneliti", "Arsitek Teknologi", "CEO Startup"
    ],
    "compatible_with": ["ENFP", "ENTP", "INFJ", "ENFJ"]
  },

  "INTP": {
    "nickname": "The Thinker",
    "description": "Kamu lebih tertarik dengan ide ketimbang interaksi sosial. kamu adalah orang-orang yang teoretis dan abstrak, dengan tampilan yang cerdas dan tenang. Jika memiliki minat, kamu mampu fokus mendalami suatu masalah sampai menemukan solusi.",
    "best_careers": [
      "Peneliti", "Software Developer", "Matematikawan", "Analis Sistem",
      "Teknisi AI", "Arsitek Data", "Ilmuwan Fisika", "UX Researcher"
    ],
    "compatible_with": ["ENTJ", "ESTJ", "ENFP", "INTJ"]
  },

  "ENTJ": {
    "nickname": "The Commander",
    "description": "Berkat pengetahuanmu yang luas, kamu adalah pembaca keadaan yang baik. kamu peka dalam memilah prosedur atau kebijakan yang kurang efisien, bahkan mampu mengembangkan sistem guna mengatasi persoalan dalam organisasi. Tipe kepribadian MBTI ini tak segan memaksakan idenya.",
    "best_careers": [
      "CEO", "Manajer Eksekutif", "Pengacara", "Ahli Strategi Bisnis",
      "Konsultan Manajemen", "Ekonom", "Direktur Operasional"
    ],
    "compatible_with": ["INTP", "INFJ", "ENFP", "ENTP"]
  },

  "ENTP": {
    "nickname": "The Debater",
    "description": "Sisi ekstrovert menjadikanmu sosok yang blak-blakan. kamu tak ragu bila harus memecahkan masalah dengan cara-cara yang menantang, namun sekaligus strategis. kamu orang yang menyukai kegiatan-kegiatan yang menarik dan mudah merasa jenuh dengan rutinitas.",
    "best_careers": [
      "Entrepreneur", "Marketing Strategist", "Product Designer",
      "Creative Director", "Start-up Founder", "Konsultan Inovasi"
    ],
    "compatible_with": ["INFJ", "INTJ", "ENFP", "ENTJ"]
  },

  "INFJ": {
    "nickname": "The Advocate",
    "description": "kamu adalah si pencari makna. kamu sangat tertarik untuk memahami pemikiran orang lain, hubungan antar ide, bahkan hubungan sosial. Punya komitmen tinggi dalam bekerja, kamu ingin melayani orang-orang di sekitarmu sebaik mungkin.",
    "best_careers": [
      "Psikolog", "Penulis", "Pendidik", "Pekerja Sosial",
      "Human Resource", "Terapi Konseling", "Relawan NGO"
    ],
    "compatible_with": ["ENFP", "ENTP", "INFP", "INTJ"]
  },

  "INFP": {
    "nickname": "The Mediator",
    "description": "kamu seseorang yang idealis, teguh memegang prinsip, dan setia terutama pada orang-orang penting dalam hidupmu. kamu memiliki rasa ingin tahu yang tinggi, terbuka dengan berbagai kemungkinan. kamu adalah sosok yang fleksibel dan adaptif, kecuali pada prinsip yang dipegang.",
    "best_careers": [
      "Penulis", "Ilustrator", "Guru", "Animator",
      "Musisi", "Konselor", "Content Creator", "Editor"
    ],
    "compatible_with": ["ENFJ", "ENTJ", "INFJ", "INTJ"]
  },

  "ENFJ": {
    "nickname": "The Protagonist",
    "description": "ENFJ adalah sosok yang hangat, berempati tinggi, dan pendengar yang baik. Tipe kepribadian MBTI ini senang bergaul, suka memudahkan urusan dan mendorong orang lain mencapai potensinya. Ia mampu menerima kritik dan pujian dengan baik.",
    "best_careers": [
      "Public Speaker", "Guru", "HR Specialist", "Manajer Tim",
      "Psikolog Organisasi", "Diplomat", "Coach"
    ],
    "compatible_with": ["INFP", "ISFP", "INFJ", "INTP"]
  },

  "ENFP": {
    "nickname": "The Campaigner",
    "description": "ENFP juga berkarakter hangat. Ia adalah sosok yang imajinatif dengan antusiasme tinggi. Kemampuannya dalam memahami pola dan hubungan suatu informasi dengan kejadian tertentu membuat ENFP percaya diri dalam melakukan sesuatu. Tipe kepribadian MBTI ini suportif, fleksibel, spontan, dan fasih berbicara.",
    "best_careers": [
      "Creative Director", "Copywriter", "Marketing",
      "Influencer", "Psikolog", "Startup Founder", "Event Planner"
    ],
    "compatible_with": ["INTJ", "INFJ", "ENTJ", "ISTJ"]
  },

  "ISTJ": {
    "nickname": "The Logistician",
    "description": "ISTJ berkarakter tenang, serius, teliti, tekun, handal, realistis, praktis, dan logis. Orientasinya pada tanggung jawab dan fakta, mengedepankan logika saat memutuskan sesuatu. Ia menyukai pekerjaan dan kehidupan yang tertib dan teratur. Tak heran bila sosok ini loyal dan memegang teguh tradisi.",
    "best_careers": [
      "Akuntan", "Administrasi", "Pegawai Pemerintahan",
      "Analis Data", "Tentara", "Insinyur Sipil", "Auditor"
    ],
    "compatible_with": ["ESFP", "ESTP", "ENFP", "ISFJ"]
  },

  "ISFJ": {
    "nickname": "The Defender",
    "description": "ISFJ itu tenang, teliti, bertanggungjawab, berkomitmen, telaten, cermat, baik hati, loyal, dan perhatian. Sesuatu yang penting akan diingatnya secara spesifik. Kepribadian MBTI ini menyukai ketertiban di tempat tinggal maupun tempat kerja.",
    "best_careers": [
      "Perawat", "Guru", "Psikolog Anak", "Support Specialist",
      "Administrasi", "Apoteker", "Dokter Umum"
    ],
    "compatible_with": ["ESFP", "ESTP", "ISTJ", "INFJ"]
  },

  "ESTJ": {
    "nickname": "The Executive",
    "description": "Pemimpin yang praktis dan hasil-oriented. Kamu suka sistem yang jelas, disiplin, dan efisiensi. Langsung, tegas, dan tidak suka drama.",
    "best_careers": [
      "Manajer Operasional", "Supervisor", "Project Manager",
      "Politisi", "Administrator Publik", "Pengawas Konstruksi"
    ],
    "compatible_with": ["ISTP", "ESFP", "INTP", "ISFJ"]
  },

  "ESFJ": {
    "nickname": "The Consul",
    "description": "Sosial, perhatian, dan suka membuat semua orang nyaman. Kamu peka terhadap kebutuhan orang lain, dan sering jadi perekat komunitas.",
    "best_careers": [
      "Public Relations", "HR Manager", "Guru", "Perawat",
      "Event Organizer", "Hospitality", "Customer Success"
    ],
    "compatible_with": ["ISFP", "ISTP", "ESTJ", "INFP"]
  },

  "ISTP": {
    "nickname": "The Virtuoso",
    "description": "Tenang, analitis, dan suka hal teknis. Kamu bereaksi cepat saat krisis dan suka memecahkan masalah praktis. Belajar lewat pengalaman, bukan teori.",
    "best_careers": [
      "Teknisi Mesin", "Software Engineer", "Ahli Otomotif",
      "Pilot", "Petugas SAR", "Game Developer"
    ],
    "compatible_with": ["ESFJ", "ESTJ", "ENFJ", "ISFP"]
  },

  "ISFP": {
    "nickname": "The Adventurer",
    "description": "Sensitif, estetis, dan menikmati kebebasan personal. Kamu hidup di saat ini, suka karya visual, dan mengekspresikan emosi lewat aksi, bukan kata-kata.",
    "best_careers": [
      "Fotografer", "Desainer Grafis", "Seniman",
      "Perawat", "Make-Up Artist", "Animator 3D", "Chef"
    ],
    "compatible_with": ["ESFJ", "ENFJ", "ESTJ", "ENTJ"]
  },

  "ESTP": {
    "nickname": "The Dynamo",
    "description": "Spontan, berani, dan penuh energi. Kamu suka tantangan, bergerak cepat, dan senang bekerja di medan nyata. Analitis tapi tanpa basa-basi.",
    "best_careers": [
      "Sales Executive", "Trader", "Marketer",
      "Olahragawan", "Manajer Lapangan", "Crisis Manager"
    ],
    "compatible_with": ["ISFJ", "ISTJ", "INTJ", "INFJ"]
  },

  "ESFP": {
    "nickname": "The Entertainer",
    "description": "Kharismatik dan hangat. Kamu suka menikmati hidup, menularkan energi positif, dan senang berada di pusat suasana. Adaptif dan empatik.",
    "best_careers": [
      "Aktor", "MC", "Public Relations", "Content Creator",
      "Mode & Fashion", "Sales", "Hospitality", "Tour Guide"
    ],
    "compatible_with": ["ISTJ", "ISFJ", "ESTJ", "INTJ"]
  }
}



    @classmethod
    def get_info(cls, mbti_type: str) -> Dict:
        """Ambil info lengkap berdasarkan tipe MBTI"""
        mbti_type = mbti_type.upper()
        return cls.DATA.get(mbti_type, {
            "nickname": "Unknown Type",
            "description": "Maaf, tipe ini belum ada deskripsinya.",
            "best_careers": ["-"],
            "compatible_with": []
        })

    @classmethod
    def get_nickname(cls, mbti_type: str) -> str:
        return cls.DATA.get(mbti_type.upper(), {}).get("nickname", "Mystery Person")

    @classmethod
    def get_description(cls, mbti_type: str) -> str:
        return cls.DATA.get(mbti_type.upper(), {}).get("description", "Belum ada deskripsi.")

    @classmethod
    def get_careers(cls, mbti_type: str) -> list:
        return cls.DATA.get(mbti_type.upper(), {}).get("best_careers", [])

    @classmethod
    def get_compatible(cls, mbti_type: str) -> list:
        return cls.DATA.get(mbti_type.upper(), {}).get("compatible_with", [])