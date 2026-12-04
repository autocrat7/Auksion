# 🚗 AvtoZor Auksion — Avtomobillar Onlayn Auksion Platformasi

> **Loyiha nomi:** AvtoZor Auksion Platformasi (Abozor va Avtoelon uslubidagi avtomobil savdosi)  
> **Fan:** DevOps Basics (DevOps asoslari)  
> **Mualliflar (Talabalar):**  
> 1. **Valiyev Jahongir**  
> 2. **Xaitqulov Baxtiyor**  
> **Versiya:** 2.0.0 (Production Ready)

---

## 📌 Loyiha Haqida

**AvtoZor Auksion** — O'zbekiston avtomobil bozori uchun maxsus ishlab chiqilgan, zamonaviy va xavfsiz onlayn auksion platformasi. Tizim Abozor.uz dizayn konsepsiyasiga to'liq moslashtirilgan bo'lib, quyidagi to'liq imkoniyatlarni o'z ichiga oladi:

### 1. 22 ta Haqiqiy O'zbekiston Avtomobillari (Mahalliy Rasmlar bilan)
- **Modellar:** Chevrolet Cobalt, Gentra, Tracker 2, Malibu 2 Turbo, Onix, Matiz, Nexia, Damas, Tahoe, Trailblazer; BYD Song Plus EV, Chazor, Han; Kia K5, Sportage; Hyundai Santa Fe; Toyota Camry, Land Cruiser 300; Hongqi E-QM5; Dongfeng Mage; BAIC BJ60; Chery Tiggo 7 Pro.
- Har bir avtomobilning fotosurati mahalliy `app/static/images/cars/` katalogida saqlangan va 100% o'z modeliga mos keladi (hech qanday xato yoki tashqi buzilgan havolalar yo'q).

### 2. Foydalanuvchilar Ro'yxatdan O'tish va Kirish Tizimi (Auth)
- **Ro'yxatdan o'tish:** Ism, Familiya, Telefon raqami (`+99890...`) va Parol orqali yangi hisob yaratish.
- **Kirish:** Telefon raqami yoki login hamda parol bilan kirish.
- **Profil menyusi:** Foydalanuvchi ismi, auksion balansi (`$50,000`), tizimdan chiqish tugmasi.
- **Taklif berish nazorati:** Tizimga kirmagan mehmonlar avval ro'yxatdan o'tishga yo'naltiriladi. Tizimga kirgach, takliflar avtomatik ravishda foydalanuvchining shaxsiga biriktiriladi.

### 3. Maxsus Administrator Boshqaruv Markazi (`/admin`)
- **Login:** `admin` yoki `+998901234567`  
- **Parol:** `admin123`  
- **Admin imkoniyatlari:**
  - **Statistika va Xulosa:** Jami avtomobillar, jonli faol savdolar, auksion savdo hajmi ($ USD), berilgan takliflar va yangi foydalanuvchilar oqimi.
  - **Avtomobillar boshqaruvi:** Lot ma'lumotlarini, narxini, rasmini tahrirlash, auksionni yopish/ochish va o'chirish.
  - **Takliflar tarixi (Bids):** Barcha berilgan stavkalar bo'yicha to'liq jurnal.
  - **Foydalanuvchilar ro'yxati:** Ro'yxatdan o'tgan barcha ishtirokchilar ro'yxati.
  - **Izohlar moderatsiyasi:** Foydalanuvchilar savol-javoblarini ko'rish va o'chirish.
  - **Murojaatlar (Support):** Foydalanuvchi xabarlarini o'rganish va holatini yangilash (*Yangi*, *Jarayonda*, *Hal qilindi*).

### 4. Interaktiv Savol-Javoblar (Comments)
- Har bir avtomobil bo'yicha sotuvchiga savol berish ("Kraskasi bormi?", "Gaz o'rnatilganmi?") va sotuvchi javoblarini ko'rish.

### 5. Mijozlarni Qo'llab-quvvatlash (Support 24/7)
- Ko'p beriladigan savollar (FAQ), murojaat qoldirish formasi.

---

## 🏗️ Loyiha Fayllari Tuzilishi

```text
devops-auction-app/
├── app/
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css            # Asosiy dizayn va maxsus stillar
│   │   ├── js/
│   │   │   ├── app.js               # Asosiy auksion mantiqi, auth va interfeys
│   │   │   └── admin.js             # Administrator boshqaruv paneli skriptlari
│   │   └── images/
│   │       └── cars/                # 22 ta avtomobilning haqiqiy fotosuratlari (.jpg)
│   ├── templates/
│   │   ├── index.html               # Asosiy auksion veb-sahifasi (Abozor uslubi)
│   │   └── admin.html               # Administrator boshqaruv paneli
│   ├── config.py                    # Muhit sozlamalari va mualliflar ma'lumoti
│   ├── crud.py                      # DB operatsiyalari, auth, parol heshlash, statistikalar
│   ├── database.py                  # SQLAlchemy sessiya va ulanish konfiguratsiyasi
│   ├── main.py                      # FastAPI marshrutlari, REST API, xavfsizlik
│   ├── models.py                    # SQLAlchemy jadvallari (User, CarAuctionItem, Bid, Comment, Support)
│   ├── schemas.py                   # Pydantic v2 validatsiya modellari
│   ├── seed_cars.py                 # 22 ta avtomobilning to'liq va aniq parametrlari
│   └── seed_data.py                 # Dastlabki ma'lumotlar bilan bazani to'ldirish
├── nginx/
│   └── default.conf                 # Nginx teskari proksi konfiguratsiyasi (gzip, headers)
├── tests/
│   └── test_auction.py              # 10 ta avtomatlashtirilgan pytest testlari (100% pass)
├── .github/
│   └── workflows/
│       └── ci-cd.yml                # GitHub Actions: Lint, Test, Docker Build, Compose
├── .env                             # Maxfiy sozlamalar (parollar, portlar)
├── .env.example                     # Namuna sozlamalar fayli
├── .dockerignore                    # Docker yig'ishda keraksiz fayllarni chetlatish
├── .gitignore                       # Git versiyalashdan chetlatish
├── Dockerfile                       # Multi-stage xavfsiz Dockerfile (non-root appuser)
├── docker-compose.yml               # 3 servisli orkestratsiya (Nginx + FastAPI + PostgreSQL)
├── HISOBOY_VA_HIMOYA.md             # DevOps fani bo'yicha to'liq hisobot va himoya savol-javoblari
├── README.md                        # Ushbu hujjat
├── requirements.txt                 # Asosiy Python kutubxonalari
├── requirements-dev.txt             # Rivojlantirish va testlash kutubxonalari
├── seed_now.py                      # Bazani 1 soniyada tozalash va to'liq to'ldirish skripti
├── start_auction.bat                # Windows uchun 1-klikda ishga tushiruvchi fayl
└── test_auction.bat                 # Windows uchun 1-klikda testlarni ishga tushiruvchi fayl
```

---

## 🚀 Ishga Tushirish Yo'llari

### 1-usul: Tayyor bat fayl orqali (Windows uchun eng osoni):
Loyiha papkasidagi **`start_auction.bat`** faylini sichqoncha bilan 2 marta bosing. Server ishga tushadi va sayt brauzerda avtomatik ochiladi.

### 2-usul: Docker Compose orqali (DevOps uslubi):
```bash
docker compose up -d --build
```
Nginx 80-portda va FastAPI 8000-portda ishga tushadi.

### 3-usul: Qo'lda Python orqali:
```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

---

## 🌐 Manzillar va Hisoblar

| Bo'lim | Manzil | Kirish ma'lumotlari |
|---|---|---|
| **Asosiy Auksion** | [http://localhost:8000/](http://localhost:8000/) | Barcha foydalanuvchilar uchun |
| **Admin Panel** | [http://localhost:8000/admin](http://localhost:8000/admin) | Login: `admin` \| Parol: `admin123` |
| **Test Foydalanuvchi** | [http://localhost:8000/](http://localhost:8000/) | Tel: `+998909876543` \| Parol: `user123` |
| **DevOps Health Check** | [http://localhost:8000/api/health](http://localhost:8000/api/health) | JSON javob (Liveness probe) |
| **Swagger API Docs** | [http://localhost:8000/docs](http://localhost:8000/docs) | Interaktiv API hujjatlari |

---

## 🧪 Avtomatlashtirilgan Testlar

Loyiha 10 ta to'liq integratsion testlar bilan qoplangan:
```bash
pytest tests -v
```
*(yoki `test_auction.bat` faylini bosing)*

**Test natijalari (10/10 PASSED):**
- `test_health_check` — DevOps salomatlik tekshiruvi va mualliflar tasdig'i
- `test_get_cars_list` — Avtomobillar ro'yxatini olish
- `test_create_car_auction_lot` — Yangi lot yaratish
- `test_place_valid_car_bid` — Qoidaga muvofiq taklif kiritish
- `test_reject_low_car_bid` — Minimal qadamdan kam taklifni to'xtatish
- `test_add_car_comment` — Izoh va savol qoldirish
- `test_submit_support_ticket` — Mijoz murojaatini yuborish
- `test_stats_endpoint` — Auksion statistikasini hisoblash
- `test_user_registration_and_login` — Ro'yxatdan o'tish va JWT token olish
- `test_admin_flow` — Admin autentifikatsiyasi, tahrirlash va o'chirish
