LANGUAGES = {
    "uz": {"name": "O'zbekcha", "flag": "🇺🇿"},
    "uz_cyrl": {"name": "Ўзбекча", "flag": "🇺🇿"},
    "ru": {"name": "Русский", "flag": "🇷🇺"},
    "en": {"name": "English", "flag": "🇺🇸"},
    "tr": {"name": "Türkçe", "flag": "🇹🇷"},
    "kk": {"name": "Қазақша", "flag": "🇰🇿"},
    "ky": {"name": "Кыргызча", "flag": "🇰🇬"},
    "tg": {"name": "Тоҷикӣ", "flag": "🇹🇯"},
    "de": {"name": "Deutsch", "flag": "🇩🇪"},
    "fr": {"name": "Français", "flag": "🇫🇷"},
    "es": {"name": "Español", "flag": "🇪🇸"},
    "ar": {"name": "العربية", "flag": "🇸🇦"},
    "zh": {"name": "中文", "flag": "🇨🇳"},
    "ja": {"name": "日本語", "flag": "🇯🇵"},
    "ko": {"name": "한국어", "flag": "🇰🇷"},
}

STRINGS = {
    "uz": {
        "welcome": (
            "🖥️ <b>PC Builder Bot</b>ga xush kelibsiz, {name}!\n\n"
            "Bu yerda siz o'zingizning orzuingizdagi kompyuterni 0 dan yig'ishingiz mumkin:\n"
            "• 📸 Barcha jihozlarning 100% rasmi va aniq xususiyatlari\n"
            "• 💰 Aniq umumiy narx hisobi ({currency})\n"
            "• 🔍 Moslik (Compatibility) va FPS tekshiruvi\n"
            "• 🧾 Tayyor chek (rasm) va saqlash imkoniyati\n\n"
            "Quyidagi menyudan kerakli bo'limni tanlang:"
        ),
        "btn_builder": "🛠️ Kompyuter yig'ish",
        "btn_presets": "⚡ Tayyor yig'malar",
        "btn_smart_budget": "🎯 Byudjet bo'yicha tanlash",
        "btn_search": "🔍 Qidiruv",
        "btn_profile": "👤 Profil",
        "btn_settings": "⚙️ Sozlamalar",
        "btn_back": "⬅️ Orqaga",
        "btn_main_menu": "🏠 Bosh menyu",
        "builder_title": "🛠️ <b>Sizning Kompyuter Yig'mangiz</b>",
        "total_price": "💰 <b>Umumiy narx:</b> {price}",
        "total_tdp": "⚡ <b>Quvvat sarfi:</b> {tdp}W",
        "compat_ok": "✅ <b>Moslik:</b> Barcha qismlar 100% mos!",
        "compat_warn": "⚠️ <b>Diqqat:</b>\n{issues}",
        "compat_incomplete": "ℹ️ Yig'ma to'liq emas (majburiy qismlar: {missing})",
        "select_category": "Qo'shish yoki almashtirish uchun bo'limni tanlang:",
        "btn_receipt": "🧾 Chek rasmini olish",
        "btn_save_build": "💾 Yig'mani saqlash",
        "btn_clear_build": "🗑️ Tozalash",
        "btn_fps_check": "🎮 FPS & Bottleneck",
        "btn_add_to_build": "✅ Yig'maga qo'shish",
        "btn_in_build": "✔️ Yig'mada tanlangan",
        "btn_fav": "❤️ Sevimlilarga",
        "btn_unfav": "💔 Sevimlilardan olish",
        "added_toast": "✅ {name} yig'maga qo'shildi!",
        "cleared_toast": "🗑️ Yig'ma tozalandi!",
        "saved_prompt": "💾 Yig'mangizga nom bering (masalan: <i>Mening Gaming PC</i>):",
        "saved_success": "✅ <b>{name}</b> muvaffaqiyatli saqlandi! Uni 👤 Profil bo'limida ko'rishingiz mumkin.",
        "profile_title": (
            "👤 <b>Foydalanuvchi Profili</b>\n\n"
            "🆔 ID: <code>{user_id}</code>\n"
            "👤 Ism: <b>{name}</b>\n"
            "🌐 Til: <b>{lang}</b>\n"
            "💱 Valyuta: <b>{currency}</b>\n"
            "💾 Saqlangan yig'malar: <b>{saved_count}</b> ta\n"
            "❤️ Sevimli jihozlar: <b>{fav_count}</b> ta"
        ),
        "btn_my_builds": "💾 Mening yig'malarim",
        "btn_my_favs": "❤️ Sevimlilar",
        "settings_title": "⚙️ <b>Sozlamalar</b>\n\nTil va valyutani o'zingizga moslang:",
        "btn_change_lang": "🌐 Tilni o'zgartirish ({lang})",
        "btn_change_curr": "💱 Valyutani o'zgartirish ({curr})",
        "choose_lang": "🌐 <b>Tilni tanlang</b> (15 ta til mavjud):",
        "choose_curr": "💱 <b>Valyutani tanlang</b> (8 ta valyuta mavjud):",
        "lang_updated": "✅ Til o'zgartirildi: {lang}",
        "curr_updated": "✅ Valyuta o'zgartirildi: {curr}",
        "presets_title": "⚡ <b>Tayyor Kompyuter Yig'malari</b>\n\nBir bosishda yuklab oling va narxini ko'ring:",
        "btn_load_preset": "📥 Yig'maga yuklash",
        "preset_loaded": "✅ Tayyor yig'ma yuklandi!",
        "budget_prompt": "🎯 <b>Byudjet bo'yicha aqlli tanlov</b>\n\nQancha byudjetingiz bor? ({currency} da raqam yozing, masalan: <code>1000</code> yoki tugmani bosing):",
        "search_prompt": "🔍 <b>Jihoz qidirish</b>\n\nJihoz nomi yoki brendini yozing (masalan: <code>RTX 4070</code>, <code>Ryzen</code>, <code>Samsung</code>):",
        "no_results": "❌ Hech narsa topilmadi. Boshqa so'z bilan urinib ko'ring.",
        "cat_cpu": "Protsessor (CPU)",
        "cat_motherboard": "Ona plata (Motherboard)",
        "cat_ram": "Tezkor xotira (RAM)",
        "cat_gpu": "Videokarta (GPU)",
        "cat_storage": "Xotira (SSD)",
        "cat_psu": "Blok pitaniya (PSU)",
        "cat_case": "Korpus (Case)",
        "cat_cooler": "Sovutgich (Cooler)",
        "cat_monitor": "Monitor",
    },
    "uz_cyrl": {
        "welcome": (
            "🖥️ <b>PC Builder Bot</b>га хуш келибсиз, {name}!\n\n"
            "Бу ерда сиз орзуингиздаги компьютерни 0 дан йиғишингиз мумкин:\n"
            "• 📸 Барча жиҳозларнинг 100% расми ва аниқ хусусиятлари\n"
            "• 💰 Аниқ умумий нарх ҳисоби ({currency})\n"
            "• 🔍 Мослик ва FPS текшируви\n"
            "• 🧾 Тайёр чек расми ва сақлаш имконияти\n\n"
            "Қуйидаги менюдан керакли бўлимни танланг:"
        ),
        "btn_builder": "🛠️ Компьютер йиғиш",
        "btn_presets": "⚡ Тайёр йиғмалар",
        "btn_smart_budget": "🎯 Бюджет бўйича танлаш",
        "btn_search": "🔍 Қидирув",
        "btn_profile": "👤 Профил",
        "btn_settings": "⚙️ Созламалар",
        "btn_back": "⬅️ Орқага",
        "btn_main_menu": "🏠 Бош меню",
        "builder_title": "🛠️ <b>Сизнинг Компьютер Йиғмангиз</b>",
        "total_price": "💰 <b>Умумий нарх:</b> {price}",
        "total_tdp": "⚡ <b>Қувват сарфи:</b> {tdp}W",
        "compat_ok": "✅ <b>Мослик:</b> Барча қисмлар 100% мос!",
        "compat_warn": "⚠️ <b>Диққат:</b>\n{issues}",
        "compat_incomplete": "ℹ️ Йиғма тўлиқ эмас (мажбурий қисмлар: {missing})",
        "select_category": "Қўшиш ёки алмаштириш учун бўлимни танланг:",
        "btn_receipt": "🧾 Чек расмини олиш",
        "btn_save_build": "💾 Йиғмани сақлаш",
        "btn_clear_build": "🗑️ Тозалаш",
        "btn_fps_check": "🎮 FPS & Bottleneck",
        "btn_add_to_build": "✅ Йиғмага қўшиш",
        "btn_in_build": "✔️ Йиғмада танланган",
        "btn_fav": "❤️ Севимлиларга",
        "btn_unfav": "💔 Севимлилардан олиш",
        "added_toast": "✅ {name} йиғмага қўшилди!",
        "cleared_toast": "🗑️ Йиғма тозаланди!",
        "saved_prompt": "💾 Йиғмангизга ном беринг:",
        "saved_success": "✅ <b>{name}</b> муваффақиятли сақланди!",
        "profile_title": (
            "👤 <b>Фойдаланувчи Профили</b>\n\n"
            "🆔 ID: <code>{user_id}</code>\n"
            "👤 Исм: <b>{name}</b>\n"
            "🌐 Тил: <b>{lang}</b>\n"
            "💱 Валюта: <b>{currency}</b>\n"
            "💾 Сақланган йиғмалар: <b>{saved_count}</b> та\n"
            "❤️ Севимли жиҳозлар: <b>{fav_count}</b> та"
        ),
        "btn_my_builds": "💾 Менинг йиғмаларим",
        "btn_my_favs": "❤️ Севимлилар",
        "settings_title": "⚙️ <b>Созламалар</b>\n\nТил ва валютани созланг:",
        "btn_change_lang": "🌐 Тилни ўзгартириш ({lang})",
        "btn_change_curr": "💱 Валютани ўзгартириш ({curr})",
        "choose_lang": "🌐 <b>Тилни танланг</b> (15 та тил):",
        "choose_curr": "💱 <b>Валютани танланг</b> (8 та валюта):",
        "lang_updated": "✅ Тил ўзгартирилди: {lang}",
        "curr_updated": "✅ Валюта ўзгартирилди: {curr}",
        "presets_title": "⚡ <b>Тайёр Компьютер Йиғмалари</b>\n\nБир босишда юклаб олинг:",
        "btn_load_preset": "📥 Йиғмага юклаш",
        "preset_loaded": "✅ Тайёр йиғма юкланди!",
        "budget_prompt": "🎯 <b>Бюджет бўйича ақлли танлов</b>\n\nБюджетингизни киритинг ({currency}):",
        "search_prompt": "🔍 <b>Жиҳоз қидириш</b>\n\nЖиҳоз номи ёки брендини ёзинг:",
        "no_results": "❌ Ҳеч нарса топилмади.",
        "cat_cpu": "Процессор (CPU)",
        "cat_motherboard": "Она плата (Motherboard)",
        "cat_ram": "Тезкор хотира (RAM)",
        "cat_gpu": "Видеокарта (GPU)",
        "cat_storage": "Хотира (SSD)",
        "cat_psu": "Блок питания (PSU)",
        "cat_case": "Корпус (Case)",
        "cat_cooler": "Совутгич (Cooler)",
        "cat_monitor": "Монитор",
    },
    "ru": {
        "welcome": (
            "🖥️ Добро пожаловать в <b>PC Builder Bot</b>, {name}!\n\n"
            "Здесь вы можете собрать компьютер мечты с нуля:\n"
            "• 📸 100% фото и точные характеристики каждого компонента\n"
            "• 💰 Точный расчёт общей стоимости ({currency})\n"
            "• 🔍 Проверка совместимости и оценка FPS\n"
            "• 🧾 Красивый чек-лист (картинка) и сохранение сборок\n\n"
            "Выберите нужный раздел в меню ниже:"
        ),
        "btn_builder": "🛠️ Собрать ПК",
        "btn_presets": "⚡ Готовые сборки",
        "btn_smart_budget": "🎯 Подбор по бюджету",
        "btn_search": "🔍 Поиск",
        "btn_profile": "👤 Профиль",
        "btn_settings": "⚙️ Настройки",
        "btn_back": "⬅️ Назад",
        "btn_main_menu": "🏠 Главное меню",
        "builder_title": "🛠️ <b>Ваша сборка ПК</b>",
        "total_price": "💰 <b>Общая стоимость:</b> {price}",
        "total_tdp": "⚡ <b>Энергопотребление:</b> {tdp}W",
        "compat_ok": "✅ <b>Совместимость:</b> Все детали 100% совместимы!",
        "compat_warn": "⚠️ <b>Внимание:</b>\n{issues}",
        "compat_incomplete": "ℹ️ Сборка неполная (обязательные: {missing})",
        "select_category": "Выберите категорию для добавления или замены:",
        "btn_receipt": "🧾 Получить чек (PNG)",
        "btn_save_build": "💾 Сохранить сборку",
        "btn_clear_build": "🗑️ Очистить",
        "btn_fps_check": "🎮 FPS и Bottleneck",
        "btn_add_to_build": "✅ Добавить в сборку",
        "btn_in_build": "✔️ Выбрано в сборке",
        "btn_fav": "❤️ В избранное",
        "btn_unfav": "💔 Убрать из избранного",
        "added_toast": "✅ {name} добавлен в сборку!",
        "cleared_toast": "🗑️ Сборка очищена!",
        "saved_prompt": "💾 Введите название для вашей сборки:",
        "saved_success": "✅ Сборка <b>{name}</b> успешно сохранена!",
        "profile_title": (
            "👤 <b>Профиль пользователя</b>\n\n"
            "🆔 ID: <code>{user_id}</code>\n"
            "👤 Имя: <b>{name}</b>\n"
            "🌐 Язык: <b>{lang}</b>\n"
            "💱 Валюта: <b>{currency}</b>\n"
            "💾 Сохранённые сборки: <b>{saved_count}</b>\n"
            "❤️ Избранное: <b>{fav_count}</b>"
        ),
        "btn_my_builds": "💾 Мои сборки",
        "btn_my_favs": "❤️ Избранное",
        "settings_title": "⚙️ <b>Настройки</b>\n\nВыберите удобный язык и валюту:",
        "btn_change_lang": "🌐 Сменить язык ({lang})",
        "btn_change_curr": "💱 Сменить валюту ({curr})",
        "choose_lang": "🌐 <b>Выберите язык</b> (15 языков):",
        "choose_curr": "💱 <b>Выберите валюту</b> (8 валют):",
        "lang_updated": "✅ Язык изменён: {lang}",
        "curr_updated": "✅ Валюта изменена: {curr}",
        "presets_title": "⚡ <b>Готовые сборки ПК</b>\n\nЗагрузите в один клик:",
        "btn_load_preset": "📥 Загрузить в сборку",
        "preset_loaded": "✅ Готовая сборка загружена!",
        "budget_prompt": "🎯 <b>Умный подбор по бюджету</b>\n\nВведите ваш бюджет ({currency}):",
        "search_prompt": "🔍 <b>Поиск комплектующих</b>\n\nВведите название или бренд:",
        "no_results": "❌ Ничего не найдено.",
        "cat_cpu": "Процессор (CPU)",
        "cat_motherboard": "Материнская плата",
        "cat_ram": "Оперативная память (RAM)",
        "cat_gpu": "Видеокарта (GPU)",
        "cat_storage": "Накопитель (SSD)",
        "cat_psu": "Блок питания (PSU)",
        "cat_case": "Корпус (Case)",
        "cat_cooler": "Охлаждение (Cooler)",
        "cat_monitor": "Монитор",
    },
    "en": {
        "welcome": (
            "🖥️ Welcome to <b>PC Builder Bot</b>, {name}!\n\n"
            "Build your dream PC from scratch right inside Telegram:\n"
            "• 📸 100% visual product cards & exact specs for every part\n"
            "• 💰 Accurate total price calculation ({currency})\n"
            "• 🔍 Live compatibility & FPS bottleneck check\n"
            "• 🧾 Exportable PNG spec-sheet receipt & saved builds\n\n"
            "Choose an option from the menu below:"
        ),
        "btn_builder": "🛠️ Build PC",
        "btn_presets": "⚡ Ready Presets",
        "btn_smart_budget": "🎯 Smart Budget Picker",
        "btn_search": "🔍 Search Parts",
        "btn_profile": "👤 Profile",
        "btn_settings": "⚙️ Settings",
        "btn_back": "⬅️ Back",
        "btn_main_menu": "🏠 Main Menu",
        "builder_title": "🛠️ <b>Your PC Configuration</b>",
        "total_price": "💰 <b>Total Price:</b> {price}",
        "total_tdp": "⚡ <b>Est. Power Draw:</b> {tdp}W",
        "compat_ok": "✅ <b>Compatibility:</b> All parts are 100% compatible!",
        "compat_warn": "⚠️ <b>Compatibility Warnings:</b>\n{issues}",
        "compat_incomplete": "ℹ️ Incomplete build (missing required: {missing})",
        "select_category": "Select a category to add or replace a component:",
        "btn_receipt": "🧾 Get Receipt (PNG)",
        "btn_save_build": "💾 Save Build",
        "btn_clear_build": "🗑️ Clear",
        "btn_fps_check": "🎮 FPS & Bottleneck",
        "btn_add_to_build": "✅ Add to Build",
        "btn_in_build": "✔️ Selected in Build",
        "btn_fav": "❤️ Favorite",
        "btn_unfav": "💔 Unfavorite",
        "added_toast": "✅ {name} added to your build!",
        "cleared_toast": "🗑️ Build cleared!",
        "saved_prompt": "💾 Enter a name for your build (e.g. <i>My Gaming Rig</i>):",
        "saved_success": "✅ <b>{name}</b> saved! View it in 👤 Profile.",
        "profile_title": (
            "👤 <b>User Profile</b>\n\n"
            "🆔 ID: <code>{user_id}</code>\n"
            "👤 Name: <b>{name}</b>\n"
            "🌐 Language: <b>{lang}</b>\n"
            "💱 Currency: <b>{currency}</b>\n"
            "💾 Saved Builds: <b>{saved_count}</b>\n"
            "❤️ Favorites: <b>{fav_count}</b>"
        ),
        "btn_my_builds": "💾 My Saved Builds",
        "btn_my_favs": "❤️ Favorites",
        "settings_title": "⚙️ <b>Settings</b>\n\nCustomize your language and currency:",
        "btn_change_lang": "🌐 Change Language ({lang})",
        "btn_change_curr": "💱 Change Currency ({curr})",
        "choose_lang": "🌐 <b>Select Language</b> (15 available):",
        "choose_curr": "💱 <b>Select Currency</b> (8 available):",
        "lang_updated": "✅ Language updated: {lang}",
        "curr_updated": "✅ Currency updated: {curr}",
        "presets_title": "⚡ <b>Ready-Made PC Builds</b>\n\nLoad any preset with 1 click:",
        "btn_load_preset": "📥 Load into Builder",
        "preset_loaded": "✅ Preset loaded into your builder!",
        "budget_prompt": "🎯 <b>Smart Budget Picker</b>\n\nEnter your target budget in {currency} (e.g. <code>1000</code>):",
        "search_prompt": "🔍 <b>Search Components</b>\n\nType a part name or brand (e.g. <code>RTX 4070</code>, <code>Ryzen</code>):",
        "no_results": "❌ No components found. Try another keyword.",
        "cat_cpu": "Processor (CPU)",
        "cat_motherboard": "Motherboard",
        "cat_ram": "Memory (RAM)",
        "cat_gpu": "Graphics Card (GPU)",
        "cat_storage": "Storage (SSD)",
        "cat_psu": "Power Supply (PSU)",
        "cat_case": "PC Case",
        "cat_cooler": "CPU Cooler",
        "cat_monitor": "Monitor",
    },
    "tr": {
        "welcome": (
            "🖥️ <b>PC Builder Bot</b>'a hoş geldiniz, {name}!\n\n"
            "Hayalinizdeki bilgisayarı sıfırdan toplayın:\n"
            "• 📸 Tüm parçaların %100 görseli ve teknik özellikleri\n"
            "• 💰 Kesin toplam fiyat hesaplama ({currency})\n"
            "• 🔍 Uyumluluk ve FPS kontrolü\n"
            "• 🧾 PNG özet fişi ve sistem kaydetme\n\n"
            "Aşağıdaki menüden seçim yapın:"
        ),
        "btn_builder": "🛠️ PC Topla",
        "btn_presets": "⚡ Hazır Sistemler",
        "btn_smart_budget": "🎯 Bütçeye Göre Öneri",
        "btn_search": "🔍 Parça Ara",
        "btn_profile": "👤 Profil",
        "btn_settings": "⚙️ Ayarlar",
        "btn_back": "⬅️ Geri",
        "btn_main_menu": "🏠 Ana Menü",
        "builder_title": "🛠️ <b>PC Yapılandırmanız</b>",
        "total_price": "💰 <b>Toplam Fiyat:</b> {price}",
        "total_tdp": "⚡ <b>Tahmini Güç:</b> {tdp}W",
        "compat_ok": "✅ <b>Uyumluluk:</b> Tüm parçalar %100 uyumlu!",
        "compat_warn": "⚠️ <b>Uyarılar:</b>\n{issues}",
        "compat_incomplete": "ℹ️ Eksik zorunlu parçalar: {missing}",
        "select_category": "Eklemek veya değiştirmek için kategori seçin:",
        "btn_receipt": "🧾 Fiş Al (PNG)",
        "btn_save_build": "💾 Sistemi Kaydet",
        "btn_clear_build": "🗑️ Temizle",
        "btn_fps_check": "🎮 FPS & Darboğaz",
        "btn_add_to_build": "✅ Sisteme Ekle",
        "btn_in_build": "✔️ Sistemde Seçili",
        "btn_fav": "❤️ Favorilere Ekle",
        "btn_unfav": "💔 Favorilerden Çıkar",
        "added_toast": "✅ {name} eklendi!",
        "cleared_toast": "🗑️ Sistem temizlendi!",
        "saved_prompt": "💾 Sisteminize bir isim verin:",
        "saved_success": "✅ <b>{name}</b> kaydedildi!",
        "profile_title": (
            "👤 <b>Kullanıcı Profili</b>\n\n"
            "🆔 ID: <code>{user_id}</code>\n"
            "👤 İsim: <b>{name}</b>\n"
            "🌐 Dil: <b>{lang}</b>\n"
            "💱 Para Birimi: <b>{currency}</b>\n"
            "💾 Kayıtlı Sistemler: <b>{saved_count}</b>\n"
            "❤️ Favoriler: <b>{fav_count}</b>"
        ),
        "btn_my_builds": "💾 Kayıtlı Sistemlerim",
        "btn_my_favs": "❤️ Favorilerim",
        "settings_title": "⚙️ <b>Ayarlar</b>\n\nDil ve para birimini seçin:",
        "btn_change_lang": "🌐 Dil Değiştir ({lang})",
        "btn_change_curr": "💱 Para Birimi ({curr})",
        "choose_lang": "🌐 <b>Dil Seçin</b> (15 dil):",
        "choose_curr": "💱 <b>Para Birimi Seçin</b> (8 birim):",
        "lang_updated": "✅ Dil güncellendi: {lang}",
        "curr_updated": "✅ Para birimi güncellendi: {curr}",
        "presets_title": "⚡ <b>Hazır PC Sistemleri</b>\n\nTek tıkla yükleyin:",
        "btn_load_preset": "📥 Sisteme Yükle",
        "preset_loaded": "✅ Hazır sistem yüklendi!",
        "budget_prompt": "🎯 <b>Bütçeye Göre Akıllı Seçim</b>\n\nBütçenizi yazın ({currency}):",
        "search_prompt": "🔍 <b>Parça Arama</b>\n\nParça adı veya marka yazın:",
        "no_results": "❌ Sonuç bulunamadı.",
        "cat_cpu": "İşlemci (CPU)",
        "cat_motherboard": "Anakart (Motherboard)",
        "cat_ram": "Bellek (RAM)",
        "cat_gpu": "Ekran Kartı (GPU)",
        "cat_storage": "Depolama (SSD)",
        "cat_psu": "Güç Kaynağı (PSU)",
        "cat_case": "Kasa (Case)",
        "cat_cooler": "Soğutucu (Cooler)",
        "cat_monitor": "Monitör",
    },
}

# Add concise localized overrides for the remaining 11 languages (falling back to English for secondary keys)
_EXTRA_LANGS = {
    "kk": {
        "welcome": "🖥️ <b>PC Builder Bot</b>-қа қош келдіңіз, {name}!\n\nАрмандаған компьютеріңізді жинаңыз ({currency}).",
        "btn_builder": "🛠️ Компьютер жинау",
        "btn_presets": "⚡ Дайын жинақтар",
        "btn_smart_budget": "🎯 Бюджет бойынша таңдау",
        "btn_search": "🔍 Іздеу",
        "btn_profile": "👤 Профиль",
        "btn_settings": "⚙️ Баптаулар",
        "btn_back": "⬅️ Артқа",
        "btn_main_menu": "🏠 Басты мәзір",
    },
    "ky": {
        "welcome": "🖥️ <b>PC Builder Bot</b>-ко кош келиңиз, {name}!\n\nКыялыңыздагы компьютерди чогултуңуз ({currency}).",
        "btn_builder": "🛠️ Компьютер чогултуу",
        "btn_presets": "⚡ Даяр топтомдор",
        "btn_smart_budget": "🎯 Бюджет боюнча тандоо",
        "btn_search": "🔍 Издөө",
        "btn_profile": "👤 Профиль",
        "btn_settings": "⚙️ Орнотуулар",
        "btn_back": "⬅️ Артка",
        "btn_main_menu": "🏠 Башкы меню",
    },
    "tg": {
        "welcome": "🖥️ Хуш омадед ба <b>PC Builder Bot</b>, {name}!\n\nКомпютери орзуи худро ҷамъ кунед ({currency}).",
        "btn_builder": "🛠️ Ҷамъоварии компютер",
        "btn_presets": "⚡ Маҷмӯаҳои тайёр",
        "btn_smart_budget": "🎯 Интихоб аз рӯи буҷа",
        "btn_search": "🔍 Ҷустуҷӯ",
        "btn_profile": "👤 Профил",
        "btn_settings": "⚙️ Танзимот",
        "btn_back": "⬅️ Бозгашт",
        "btn_main_menu": "🏠 Менюи асосӣ",
    },
    "de": {
        "welcome": "🖥️ Willkommen beim <b>PC Builder Bot</b>, {name}!\n\nStelle deinen Traum-PC zusammen ({currency}).",
        "btn_builder": "🛠️ PC zusammenstellen",
        "btn_presets": "⚡ Fertig-PCs",
        "btn_smart_budget": "🎯 Budget-Berater",
        "btn_search": "🔍 Suchen",
        "btn_profile": "👤 Profil",
        "btn_settings": "⚙️ Einstellungen",
        "btn_back": "⬅️ Zurück",
        "btn_main_menu": "🏠 Hauptmenü",
    },
    "fr": {
        "welcome": "🖥️ Bienvenue sur <b>PC Builder Bot</b>, {name} !\n\nConfigurez votre PC de rêve ({currency}).",
        "btn_builder": "🛠️ Configurer un PC",
        "btn_presets": "⚡ Configs prêtes",
        "btn_smart_budget": "🎯 Choix par budget",
        "btn_search": "🔍 Rechercher",
        "btn_profile": "👤 Profil",
        "btn_settings": "⚙️ Paramètres",
        "btn_back": "⬅️ Retour",
        "btn_main_menu": "🏠 Menu principal",
    },
    "es": {
        "welcome": "🖥️ ¡Bienvenido a <b>PC Builder Bot</b>, {name}!\n\nArma la PC de tus sueños ({currency}).",
        "btn_builder": "🛠️ Armar PC",
        "btn_presets": "⚡ PCs Armadas",
        "btn_smart_budget": "🎯 Elegir por presupuesto",
        "btn_search": "🔍 Buscar",
        "btn_profile": "👤 Perfil",
        "btn_settings": "⚙️ Ajustes",
        "btn_back": "⬅️ Atrás",
        "btn_main_menu": "🏠 Menú principal",
    },
    "ar": {
        "welcome": "🖥️ أهلاً بك في <b>PC Builder Bot</b> يا {name}!\n\nقم بتجميع كمبيوتر أحلامك ({currency}).",
        "btn_builder": "🛠️ تجميع كمبيوتر",
        "btn_presets": "⚡ تجميعات جاهزة",
        "btn_smart_budget": "🎯 اختيار حسب الميزانية",
        "btn_search": "🔍 بحث",
        "btn_profile": "👤 الملف الشخصي",
        "btn_settings": "⚙️ الإعدادات",
        "btn_back": "⬅️ رجوع",
        "btn_main_menu": "🏠 القائمة الرئيسية",
    },
    "zh": {
        "welcome": "🖥️ 欢迎使用 <b>PC Builder Bot</b>，{name}！\n\n打造您的梦想电脑 ({currency})。",
        "btn_builder": "🛠️ 组装电脑",
        "btn_presets": "⚡ 推荐配置",
        "btn_smart_budget": "🎯 按预算推荐",
        "btn_search": "🔍 搜索配件",
        "btn_profile": "👤 个人资料",
        "btn_settings": "⚙️ 设置",
        "btn_back": "⬅️ 返回",
        "btn_main_menu": "🏠 主菜单",
    },
    "ja": {
        "welcome": "🖥️ <b>PC Builder Bot</b>へようこそ、{name}さん！\n\n理想のPCを組み立てましょう ({currency})。",
        "btn_builder": "🛠️ PCを組み立てる",
        "btn_presets": "⚡ おすすめ構成",
        "btn_smart_budget": "🎯 予算別おすすめ",
        "btn_search": "🔍 パーツ検索",
        "btn_profile": "👤 プロフィール",
        "btn_settings": "⚙️ 設定",
        "btn_back": "⬅️ 戻る",
        "btn_main_menu": "🏠 メインメニュー",
    },
    "ko": {
        "welcome": "🖥️ <b>PC Builder Bot</b>에 오신 것을 환영합니다, {name}님!\n\n나만의 PC를 조립해보세요 ({currency}).",
        "btn_builder": "🛠️ PC 조립하기",
        "btn_presets": "⚡ 추천 견적",
        "btn_smart_budget": "🎯 예산별 추천",
        "btn_search": "🔍 부품 검색",
        "btn_profile": "👤 프로필",
        "btn_settings": "⚙️ 설정",
        "btn_back": "⬅️ 뒤로",
        "btn_main_menu": "🏠 메인 메뉴",
    },
}

for code, data in _EXTRA_LANGS.items():
    STRINGS[code] = data


def t(lang: str, key: str, **kwargs) -> str:
    """Translate key for lang, falling back to 'en' then 'uz'."""
    text = STRINGS.get(lang, {}).get(key)
    if text is None:
        text = STRINGS["en"].get(key) or STRINGS["uz"].get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
    return text
