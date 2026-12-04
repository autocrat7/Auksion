"""
Modern Luxury and High-End Car Database for AvtoZor Auction.
Features top trending and premium vehicles in Uzbekistan:
Mercedes-Benz (G63 AMG, S-Class W223), BMW (M5, X7), Porsche (Taycan, 911),
Zeekr (001 FR), Tesla (Cybertruck, Model S Plaid), Range Rover, Audi RS e-tron,
BYD Yangwang U8, Chevrolet Corvette C8, Tahoe, Land Cruiser 300, etc.
All images are hosted locally in /static/images/cars/*.jpg with 100% exact match.
"""

def get_cars_dataset():
    cars = [
        # 1. Mercedes-Benz G63 AMG
        {
            "title": "Mercedes-Benz G63 AMG V8 Biturbo (Gelik)",
            "brand": "Mercedes-Benz",
            "model_name": "G63 AMG",
            "year": 2024,
            "mileage_km": 4200,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 195000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/mercedes_g63.jpg",
            "badge": "PREMIUM",
            "created_by": "Autolux Tashkent",
            "duration_hours": 12,
            "description": "Mercedes-Benz G63 AMG V8 Biturbo 585 ot kuchi. Matoviy qora rang, to'liq zirhli plyonka, Burmester 3D audiotizimi, to'liq qora charm salon va 22 dyuymli forged g'ildiraklar.",
            "sample_comments": [
                {"author": "Valiyev Jahongir", "text": "Rasmiy diler kafolati bormi?"},
                {"author": "Autolux Tashkent", "text": "Ha, rasmiy Mercedes-Benz Uzbekistan dilerida 3 yil kafolat mavjud."}
            ]
        },
        # 2. BMW M5 Competition
        {
            "title": "BMW M5 Competition xDrive (M TwinPower Turbo)",
            "brand": "BMW",
            "model_name": "M5",
            "year": 2024,
            "mileage_km": 6800,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 118000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/bmw_m5.jpg",
            "badge": "SUPER",
            "created_by": "Bavaria Motors",
            "duration_hours": 10,
            "description": "4.4L V8 TwinPower Turbo 625 ot kuchi, 0-100 km/soat: 3.3 soniya. Karbon tom, keramika tormozlar, M Driver's Package va Bowers & Wilkins Diamond audiotizimi.",
            "sample_comments": [
                {"author": "Xaitqulov Baxtiyor", "text": "Drift rejimi bormi to'liq orqa privodga o'tadigan?"},
                {"author": "Bavaria Motors", "text": "Assalomu alaykum! Ha, M xDrive tizimida 2WD to'liq orqa tortuvchi rejim mavjud."}
            ]
        },
        # 3. Porsche Taycan Turbo S
        {
            "title": "Porsche Taycan Turbo S Performance Plus",
            "brand": "Porsche",
            "model_name": "Taycan",
            "year": 2023,
            "mileage_km": 11200,
            "transmission": "Avtomat",
            "fuel_type": "Elektr",
            "city": "Toshkent shahri",
            "starting_price_usd": 125000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/porsche_taycan.jpg",
            "badge": "ELECTRO",
            "created_by": "Porsche Center Tashkent",
            "duration_hours": 8,
            "description": "761 ot kuchi, 0-100 km/soat atigi 2.8 soniyada! 93.4 kVt/soat batareya, to'liq quvvatda 450 km masofa, Porsche Active Suspension Management (PASM) pnevmo-podveska.",
            "sample_comments": [
                {"author": "Sardor Mirzayev", "text": "Tezkor zaryadka stansiyasi sovg'a qilinadimi?"},
                {"author": "Porsche Center Tashkent", "text": "Ha, 22 kW original uy zaryadka qurilmasi komplektda beriladi."}
            ]
        },
        # 4. Mercedes-Benz S-Class S580
        {
            "title": "Mercedes-Benz S-Class S580 4MATIC (W223 Long)",
            "brand": "Mercedes-Benz",
            "model_name": "S-Class",
            "year": 2023,
            "mileage_km": 14500,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 142000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/mercedes_s_class.jpg",
            "badge": "VIP",
            "created_by": "VIP Motors Tashkent",
            "duration_hours": 14,
            "description": "Flagman biznes-klass! Orqa o'rindiqlarda massaj, isitish, sovutish va First-Class konsol. OLED 3D displeylar, proyeksiyali displey va Digital Light faralar.",
            "sample_comments": [
                {"author": "Otabek Q.", "text": "Orqa g'ildiraklari buriladimi?"},
                {"author": "VIP Motors Tashkent", "text": "Ha, orqa g'ildiraklar 10 darajagacha buriladi, shahar ichida manevr qilish juda oson."}
            ]
        },
        # 5. BMW X7 M60i
        {
            "title": "BMW X7 M60i xDrive (7 O'rindiqli Flagman)",
            "brand": "BMW",
            "model_name": "X7",
            "year": 2024,
            "mileage_km": 5500,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Samarqand shahri",
            "starting_price_usd": 135000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/bmw_x7.jpg",
            "badge": "LUXURY",
            "created_by": "Samarkand Premium Auto",
            "duration_hours": 16,
            "description": "Yangi restayling dizayn, 530 ot kuchi, V8 4.4L mild-hybrid. Sky Lounge panoramali lyuk, kristal Swarovski boshqaruv tugmalari, 7 kishilik keng charm salon.",
            "sample_comments": [
                {"author": "Nodirbek", "text": "Mashina O'zbekiston dileridan olinganmi?"},
                {"author": "Samarkand Premium Auto", "text": "Ha, rasmiy BMW Samarqand salonidan to'g'ridan-to'g'ri olingan."}
            ]
        },
        # 6. Porsche 911 Carrera (992)
        {
            "title": "Porsche 911 Carrera S Coupe (Type 992)",
            "brand": "Porsche",
            "model_name": "911",
            "year": 2024,
            "mileage_km": 3200,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 155000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/porsche_911.jpg",
            "badge": "SPORT",
            "created_by": "Speed & Style Auto",
            "duration_hours": 9,
            "description": "Afsonaviy nemis sportkari. 3.0L Twin-Turbo Boxer 450 ot kuchi, 8 pog'onali PDK uzatma qutisi, Sport Chrono paketi va sport egzoz tizimi.",
            "sample_comments": [
                {"author": "Jasur Bek", "text": "Old podveskani ko'tarish funksiyasi bormi?"},
                {"author": "Speed & Style Auto", "text": "Ha, Front Axle Lift tizimi bor, 'lying police' lardan o'tishda muammo bo'lmaydi."}
            ]
        },
        # 7. Zeekr 001 FR
        {
            "title": "Zeekr 001 FR Quad-Motor (1265 Ot Kuchi)",
            "brand": "Zeekr",
            "model_name": "001 FR",
            "year": 2024,
            "mileage_km": 2800,
            "transmission": "Avtomat",
            "fuel_type": "Elektr",
            "city": "Toshkent shahri",
            "starting_price_usd": 78000.0,
            "min_increment_usd": 500.0,
            "image_url": "/static/images/cars/zeekr_001.jpg",
            "badge": "TOP EV",
            "created_by": "Electro Motors UZ",
            "duration_hours": 7,
            "description": "Toshkentdagi eng kuchli elektrokarlardan biri! 4 ta mustaqil elektromotor 1265 ot kuchi, 0-100 km/soat 2.07 soniya! Karbon-keramika tormozlar va tankdek o'z joyida burilish funksiyasi.",
            "sample_comments": [
                {"author": "Alisher B.", "text": "Dasturi ingliz yoki rus tiliga o'girilganmi?"},
                {"author": "Electro Motors UZ", "text": "Ha, eng so'nggi 5.1 dasturiy ta'minoti va rus tili to'liq o'rnatilgan."}
            ]
        },
        # 8. Tesla Cybertruck Foundation Series
        {
            "title": "Tesla Cybertruck Foundation Series Cyberbeast",
            "brand": "Tesla",
            "model_name": "Cybertruck",
            "year": 2024,
            "mileage_km": 1900,
            "transmission": "Avtomat",
            "fuel_type": "Elektr",
            "city": "Toshkent shahri",
            "starting_price_usd": 115000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/tesla_cybertruck.jpg",
            "badge": "EXCLUSIVE",
            "created_by": "Futuristic Cars UZ",
            "duration_hours": 15,
            "description": "Haqiqiy ultra-qattiq zanglamas po'lat zirhli korpus va o'q o'tmas oynalar! 845 ot kuchi, Beast Mode (0-100 km/soat: 2.6s), Steer-by-Wire rul tizimi va 43 dyuymli ulkan g'ildiraklar.",
            "sample_comments": [
                {"author": "Valiyev Jahongir", "text": "O'zbekistonda ro'yxatdan o'tganmi?"},
                {"author": "Futuristic Cars UZ", "text": "Ha, bojxona to'lovlari to'liq to'langan, Toshkent davlat raqamiga ega."}
            ]
        },
        # 9. Tesla Model S Plaid
        {
            "title": "Tesla Model S Plaid Tri-Motor (1020 HP)",
            "brand": "Tesla",
            "model_name": "Model S",
            "year": 2023,
            "mileage_km": 15000,
            "transmission": "Avtomat",
            "fuel_type": "Elektr",
            "city": "Toshkent shahri",
            "starting_price_usd": 82000.0,
            "min_increment_usd": 500.0,
            "image_url": "/static/images/cars/tesla_model_s.jpg",
            "badge": "SPEED",
            "created_by": "Tesla Club Tashkent",
            "duration_hours": 11,
            "description": "Dunyodagi eng tezkor seriyali sedanlardan biri. 3 ta motor 1020 ot kuchi, 0-100 km/soat 2.1 soniya. Yoke rul, Full Self-Driving (FSD) avtopilot va 600 km masofa zaxirasi.",
            "sample_comments": [
                {"author": "Bobur", "text": "Supercharger ulanishi ishlaydimi?"},
                {"author": "Tesla Club Tashkent", "text": "CCS2 yevropa standarti adapteri va barcha yangilanishlar faol."}
            ]
        },
        # 10. Range Rover Autobiography
        {
            "title": "Range Rover Autobiography L460 (V8 4.4L)",
            "brand": "Range Rover",
            "model_name": "Autobiography",
            "year": 2024,
            "mileage_km": 7400,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 185000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/range_rover.jpg",
            "badge": "AUTOBIO",
            "created_by": "British Motors Tashkent",
            "duration_hours": 18,
            "description": "Britaniya aristokratiyasi cho'qqisi. 530 ot kuchi BMW V8 dvigateli, pnevmo-podveska, 35 karnayli Meridian Signature audio, 23 dyuymli g'ildiraklar va maxsus buyurtmali oq charm salon.",
            "sample_comments": [
                {"author": "Xaitqulov Baxtiyor", "text": "Saloni 4 o'rindiqli Executivemi?"},
                {"author": "British Motors Tashkent", "text": "Ha, orqa markaziy konsolli eng qimmat 4 o'rinli Executive Class salon."}
            ]
        },
        # 11. Audi RS e-tron GT
        {
            "title": "Audi RS e-tron GT Quattro (646 HP Gran Turismo)",
            "brand": "Audi",
            "model_name": "e-tron GT",
            "year": 2024,
            "mileage_km": 4900,
            "transmission": "Avtomat",
            "fuel_type": "Elektr",
            "city": "Toshkent shahri",
            "starting_price_usd": 96000.0,
            "min_increment_usd": 500.0,
            "image_url": "/static/images/cars/audi_etron_gt.jpg",
            "badge": "RS",
            "created_by": "Audi Center Tashkent",
            "duration_hours": 8,
            "description": "Haqiqiy san'at asari dizayn. 646 ot kuchi, to'liq tortuvchi Quattro, Bang & Olufsen 3D audio, karbon aerodinamik paket va laser faralar.",
            "sample_comments": [
                {"author": "Dilshod", "text": "Quvvatlanish tezligi qanday?"},
                {"author": "Audi Center Tashkent", "text": "800 voltli arxitektura sababli 5% dan 80% gacha atigi 22 daqiqada quvvat oladi."}
            ]
        },
        # 12. BYD Yangwang U8
        {
            "title": "BYD Yangwang U8 Luxury Edition (Amfibiya SUV)",
            "brand": "BYD",
            "model_name": "Yangwang U8",
            "year": 2024,
            "mileage_km": 3100,
            "transmission": "Avtomat",
            "fuel_type": "Gibrid",
            "city": "Toshkent shahri",
            "starting_price_usd": 160000.0,
            "min_increment_usd": 1000.0,
            "image_url": "/static/images/cars/yangwang_u8.jpg",
            "badge": "AMFIBIYA",
            "created_by": "BYD Flagship Tashkent",
            "duration_hours": 13,
            "description": "Suvda 30 daqiqa cho'kmasdan suza oladigan va yerda 360 daraja tankdek aylanadigan dunyodagi yagona SUV! 1197 ot kuchi, 4 ta mustaqil dvigatel, DiSus-P gidravlik podveska va 1000 km umumiy yurish masofasi.",
            "sample_comments": [
                {"author": "Sherzod", "text": "Haqiqatdan suvda suza oladimi?"},
                {"author": "BYD Flagship Tashkent", "text": "Ha, IP68 suv o'tkazmaslik sertifikati bor va favqulodda suzish rejimi zavod tomonidan kafolatlangan."}
            ]
        },
        # 13. Chevrolet Corvette C8
        {
            "title": "Chevrolet Corvette C8 Stingray 3LT (Mid-Engine V8)",
            "brand": "Chevrolet",
            "model_name": "Corvette C8",
            "year": 2023,
            "mileage_km": 8300,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 89000.0,
            "min_increment_usd": 500.0,
            "image_url": "/static/images/cars/corvette_c8.jpg",
            "badge": "SUPERCAR",
            "created_by": "USA Sport Motors",
            "duration_hours": 10,
            "description": "Ferrari va Lamborghini andozasida yaratilgan markaziy motorli Amerika superkari. 6.2L LT2 V8 atmosferik 495 ot kuchi, ochiluvchi targa tom, Z51 Performance paketi va Magnetic Ride Control.",
            "sample_comments": [
                {"author": "Rustam", "text": "Tomi yukxonaga sig'adimi?"},
                {"author": "USA Sport Motors", "text": "Ha, yengil targa tomi orqa yukxonaga maxsus qotiriladi."}
            ]
        },
        # 14. Toyota Land Cruiser 300
        {
            "title": "Toyota Land Cruiser 300 GR Sport (Twin Turbo V6)",
            "brand": "Toyota",
            "model_name": "Land Cruiser",
            "year": 2023,
            "mileage_km": 19500,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Buxoro shahri",
            "starting_price_usd": 98000.0,
            "min_increment_usd": 500.0,
            "image_url": "/static/images/cars/land_cruiser.jpg",
            "badge": "OFFROAD",
            "created_by": "Toyota Center Bukhara",
            "duration_hours": 14,
            "description": "3.5L Twin-Turbo V6 415 ot kuchi, 10 pog'onali avtomat. GR Sport maxsus differensial blokirovkalari, E-KDSS elektron tizimi va qizil-qora sport charm salon.",
            "sample_comments": [
                {"author": "Murodjon", "text": "Dubay yoki Yevropa versiyasi?"},
                {"author": "Toyota Center Bukhara", "text": "Rasmiy dilerlik kafolatiga ega Yevropa spetsifikatsiyasi."}
            ]
        },
        # 15. Chevrolet Tahoe RST
        {
            "title": "Chevrolet Tahoe RST 6.2L EcoTec3 V8 (420 HP)",
            "brand": "Chevrolet",
            "model_name": "Tahoe",
            "year": 2023,
            "mileage_km": 18000,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 86000.0,
            "min_increment_usd": 500.0,
            "image_url": "/static/images/cars/tahoe.jpg",
            "badge": "CHEVROLET",
            "created_by": "Chevrolet Official Salon",
            "duration_hours": 12,
            "description": "Eng kuchli 6.2L V8 dvigatel, qora Street Performance dizayn, 22 dyuymli qora disklar, pnevmatik podveska, 7 ta qulay o'rindiq va orqa yo'lovchilar uchun monitorlar.",
            "sample_comments": [
                {"author": "Olimbek", "text": "Benzin sarfi shahar ichida qancha?"},
                {"author": "Chevrolet Official Salon", "text": "Silindrlarni o'chirish texnologiyasi bilan o'rtacha 14-16 litr sarflaydi."}
            ]
        },
        # 16. BYD Song Plus EV
        {
            "title": "BYD Song Plus Champion Edition EV (605 km)",
            "brand": "BYD",
            "model_name": "Song Plus",
            "year": 2024,
            "mileage_km": 8200,
            "transmission": "Avtomat",
            "fuel_type": "Elektr",
            "city": "Toshkent shahri",
            "starting_price_usd": 27500.0,
            "min_increment_usd": 200.0,
            "image_url": "/static/images/cars/byd_song_plus.jpg",
            "badge": "BESTSELLER",
            "created_by": "BYD Tashkent Center",
            "duration_hours": 6,
            "description": "O'zbekistonda eng ommabop krossover! Blade Battery xavfsiz batareya, aylanuvchi 15.6 dyuymli planshet, ventilyatsiyali o'rindiqlar va panoramali tom.",
            "sample_comments": [
                {"author": "Ulug'bek", "text": "Dasturi yangilanganmi?"},
                {"author": "BYD Tashkent Center", "text": "Ha, SIM-karta faollashtirilgan va barcha ilovalar o'rnatilgan."}
            ]
        },
        # 17. BYD Han EV Flagship
        {
            "title": "BYD Han EV Flagship Edition (AWD 517 HP)",
            "brand": "BYD",
            "model_name": "Han",
            "year": 2024,
            "mileage_km": 9400,
            "transmission": "Avtomat",
            "fuel_type": "Elektr",
            "city": "Toshkent shahri",
            "starting_price_usd": 34000.0,
            "min_increment_usd": 250.0,
            "image_url": "/static/images/cars/byd_han.jpg",
            "badge": "BUSINESS",
            "created_by": "BYD Yunusobod",
            "duration_hours": 9,
            "description": "Hashamatli biznes sedan! To'liq 4WD 517 ot kuchi, 0-100 km/soat 3.9 soniya, Nappa charmidan salon, Dynaudio audiotizimi va orqa yo'lovchilar boshqaruv ekrani.",
            "sample_comments": [
                {"author": "Nodir", "text": "Bir zaryadda haqiqiy yurish masofasi qancha?"},
                {"author": "BYD Yunusobod", "text": "Shahar ichida konditsioner bilan bemalol 550 km masofa bosib o'tadi."}
            ]
        },
        # 18. Kia K5 GT-Line
        {
            "title": "Kia K5 GT-Line 2.5 Smartstream (Full Panorama)",
            "brand": "Kia",
            "model_name": "K5",
            "year": 2023,
            "mileage_km": 21000,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 31500.0,
            "min_increment_usd": 250.0,
            "image_url": "/static/images/cars/kia_k5.jpg",
            "badge": "GT-LINE",
            "created_by": "Kia Uzbekistan Motors",
            "duration_hours": 8,
            "description": "194 ot kuchi, 8 pog'onali avtomat uzatma qutisi, panoramali tom, Bose audiotizimi, qizil sport charm salon va 360 darajali kameralar tizimi.",
            "sample_comments": [
                {"author": "Kamron", "text": "Kraskasi toza, petnosi yo'qmi?"},
                {"author": "Kia Uzbekistan Motors", "text": "Kraskasi 100% toza, hech qanday nuqsoni yo'q, xizmat ko'rsatish tarixi bor."}
            ]
        },
        # 19. Hyundai Santa Fe Calligraphy
        {
            "title": "Hyundai Santa Fe Calligraphy 2.5T AWD (2024 Model)",
            "brand": "Hyundai",
            "model_name": "Santa Fe",
            "year": 2024,
            "mileage_km": 7200,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 48000.0,
            "min_increment_usd": 300.0,
            "image_url": "/static/images/cars/hyundai_santa_fe.jpg",
            "badge": "NEW GEN",
            "created_by": "Hyundai Premium Tashkent",
            "duration_hours": 11,
            "description": "Yangi avlod futuristik to'rtburchak dizayn! 281 ot kuchi 2.5L Turbo dvigatel, ikkitalik 12.3 dyuymli kavisli ekranlar, Nappa charm va Relax o'rindiqlar.",
            "sample_comments": [
                {"author": "Sardor", "text": "H-shaklidagi chiroqlari zavodskoymi?"},
                {"author": "Hyundai Premium Tashkent", "text": "Ha, yangi avlodning o'ziga xos imzosi bo'lgan zavod H-LED faralari."}
            ]
        },
        # 20. Toyota Camry 70 / 80
        {
            "title": "Toyota Camry 2.5 Hybrid Premium (XV70 Restyling)",
            "brand": "Toyota",
            "model_name": "Camry",
            "year": 2023,
            "mileage_km": 24000,
            "transmission": "Avtomat",
            "fuel_type": "Gibrid",
            "city": "Farg'ona shahri",
            "starting_price_usd": 35000.0,
            "min_increment_usd": 250.0,
            "image_url": "/static/images/cars/toyota_camry.jpg",
            "badge": "HYBRID",
            "created_by": "Fergana Auto Trade",
            "duration_hours": 9,
            "description": "O'zbekistonda afsonaviy ishonchlilik ramzi! 218 ot kuchi gibrid dvigatel, benzin sarfi shahar ichida atigi 4.5 litr. JBL audio, ventilyatsiyali charm salon.",
            "sample_comments": [
                {"author": "Akrom", "text": "Batareykasi qanday holatda?"},
                {"author": "Fergana Auto Trade", "text": "Gibrid batareya diagnostika qilingan, 100% ideal holatda."}
            ]
        },
        # 21. Chevrolet Malibu 2 Premier Turbo
        {
            "title": "Chevrolet Malibu 2 Premier 2.0 Turbo (Black Edition)",
            "brand": "Chevrolet",
            "model_name": "Malibu",
            "year": 2023,
            "mileage_km": 19000,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Andijon shahri",
            "starting_price_usd": 28500.0,
            "min_increment_usd": 200.0,
            "image_url": "/static/images/cars/malibu.jpg",
            "badge": "TURBO",
            "created_by": "Andijan Motors",
            "duration_hours": 7,
            "description": "253 ot kuchi, 9 pog'onali avtomat uzatma qutisi, to'liq qora rang (Black Edition), panoramali tom, ventilyatsiyali o'rindiqlar va Bose audiotizimi.",
            "sample_comments": [
                {"author": "Jamshid", "text": "Moylari almashtirilganmi?"},
                {"author": "Andijan Motors", "text": "Ha, yaqinda original Motul moyi quyilgan, xodovoylari tekshirilgan."}
            ]
        },
        # 22. Chevrolet Tracker 2 Premier Plus
        {
            "title": "Chevrolet Tracker 2 Premier Plus (Redline Package)",
            "brand": "Chevrolet",
            "model_name": "Tracker",
            "year": 2024,
            "mileage_km": 11000,
            "transmission": "Avtomat",
            "fuel_type": "Benzin",
            "city": "Toshkent shahri",
            "starting_price_usd": 18800.0,
            "min_increment_usd": 100.0,
            "image_url": "/static/images/cars/tracker.jpg",
            "badge": "REDLINE",
            "created_by": "Chilonzor Auto",
            "duration_hours": 6,
            "description": "Eng to'liq Redline pozitsiya: panoramali tom, o'rindiqlar isitgichi, ko'rinmas zonalar datchigi, to'xtash assistenti va qizil chiziqli 17 dyuymli qora g'ildiraklar.",
            "sample_comments": [
                {"author": "Bobur", "text": "Benzin tanlaydimi?"},
                {"author": "Chilonzor Auto", "text": "AI-92 va AI-95 benzinida juda tejamkor va yaxshi yuradi."}
            ]
        }
    ]
    return cars
