const tg = window.Telegram?.WebApp;
if (tg) {
  tg.ready();
  tg.expand();
  tg.setHeaderColor('#160c2c');
  tg.setBackgroundColor('#0c0618');
}

const I18N = {
  uz: { total_price: "Umumiy narx", smart_budget: "Byudjet", save: "Saqlash", receipt: "Chek", presets_title: "⚡ Tayyor Yig'malar", choose_curr: "💱 Valyuta (8 ta)", choose_lang: "🌐 Til (15 ta)", my_builds: "💾 Saqlangan yig'malar", my_favs: "❤️ Sevimli jihozlar", nav_builder: "Yig'ish", nav_presets: "Tayyor", nav_catalog: "Katalog", nav_profile: "Profil", compat_ok: "✅ Barcha qismlar mos!", select_part: "Tanlash", add_build: "✅ Yig'maga qo'shish", in_build: "✔️ Yig'mada tanlangan", load: "📥 Yuklash" },
  uz_cyrl: { total_price: "Умумий нарх", smart_budget: "Бюджет", save: "Сақлаш", receipt: "Чек", presets_title: "⚡ Тайёр Йиғмалар", choose_curr: "💱 Валюта (8 та)", choose_lang: "🌐 Тил (15 та)", my_builds: "💾 Сақланган йиғмалар", my_favs: "❤️ Севимли жиҳозлар", nav_builder: "Йиғиш", nav_presets: "Тайёр", nav_catalog: "Каталог", nav_profile: "Профил", compat_ok: "✅ Барча қисмлар мос!", select_part: "Танлаш", add_build: "✅ Йиғмага қўшиш", in_build: "✔️ Танланган", load: "📥 Юклаш" },
  ru: { total_price: "Общая стоимость", smart_budget: "Бюджет", save: "Сохранить", receipt: "Чек", presets_title: "⚡ Готовые сборки", choose_curr: "💱 Валюта (8)", choose_lang: "🌐 Язык (15)", my_builds: "💾 Мои сборки", my_favs: "❤️ Избранное", nav_builder: "Сборка", nav_presets: "Готовые", nav_catalog: "Каталог", nav_profile: "Профиль", compat_ok: "✅ Все детали совместимы!", select_part: "Выбрать", add_build: "✅ Добавить в сборку", in_build: "✔️ Выбрано", load: "📥 Загрузить" },
  en: { total_price: "Total Price", smart_budget: "Budget", save: "Save", receipt: "Receipt", presets_title: "⚡ Ready Builds", choose_curr: "💱 Currency (8)", choose_lang: "🌐 Language (15)", my_builds: "💾 Saved Builds", my_favs: "❤️ Favorites", nav_builder: "Builder", nav_presets: "Presets", nav_catalog: "Catalog", nav_profile: "Profile", compat_ok: "✅ All parts compatible!", select_part: "Select", add_build: "✅ Add to Build", in_build: "✔️ Selected", load: "📥 Load" },
  tr: { total_price: "Toplam Fiyat", smart_budget: "Bütçe", save: "Kaydet", receipt: "Fiş", presets_title: "⚡ Hazır Sistemler", choose_curr: "💱 Para Birimi", choose_lang: "🌐 Dil (15)", my_builds: "💾 Kayıtlı Sistemler", my_favs: "❤️ Favoriler", nav_builder: "Topla", nav_presets: "Hazır", nav_catalog: "Katalog", nav_profile: "Profil", compat_ok: "✅ Tüm parçalar uyumlu!", select_part: "Seç", add_build: "✅ Sisteme Ekle", in_build: "✔️ Seçili", load: "📥 Yükle" },
  kk: { total_price: "Жалпы бағасы", smart_budget: "Бюджет", save: "Сақтау", receipt: "Чек", presets_title: "⚡ Дайын жинақтар", choose_curr: "💱 Валюта", choose_lang: "🌐 Тіл (15)", my_builds: "💾 Сақталғандар", my_favs: "❤️ Таңдаулылар", nav_builder: "Жинау", nav_presets: "Дайын", nav_catalog: "Каталог", nav_profile: "Профиль", compat_ok: "✅ Барлығы үйлесімді!", select_part: "Таңдау", add_build: "✅ Қосу", in_build: "✔️ Таңдалған", load: "📥 Жүктеу" },
  ky: { total_price: "Жалпы баасы", smart_budget: "Бюджет", save: "Сактоо", receipt: "Чек", presets_title: "⚡ Даяр топтомдор", choose_curr: "💱 Валюта", choose_lang: "🌐 Тил (15)", my_builds: "💾 Сакталгандар", my_favs: "❤️ Сүйүктүүлөр", nav_builder: "Чогултуу", nav_presets: "Даяр", nav_catalog: "Каталог", nav_profile: "Профиль", compat_ok: "✅ Баары шайкеш!", select_part: "Тандоо", add_build: "✅ Кошуу", in_build: "✔️ Тандалган", load: "📥 Жүктөө" },
  tg: { total_price: "Нархи умумӣ", smart_budget: "Буҷа", save: "Захира", receipt: "Чек", presets_title: "⚡ Маҷмӯаҳои тайёр", choose_curr: "💱 Асъор", choose_lang: "🌐 Забон (15)", my_builds: "💾 Захирашуда", my_favs: "❤️ Дӯстдошта", nav_builder: "Ҷамъоварӣ", nav_presets: "Тайёр", nav_catalog: "Каталог", nav_profile: "Профил", compat_ok: "✅ Ҳама қисмҳо мувофиқанд!", select_part: "Интихоб", add_build: "✅ Илова кардан", in_build: "✔️ Интихоб шуд", load: "📥 Боргирӣ" },
  de: { total_price: "Gesamtpreis", smart_budget: "Budget", save: "Speichern", receipt: "Beleg", presets_title: "⚡ Fertig-PCs", choose_curr: "💱 Währung", choose_lang: "🌐 Sprache (15)", my_builds: "💾 Gespeichert", my_favs: "❤️ Favoriten", nav_builder: "Konfigurator", nav_presets: "Fertig", nav_catalog: "Katalog", nav_profile: "Profil", compat_ok: "✅ Alles kompatibel!", select_part: "Wählen", add_build: "✅ Hinzufügen", in_build: "✔️ Gewählt", load: "📥 Laden" },
  fr: { total_price: "Prix total", smart_budget: "Budget", save: "Sauver", receipt: "Reçu", presets_title: "⚡ Configs prêtes", choose_curr: "💱 Devise", choose_lang: "🌐 Langue (15)", my_builds: "💾 Sauvegardes", my_favs: "❤️ Favoris", nav_builder: "PC", nav_presets: "Prêts", nav_catalog: "Catalogue", nav_profile: "Profil", compat_ok: "✅ 100% compatible !", select_part: "Choisir", add_build: "✅ Ajouter", in_build: "✔️ Sélectionné", load: "📥 Charger" },
  es: { total_price: "Precio total", smart_budget: "Presupuesto", save: "Guardar", receipt: "Recibo", presets_title: "⚡ PCs Armadas", choose_curr: "💱 Moneda", choose_lang: "🌐 Idioma (15)", my_builds: "💾 Guardadas", my_favs: "❤️ Favoritos", nav_builder: "Armar", nav_presets: "Listas", nav_catalog: "Catálogo", nav_profile: "Perfil", compat_ok: "✅ ¡Todo compatible!", select_part: "Elegir", add_build: "✅ Añadir", in_build: "✔️ Elegido", load: "📥 Cargar" },
  ar: { total_price: "السعر الإجمالي", smart_budget: "الميزانية", save: "حفظ", receipt: "إيصال", presets_title: "⚡ تجميعات جاهزة", choose_curr: "💱 العملة", choose_lang: "🌐 اللغة (15)", my_builds: "💾 المحفوظة", my_favs: "❤️ المفضلة", nav_builder: "تجميع", nav_presets: "جاهزة", nav_catalog: "الكتالوج", nav_profile: "الملف", compat_ok: "✅ جميع القطع متوافقة!", select_part: "اختر", add_build: "✅ إضافة", in_build: "✔️ محدد", load: "📥 تحميل" },
  zh: { total_price: "总价", smart_budget: "预算", save: "保存", receipt: "清单", presets_title: "⚡ 推荐配置", choose_curr: "💱 货币", choose_lang: "🌐 语言 (15)", my_builds: "💾 已保存", my_favs: "❤️ 收藏", nav_builder: "装机", nav_presets: "推荐", nav_catalog: "目录", nav_profile: "我的", compat_ok: "✅ 全部兼容！", select_part: "选择", add_build: "✅ 加入配置", in_build: "✔️ 已选", load: "📥 加载" },
  ja: { total_price: "合計金額", smart_budget: "予算", save: "保存", receipt: "レシート", presets_title: "⚡ おすすめ構成", choose_curr: "💱 通貨", choose_lang: "🌐 言語 (15)", my_builds: "💾 保存済み", my_favs: "❤️ お気に入り", nav_builder: "構成", nav_presets: "おすすめ", nav_catalog: "カタログ", nav_profile: "設定", compat_ok: "✅ 互換性OK！", select_part: "選択", add_build: "✅ 追加する", in_build: "✔️ 選択中", load: "📥 読込" },
  ko: { total_price: "총 가격", smart_budget: "예산", save: "저장", receipt: "영수증", presets_title: "⚡ 추천 견적", choose_curr: "💱 통화", choose_lang: "🌐 언어 (15)", my_builds: "💾 저장됨", my_favs: "❤️ 즐겨찾기", nav_builder: "조립", nav_presets: "추천", nav_catalog: "카탈로그", nav_profile: "프로필", compat_ok: "✅ 호환성 100%!", select_part: "선택", add_build: "✅ 추가", in_build: "✔️ 선택됨", load: "📥 불러오기" },
};

let state = {
  bot: { name: "PC Builder Bot", username: "PC_yasash_bot" },
  user: { user_id: 0, full_name: "Guest", language: "uz", currency: "USD" },
  build: {},
  saved_builds: [],
  favorites: [],
  components: [],
  compMap: {},
  categories: [],
  presets: [],
  languages: {},
  currencies: {},
  catalogFilter: "all",
};

function haptic(type = "light") {
  try { tg?.HapticFeedback?.impactOccurred(type); } catch (e) {}
}

function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 2200);
}

function txt(key) {
  const lang = state.user.language || "uz";
  return (I18N[lang] && I18N[lang][key]) || I18N.en[key] || key;
}

function formatPrice(usd) {
  const code = state.user.currency || "USD";
  const cur = state.currencies[code] || { symbol: "$", rate: 1, decimals: 2 };
  const val = usd * cur.rate;
  const num = cur.decimals === 0
    ? Math.round(val).toLocaleString("en-US").replace(/,/g, " ")
    : val.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }).replace(/,/g, " ");
  return ["USD", "EUR", "GBP"].includes(code) ? `${cur.symbol}${num}` : `${num} ${cur.symbol}`;
}

function analyzeBuild(buildObj) {
  let totalUsd = 0, totalTdp = 0;
  const parts = {};
  for (const [cat, cid] of Object.entries(buildObj)) {
    const c = state.compMap[cid];
    if (c) {
      parts[cat] = c;
      totalUsd += c.price_usd;
      totalTdp += c.tdp || 0;
    }
  }
  const issues = [];
  const { cpu, motherboard: mb, ram, gpu, psu, case: pcCase } = parts;
  if (cpu && mb && cpu.socket !== mb.socket) issues.push(`CPU (${cpu.socket}) ≠ MB (${mb.socket})`);
  if (mb && ram && mb.ram_type !== ram.ram_type) issues.push(`MB (${mb.ram_type}) ≠ RAM (${ram.ram_type})`);
  if (psu && totalTdp > 0 && psu.wattage < totalTdp + 80) issues.push(`PSU ${psu.wattage}W < ${totalTdp + 120}W`);
  if (pcCase && mb && pcCase.form_factor === "mATX" && mb.form_factor === "ATX") issues.push("Case mATX < MB ATX");

  let fps = null;
  if (cpu && gpu) {
    const bn = Math.min(45, Math.round(Math.abs(cpu.score - gpu.score) * 0.45));
    const comb = gpu.score * 0.72 + cpu.score * 0.28;
    fps = {
      cs2: Math.round(comb * 4.2),
      val: Math.round(comb * 4.8),
      gta: Math.round(comb * 1.65),
      cp: Math.round(comb * 0.95),
      bn,
    };
  }
  return { totalUsd, totalTdp, issues, fps, parts };
}

async function postApi(url, body) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return res.json();
}

async function initApp() {
  const tgUser = tg?.initDataUnsafe?.user;
  const uid = tgUser?.id || 0;
  const name = tgUser ? `${tgUser.first_name || ""} ${tgUser.last_name || ""}`.trim() : "Guest";
  const username = tgUser?.username || "";

  const res = await fetch(`/api/init?user_id=${uid}&name=${encodeURIComponent(name)}&username=${encodeURIComponent(username)}`);
  const data = await res.json();
  Object.assign(state, data);
  state.compMap = Object.fromEntries(data.components.map(c => [c.id, c]));

  document.getElementById("hdr-username").textContent = (state.user.full_name || "USER").toUpperCase();
  document.getElementById("bot-brand-title").textContent = `⚡ ${state.bot.name}`;
  document.getElementById("bot-watermark").textContent = `@${state.bot.username}`;
  document.getElementById("prof-name").textContent = state.user.full_name;
  document.getElementById("prof-id").textContent = `ID: ${state.user.user_id || "Web Preview"}`;
  document.getElementById("prof-avatar").textContent = (state.user.full_name || "U")[0].toUpperCase();

  applyI18n();
  renderAll();
}

function applyI18n() {
  document.querySelectorAll("[data-i18n]").forEach(el => {
    el.textContent = txt(el.dataset.i18n);
  });
  const flag = state.languages[state.user.language]?.flag || "🌐";
  document.getElementById("btn-quick-curr").textContent = `${flag} ${state.user.currency}`;
}

function renderAll() {
  renderBuilder();
  renderPresets();
  renderCatalogFilters();
  renderCatalog();
  renderBudgetTab();
  renderProfile();
}

function renderBuilder() {
  const analysis = analyzeBuild(state.build);
  document.getElementById("builder-total").textContent = formatPrice(analysis.totalUsd);
  document.getElementById("builder-tdp").textContent = `${analysis.totalTdp}W`;

  const banner = document.getElementById("compat-banner");
  if (analysis.issues.length > 0) {
    banner.className = "compat-pill warn";
    banner.textContent = "⚠️ " + analysis.issues.join(" • ");
  } else {
    banner.className = "compat-pill ok";
    banner.textContent = txt("compat_ok");
  }

  const fpsStrip = document.getElementById("fps-strip");
  if (analysis.fps) {
    fpsStrip.style.display = "grid";
    document.getElementById("fps-cs2").textContent = analysis.fps.cs2;
    document.getElementById("fps-val").textContent = analysis.fps.val;
    document.getElementById("fps-gta").textContent = analysis.fps.gta;
    document.getElementById("fps-cp").textContent = analysis.fps.cp;
    document.getElementById("fps-bn").textContent = `${analysis.fps.bn}%`;
  } else {
    fpsStrip.style.display = "none";
  }

  document.getElementById("builder-slots").innerHTML = state.categories.map(cat => {
    const cid = state.build[cat.id];
    const comp = cid ? state.compMap[cid] : null;
    if (comp) {
      return `
        <div class="slot-card filled" onclick="openCategoryPicker('${cat.id}')">
          <img class="slot-thumb" src="/images/${comp.id}.png" alt="${comp.name}" />
          <div class="slot-info">
            <div class="slot-cat">${cat.emoji} ${cat.id.toUpperCase()}</div>
            <div class="slot-name">${comp.name}</div>
          </div>
          <div class="slot-price">${formatPrice(comp.price_usd)}</div>
        </div>
      `;
    }
    return `
      <div class="slot-card" onclick="openCategoryPicker('${cat.id}')">
        <div class="slot-thumb">${cat.emoji}</div>
        <div class="slot-info">
          <div class="slot-cat">${cat.id.toUpperCase()}${cat.required ? " *" : ""}</div>
          <div class="slot-empty">+ ${txt("select_part")}</div>
        </div>
      </div>
    `;
  }).join("");
}

function renderBudgetTab() {
  const tiers = [500, 800, 1200, 2000, 3500];
  document.getElementById("budget-tiers-grid").innerHTML = tiers.map(usd => `
    <button class="set-chip" onclick="applyBudget(${usd})">💵 ${formatPrice(usd)}</button>
  `).join("");
}

function openCategoryPicker(catId) {
  haptic();
  const items = state.components.filter(c => c.category === catId);
  const selectedId = state.build[catId];
  document.getElementById("modal-body").innerHTML = `
    <h3 style="margin-bottom:12px;">${catId.toUpperCase()} (${items.length})</h3>
    <div class="catalog-grid">
      ${items.map(c => `
        <div class="comp-card" style="${c.id === selectedId ? 'border-color:var(--gold);' : ''}" onclick="openComponentDetail('${c.id}')">
          <img src="/images/${c.id}.png" alt="${c.name}" />
          <div class="comp-body">
            <div>
              <div class="comp-brand">${c.brand} ${c.id === selectedId ? '✅' : ''}</div>
              <div class="comp-name">${c.name}</div>
            </div>
            <div class="comp-price">${formatPrice(c.price_usd)}</div>
          </div>
        </div>
      `).join("")}
    </div>
  `;
  document.getElementById("modal-overlay").classList.add("open");
}

function openComponentDetail(compId) {
  haptic();
  const c = state.compMap[compId];
  if (!c) return;
  const isSel = state.build[c.category] === c.id;
  const isFav = state.favorites.includes(c.id);
  const specsHtml = Object.entries(c.specs || {}).map(([k, v]) => `
    <div class="spec-row"><span>${k}</span><b>${v}</b></div>
  `).join("");

  document.getElementById("modal-body").innerHTML = `
    <img class="detail-img" src="/images/${c.id}.png" alt="${c.name}" />
    <div class="comp-brand">${c.brand} • ${c.category.toUpperCase()}</div>
    <h3 style="margin:4px 0 6px;">${c.name}</h3>
    <div class="hero-price" style="font-size:22px;margin-bottom:12px;">${formatPrice(c.price_usd)}</div>
    ${specsHtml}
    <button class="btn-full primary" onclick="selectComponent('${c.category}', '${c.id}')">
      ${isSel ? txt("in_build") : txt("add_build")}
    </button>
    <button class="btn-full secondary" onclick="toggleFav('${c.id}')">
      ${isFav ? "💔 Remove Favorite" : "❤️ Add to Favorites"}
    </button>
  `;
  document.getElementById("modal-overlay").classList.add("open");
}

async function selectComponent(category, componentId) {
  haptic("medium");
  state.build[category] = componentId;
  await postApi("/api/build/select", { user_id: state.user.user_id, category, component_id: componentId });
  closeModal();
  renderBuilder();
  openTab("builder");
  showToast(`✅ ${state.compMap[componentId].name}`);
}

async function toggleFav(compId) {
  haptic();
  const res = await postApi("/api/fav/toggle", { user_id: state.user.user_id, component_id: compId });
  if (state.favorites.includes(compId)) {
    state.favorites = state.favorites.filter(id => id !== compId);
  } else {
    state.favorites.push(compId);
  }
  openComponentDetail(compId);
  renderProfile();
  showToast(res.is_fav ? "❤️ Saved to favorites" : "💔 Removed");
}

async function clearBuild() {
  haptic("medium");
  state.build = {};
  await postApi("/api/build/clear", { user_id: state.user.user_id });
  renderBuilder();
  showToast("🗑️ Cleared");
}

function openBudgetModal() {
  openTab("budget");
}

async function applyBudget(targetUsd) {
  haptic("medium");
  let best = state.presets[0], bestDiff = 1e9;
  for (const p of state.presets) {
    const total = Object.values(p.components).reduce((s, cid) => s + (state.compMap[cid]?.price_usd || 0), 0);
    if (Math.abs(total - targetUsd) < bestDiff) {
      bestDiff = Math.abs(total - targetUsd);
      best = p;
    }
  }
  state.build = { ...best.components };
  await postApi("/api/build/load", { user_id: state.user.user_id, components: state.build });
  renderBuilder();
  openTab("builder");
  showToast(`🎯 ${best.name} loaded!`);
}

function openSaveModal() {
  haptic();
  if (Object.keys(state.build).length === 0) return showToast("⚠️ Build is empty!");
  document.getElementById("modal-body").innerHTML = `
    <h3 style="margin-bottom:10px;">💾 Save Build</h3>
    <div class="search-box">
      <input id="save-name-input" type="text" placeholder="My Gaming PC..." />
    </div>
    <button class="btn-full primary" onclick="confirmSaveBuild()">💾 ${txt("save")}</button>
  `;
  document.getElementById("modal-overlay").classList.add("open");
}

async function confirmSaveBuild() {
  const name = (document.getElementById("save-name-input").value || "").trim() || "My PC Build";
  const analysis = analyzeBuild(state.build);
  const res = await postApi("/api/build/save", {
    user_id: state.user.user_id,
    name,
    components: state.build,
    total_usd: analysis.totalUsd,
  });
  if (res.saved_builds) state.saved_builds = res.saved_builds;
  closeModal();
  renderProfile();
  showToast(`✅ ${name} saved!`);
}

async function sendReceipt() {
  haptic("medium");
  if (Object.keys(state.build).length === 0) return showToast("⚠️ Build is empty!");
  const res = await postApi("/api/build/send_receipt", { user_id: state.user.user_id });
  if (res.ok) showToast("🧾 Receipt sent to your Telegram chat!");
  else showToast(res.error || "Open inside Telegram to receive PNG");
}

function renderPresets() {
  document.getElementById("presets-list").innerHTML = state.presets.map(p => {
    const total = Object.values(p.components).reduce((s, cid) => s + (state.compMap[cid]?.price_usd || 0), 0);
    const cpu = state.compMap[p.components.cpu]?.name || "";
    const gpu = state.compMap[p.components.gpu]?.name || "";
    return `
      <div class="preset-card">
        <div class="preset-head">
          <div class="preset-title">${p.emoji} ${p.name}</div>
          <span class="preset-tag">${p.tag}</span>
        </div>
        <div class="preset-parts">🧠 ${cpu}<br/>🎮 ${gpu}</div>
        <div class="preset-foot">
          <div class="comp-price" style="font-size:16px;">${formatPrice(total)}</div>
          <button class="btn-gold" onclick="loadPreset('${p.id}')">${txt("load")}</button>
        </div>
      </div>
    `;
  }).join("");
}

async function loadPreset(pid) {
  haptic("medium");
  const p = state.presets.find(x => x.id === pid);
  if (!p) return;
  state.build = { ...p.components };
  await postApi("/api/build/load", { user_id: state.user.user_id, components: state.build });
  renderBuilder();
  openTab("builder");
  showToast(`✅ ${p.name}`);
}

function renderCatalogFilters() {
  const filters = [{ id: "all", emoji: "🔥", label: "All" }, ...state.categories.map(c => ({ id: c.id, emoji: c.emoji, label: c.id.toUpperCase() }))];
  document.getElementById("catalog-filters").innerHTML = filters.map(f => `
    <button class="filter-chip ${state.catalogFilter === f.id ? 'active' : ''}" onclick="setCatalogFilter('${f.id}')">${f.emoji} ${f.label}</button>
  `).join("");
}

function setCatalogFilter(fid) {
  haptic();
  state.catalogFilter = fid;
  renderCatalogFilters();
  renderCatalog();
}

function renderCatalog() {
  const q = (document.getElementById("catalog-search").value || "").toLowerCase().trim();
  const list = state.components.filter(c => {
    const matchCat = state.catalogFilter === "all" || c.category === state.catalogFilter;
    const matchQ = !q || c.name.toLowerCase().includes(q) || c.brand.toLowerCase().includes(q);
    return matchCat && matchQ;
  });

  document.getElementById("catalog-grid").innerHTML = list.map(c => `
    <div class="comp-card" onclick="openComponentDetail('${c.id}')">
      <img src="/images/${c.id}.png" alt="${c.name}" />
      <div class="comp-body">
        <div>
          <div class="comp-brand">${c.brand}</div>
          <div class="comp-name">${c.name}</div>
        </div>
        <div class="comp-price">${formatPrice(c.price_usd)}</div>
      </div>
    </div>
  `).join("");
}

function renderProfile() {
  document.getElementById("currency-grid").innerHTML = Object.entries(state.currencies).map(([code, cur]) => `
    <button class="set-chip ${state.user.currency === code ? 'active' : ''}" onclick="changeCurrency('${code}')">
      ${cur.flag} ${code} (${cur.symbol})
    </button>
  `).join("");

  document.getElementById("language-grid").innerHTML = Object.entries(state.languages).map(([code, l]) => `
    <button class="set-chip ${state.user.language === code ? 'active' : ''}" onclick="changeLanguage('${code}')">
      ${l.flag} ${l.name}
    </button>
  `).join("");

  const savedEl = document.getElementById("saved-builds-list");
  if (!state.saved_builds.length) {
    savedEl.innerHTML = `<div style="font-size:13px;color:var(--muted);">—</div>`;
  } else {
    savedEl.innerHTML = state.saved_builds.map(b => `
      <div class="saved-row">
        <div>
          <div style="font-weight:700;font-size:14px;">🖥️ ${b.name}</div>
          <div class="comp-price">${formatPrice(b.total_usd)}</div>
        </div>
        <div style="display:flex;gap:6px;">
          <button class="btn-gold" onclick="loadSaved(${b.id})">📥</button>
          <button class="btn-danger" onclick="deleteSaved(${b.id})">🗑️</button>
        </div>
      </div>
    `).join("");
  }

  const favEl = document.getElementById("favorites-list");
  const favComps = state.favorites.map(id => state.compMap[id]).filter(Boolean);
  favEl.innerHTML = favComps.length ? favComps.map(c => `
    <div class="comp-card" onclick="openComponentDetail('${c.id}')">
      <img src="/images/${c.id}.png" alt="${c.name}" />
      <div class="comp-body">
        <div class="comp-name">${c.name}</div>
        <div class="comp-price">${formatPrice(c.price_usd)}</div>
      </div>
    </div>
  `).join("") : `<div style="font-size:13px;color:var(--muted);">—</div>`;
}

async function changeCurrency(curr) {
  haptic();
  state.user.currency = curr;
  await postApi("/api/settings", { user_id: state.user.user_id, currency: curr });
  applyI18n();
  renderAll();
  showToast(`💱 ${curr}`);
}

async function changeLanguage(lang) {
  haptic();
  state.user.language = lang;
  await postApi("/api/settings", { user_id: state.user.user_id, language: lang });
  applyI18n();
  renderAll();
  showToast(`🌐 ${state.languages[lang].name}`);
}

async function loadSaved(id) {
  const b = state.saved_builds.find(x => x.id === id);
  if (!b) return;
  state.build = { ...b.components };
  await postApi("/api/build/load", { user_id: state.user.user_id, components: state.build });
  renderBuilder();
  openTab("builder");
  showToast(`✅ ${b.name}`);
}

async function deleteSaved(id) {
  haptic();
  const res = await postApi("/api/build/delete", { user_id: state.user.user_id, build_id: id });
  state.saved_builds = res.saved_builds || [];
  renderProfile();
}

function openTab(tabName) {
  haptic();
  document.querySelectorAll(".tab-view").forEach(v => v.classList.remove("active"));
  document.getElementById(`tab-${tabName}`).classList.add("active");
  document.querySelectorAll(".nav-item, .nav-orb").forEach(n => {
    n.classList.toggle("active", n.dataset.tab === tabName);
  });
  document.getElementById("seg-builder").classList.toggle("active", tabName === "builder");
  document.getElementById("seg-presets").classList.toggle("active", tabName === "presets");
}

function closeModal(e) {
  if (!e || e.target.id === "modal-overlay") {
    document.getElementById("modal-overlay").classList.remove("open");
  }
}

initApp();
