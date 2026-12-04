# 🎓 DEVOPS BASICS FANI BO'YICHA AMALIY ISH HISOBOTI VA HIMOYA YO'RIQNOMASI

> **Mavzu:** O'zbekiston bozori uchun ixtisoslashtirilgan Avtomobillar Onlayn Auksioni platformasini ishlab chiqish va DevOps infratuzilmasini sozlash  
> **Fan:** DevOps Basics  
> **Bajaruvchilar (Mualliflar):**  
> 1. **Valiyev Jahongir**  
> 2. **Xaitqulov Baxtiyor**  
> **O'quv yili:** 2026-yil  

---

## 1. Loyihaning Maqsadi va Dolzarbligi

Ushbu amaliy ishning asosiy maqsadi O'zbekistondagi avtomobil savdosi madaniyatini zamonaviy axborot texnologiyalari yordamida shaffof, tezkor va xavfsiz qilishdan iborat. Abozor.uz va Avtoelon platformalari andozasida faqat avtomobillarga ixtisoslashtirilgan **AvtoZor Auksion** tizimi yaratildi.

Tizimda nafaqat foydalanuvchilar va ma'murlar uchun qulay veb-ilovalar ishlab chiqildi, balki zamonaviy **DevOps sikli** (Plan -> Code -> Build -> Test -> Release -> Deploy -> Operate -> Monitor) to'liq joriy etildi.

---

## 2. DevOps Sikli Bo'yicha Amalga Oshirilgan Ishlar

| Bosqich | Qo'llanilgan Vosita / Texnologiya | Bajargan Vazifasi |
|---|---|---|
| **1. Plan & Architecture** | Mikroservisli arxitektura | Nginx (Reverse Proxy) + FastAPI (Backend) + PostgreSQL (Database) |
| **2. Code (Dasturlash)** | Python 3.11, FastAPI, SQLAlchemy, TailwindCSS | REST API, foydalanuvchilar auth tizimi, admin boshqaruvi va 22 ta avtomobil bazasi |
| **3. Build (Yig'ish)** | Docker, Multi-Stage Build | 2 bosqichli Dockerfile: ortiqcha kompilyatorlarsiz xavfsiz va yengil imidj |
| **4. Test (Sinov)** | Pytest, TestClient | 10 ta avtomatlashtirilgan integratsion va birlik testlari (100% muvaffaqiyatli) |
| **5. Release & CI/CD** | GitHub Actions (`ci-cd.yml`) | Kod omboriga yuklanganda linting, test, Docker yig'ish va compose integratsiyasi |
| **6. Deploy (Joylashtirish)** | Docker Compose (`docker-compose.yml`) | Birgina buyruq bilan 3 ta servisni o'zaro izolyatsiyalangan tarmoqda ko'tarish |
| **7. Operate (Boshqaruv)** | Nginx Reverse Proxy, Gzip, Headers | So'rovlarni proksilash, statik fayllarni tezlashtirish va xavfsizlik sarlavhalari |
| **8. Monitor (Kuzatuv)** | Docker HEALTHCHECK & `/api/health` | Konteyner va ma'lumotlar bazasining doimiy holatini nazorat qilish (Liveness probe) |

---

## 3. Funksional Imkoniyatlar

1. **22 ta Zamonaviy, Premium va Ommabop Avtomobillar:**
   - Bozorimizdagi eng zamonaviy va nufuzli modellar: **Mercedes-Benz G63 AMG (Gelik)**, **Mercedes-Benz S580 (W223)**, **BMW M5 Competition**, **BMW X7 M60i**, **Porsche Taycan Turbo S**, **Porsche 911 Carrera (992)**, **Zeekr 001 FR (1265 HP)**, **Tesla Cybertruck**, **Tesla Model S Plaid**, **Range Rover Autobiography**, **Audi RS e-tron GT**, **BYD Yangwang U8 (Amfibiya SUV)**, **Chevrolet Corvette C8**, **Toyota Land Cruiser 300 GR**, **Chevrolet Tahoe RST**, **BYD Song Plus EV**, **BYD Han EV**, **Kia K5 GT-Line**, **Hyundai Santa Fe 2024**, **Toyota Camry Hybrid** va boshqalar.
   - Barcha rasmlar tashqi serverlarga bog'lanmagan, `app/static/images/cars/` katalogida lokal saqlangan va 100% modeliga mos.
2. **Foydalanuvchilar Ro'yxatdan O'tish va Kirish (Auth):**
   - Ism, Familiya, Telefon va Parol bilan ro'yxatdan o'tish.
   - Parollar `hashlib.sha256` va tuz (salt) yordamida bir tomonlama xeshlanadi.
   - Tizimga kirmagan shaxslar auksionda narx taklif qila olmaydi.
3. **Maxsus Administrator Boshqaruv Markazi (`/admin`):**
   - Alohida xavfsiz login (`admin` / `admin123`).
   - Statistika va moliyaviy hisobotlar, yangi lotlar qo'shish, tahrirlash, o'chirish.
   - Barcha takliflar (bids) tarixi, ro'yxatdan o'tgan foydalanuvchilar ro'yxati.
   - Izohlarni moderatsiya qilish va support xabarlariga javob berish.
4. **Savol-Javob va Izohlar:**
   - Avtomobil holati, kraskasi va texnik jihatlari bo'yicha sotuvchi bilan ochiq muloqot.
5. **Mijozlar bilan Aloqa (Support):**
   - 24/7 operator bilan bog'lanish va savollarni ro'yxatga olish.

---

## 4. O'qituvchining Himoyada Berishi Mumkin Bo'lgan Savollari va Javoblar (HIMOYA FAQ)

### ❓ 1-savol: Loyihangizda DevOps yondashuvi qayerda qo'llangan?
> **Javob:** Dastur oddiy skript sifatida emas, to'liq DevOps talablari asosida yaratilgan:
> 1. Dastur va uning barcha talablari `Dockerfile` yordamida konteynerlashtirilgan.
> 2. `docker-compose.yml` orqali Nginx, FastAPI va PostgreSQL o'zaro bog'langan.
> 3. GitHub Actions CI/CD orqali avtomatik testlash va yig'ish yo'lga qo'yilgan.
> 4. `/api/health` endpointi orqali doimiy monitoring va liveness probe o'rnatilgan.

### ❓ 2-savol: Multi-Stage Dockerfile nima beradi va nega 2 bosqich qilindi?
> **Javob:** 
> - **1-bosqich (Builder):** Paketlarni yig'ish uchun `gcc`, `libpq-dev` kabi og'ir kompilyatorlar ishlatiladi va `.whl` fayllari hosil qilinadi.
> - **2-bosqich (Runner):** Yakuniy konteynerga faqat tayyor paketlar ko'chiriladi. Natijada yig'uvchi vositalar yakuniy imidjga kirmaydi, imidj hajmi 3 baravar kichrayadi va xavfsizlik zaifliklari kamayadi.
> - Xavfsizlik uchun konteyner ichida `root` emas, maxsus `appuser` foydalanuvchisi ishlaydi.

### ❓ 3-savol: Nginx Reverse Proxy nima uchun kerak?
> **Javob:** FastAPI serverini to'g'ridan-to'g'ri ochiq internetga chiqarish xavfsizlik nuqtai nazaridan to'g'ri emas. Nginx:
> - Tashqi so'rovlarni 80-portda qabul qilib, ichki `web:8000` ga yo'naltiradi.
> - Statik fayllarni (CSS, JS, avto rasmlari) gzip yordamida siqib beradi.
> - Xavfsizlik sarlavhalarini (Security Headers) qo'shadi va DDOS yuklamalarini yumshatadi.

### ❓ 4-savol: Ma'lumotlar bazasi konteyneri o'chib ketsa, ma'lumotlar yo'qoladimi?
> **Javob:** Yo'q, yo'qolmaydi! Chunki `docker-compose.yml` faylida **Named Volume** (`postgres_data:/var/lib/postgresql/data`) sozlangan. Konteyner to'xtatilsa yoki o'chirilsa ham, barcha avtomobillar, foydalanuvchilar va stavkalar xost tizimining doimiy xotirasida saqlanib qoladi.

### ❓ 5-savol: `/api/health` monitoringi nima vazifani bajaradi?
> **Javob:** Ushbu endpoint orqali orkestrator (Docker yoki Kubernetes) ilova va uning ma'lumotlar bazasi bilan aloqasi sog'lom ekanligini tekshiradi (`SELECT 1` SQL so'rovi orqali). Agar baza ulanishi uzilsa, endpoint HTTP 503 qaytaradi va konteyner holati `unhealthy` bo'lib, avtomatik qayta yuklanadi.

### ❓ 6-savol: Tizimda qanday avtomatlashtirilgan testlar mavjud?
> **Javob:** `tests/test_auction.py` faylida 10 ta to'liq pytest testlari mavjud bo'lib, ular:
> 1. DevOps salomatlik tekshiruvi (`/api/health`);
> 2. Foydalanuvchini ro'yxatdan o'tkazish va kirish (`/api/auth/register`, `/api/auth/login`);
> 3. Minimal qadam qoidasi va stavkalarni qabul qilish (`/api/items/{id}/bid`);
> 4. Past narxli takliflarni bloklash;
> 5. Izohlar va savol-javoblar tizimi;
> 6. Mijozlar murojaatini saqlash;
> 7. Administrator huquqlari va boshqaruvini tekshiradi.

---

## 5. Xulosa

Loyiha davomida **Valiyev Jahongir** va **Xaitqulov Baxtiyor** tomonidan **DevOps Basics** fani doirasidagi barcha talablar to'liq, sifatli va ishlab chiqarish talablariga mos ravishda amalga oshirildi.
