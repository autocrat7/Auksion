// AvtoZor Auksion - Frontend Application Logic (Abozor Style)
// Authors: Valiyev Jahongir, Xaitqulov Baxtiyor

let currentBrandFilter = 'all';
let currentFuelFilter = 'all';
let currentTransFilter = 'all';
let currentStatusFilter = 'all';
let searchQuery = '';
let carsData = [];
let countdownInterval = null;

// Auth State
let currentUser = null;
let authToken = localStorage.getItem('avtozor_token') || null;

const USD_TO_UZS = 12800; // 1 USD in Uzbek So'm approx

// ===================== AUTH INITIALIZATION =====================

function initUserAuth() {
  if (!authToken) {
    updateAuthUI(null);
    return;
  }

  fetch('/api/auth/me', {
    headers: { 'Authorization': `Bearer ${authToken}` }
  })
  .then(res => {
    if (!res.ok) throw new Error('Session expired');
    return res.json();
  })
  .then(user => {
    currentUser = user;
    localStorage.setItem('avtozor_user', JSON.stringify(user));
    updateAuthUI(user);
  })
  .catch(() => {
    logoutUser(false);
  });
}

function updateAuthUI(user) {
  const guestDiv = document.getElementById('guestAuthActions');
  const userDiv = document.getElementById('userAuthActions');
  const nameEl = document.getElementById('headerUserName');
  const balEl = document.getElementById('headerUserBalance');
  const adminPill = document.getElementById('headerAdminPill');

  if (user) {
    if (guestDiv) guestDiv.classList.add('hidden');
    if (userDiv) userDiv.classList.remove('hidden');
    if (nameEl) nameEl.textContent = `${user.first_name} ${user.last_name}`;
    if (balEl) balEl.textContent = `$${user.balance_usd ? user.balance_usd.toLocaleString() : '50,000'}`;
    if (adminPill) {
      if (user.is_admin) {
        adminPill.classList.remove('hidden');
      } else {
        adminPill.classList.add('hidden');
      }
    }
  } else {
    if (guestDiv) guestDiv.classList.remove('hidden');
    if (userDiv) userDiv.classList.add('hidden');
  }
}

function openLoginModal() {
  const errEl = document.getElementById('loginErrorMessage');
  if (errEl) errEl.classList.add('hidden');
  document.getElementById('loginModal').classList.remove('hidden');
}

function closeLoginModal() {
  document.getElementById('loginModal').classList.add('hidden');
}

function openRegisterModal() {
  const errEl = document.getElementById('regErrorMessage');
  if (errEl) errEl.classList.add('hidden');
  document.getElementById('registerModal').classList.remove('hidden');
}

function closeRegisterModal() {
  document.getElementById('registerModal').classList.add('hidden');
}

function switchToRegister() {
  closeLoginModal();
  openRegisterModal();
}

function switchToLogin() {
  closeRegisterModal();
  openLoginModal();
}

function quickFillUser(role) {
  const phoneInput = document.getElementById('loginPhoneInput');
  const passInput = document.getElementById('loginPasswordInput');
  if (role === 'admin') {
    phoneInput.value = 'admin';
    passInput.value = 'admin123';
  } else {
    phoneInput.value = '+998909876543';
    passInput.value = 'user123';
  }
}

async function handleUserLogin(e) {
  e.preventDefault();
  const phone = document.getElementById('loginPhoneInput').value.trim();
  const password = document.getElementById('loginPasswordInput').value.trim();
  const errEl = document.getElementById('loginErrorMessage');
  const btn = document.getElementById('loginSubmitBtn');

  errEl.classList.add('hidden');
  btn.disabled = true;
  btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Tekshirilmoqda...';

  try {
    const res = await fetch('/api/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ phone, password })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Kirishda xatolik yuz berdi');

    authToken = data.token;
    currentUser = data.user;
    localStorage.setItem('avtozor_token', data.token);
    localStorage.setItem('avtozor_user', JSON.stringify(data.user));
    if (data.user.is_admin) {
      localStorage.setItem('avtozor_admin_token', data.token);
    }

    updateAuthUI(data.user);
    closeLoginModal();
    showToast(`Xush kelibsiz, ${data.user.first_name}!`, 'success');
  } catch (err) {
    errEl.textContent = err.message;
    errEl.classList.remove('hidden');
  } finally {
    btn.disabled = false;
    btn.innerHTML = 'Kirish';
  }
}

async function handleUserRegister(e) {
  e.preventDefault();
  const firstName = document.getElementById('regFirstName').value.trim();
  const lastName = document.getElementById('regLastName').value.trim();
  const phone = document.getElementById('regPhone').value.trim();
  const password = document.getElementById('regPassword').value.trim();
  const errEl = document.getElementById('regErrorMessage');
  const btn = document.getElementById('regSubmitBtn');

  errEl.classList.add('hidden');
  btn.disabled = true;
  btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Yaratilmoqda...';

  try {
    const res = await fetch('/api/auth/register', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        first_name: firstName,
        last_name: lastName,
        phone: phone,
        password: password
      })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Ro\'yxatdan o\'tishda xatolik');

    authToken = data.token;
    currentUser = data.user;
    localStorage.setItem('avtozor_token', data.token);
    localStorage.setItem('avtozor_user', JSON.stringify(data.user));

    updateAuthUI(data.user);
    closeRegisterModal();
    showToast(`Tabriklaymiz! Hisob yaratildi: ${data.user.first_name}`, 'success');
  } catch (err) {
    errEl.textContent = err.message;
    errEl.classList.remove('hidden');
  } finally {
    btn.disabled = false;
    btn.innerHTML = 'Hisob Yaratish';
  }
}

function logoutUser(showNotice = true) {
  authToken = null;
  currentUser = null;
  localStorage.removeItem('avtozor_token');
  localStorage.removeItem('avtozor_user');
  localStorage.removeItem('avtozor_admin_token');
  updateAuthUI(null);
  if (showNotice) {
    showToast('Tizimdan muvaffaqiyatli chiqildi.', 'info');
  }
}

// ===================== UTILITIES & FORMATTING =====================

function formatUSD(num) {
  if (num === null || num === undefined) return '$0';
  return '$' + Math.round(Number(num)).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
}

function formatUZS(numUSD) {
  const uzs = Math.round(Number(numUSD) * USD_TO_UZS);
  if (uzs >= 1000000000) {
    return (uzs / 1000000000).toFixed(1) + ' mlrd so\'m';
  }
  return Math.round(uzs / 1000000) + ' mln so\'m';
}

function formatKm(num) {
  if (!num) return '0 km';
  return Math.round(Number(num)).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' km';
}

function formatDate(dateStr) {
  const d = new Date(dateStr);
  return d.toLocaleString('uz-UZ', { 
    month: 'short', 
    day: 'numeric', 
    hour: '2-digit', 
    minute: '2-digit' 
  });
}

function getRemainingTime(endTimeStr) {
  const end = new Date(endTimeStr).getTime();
  const now = new Date().getTime();
  const diff = end - now;

  if (diff <= 0) {
    return { expired: true, text: 'Vaqt tugadi' };
  }

  const hours = Math.floor(diff / (1000 * 60 * 60));
  const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
  const seconds = Math.floor((diff % (1000 * 60)) / 1000);

  const parts = [];
  if (hours > 0) parts.push(`${hours}s`);
  parts.push(`${minutes}d`);
  parts.push(`${seconds}s`);

  return { expired: false, text: parts.join(' ') };
}

// ===================== FETCH & RENDER CARS =====================

async function fetchCars() {
  const url = `/api/items?brand=${encodeURIComponent(currentBrandFilter)}&fuel_type=${encodeURIComponent(currentFuelFilter)}&transmission=${encodeURIComponent(currentTransFilter)}&status=${encodeURIComponent(currentStatusFilter)}&search=${encodeURIComponent(searchQuery)}`;

  try {
    const res = await fetch(url);
    if (!res.ok) throw new Error('Avtomobillar ro\'yxatini olishda xatolik');
    carsData = await res.json();
    renderCars(carsData);
  } catch (err) {
    console.error(err);
    showToast('Xatolik: ' + err.message, 'error');
  }
}

function renderCars(cars) {
  const grid = document.getElementById('carsGrid');
  const countBadge = document.getElementById('carsCountBadge');
  const topCount = document.getElementById('top-car-count');

  if (countBadge) countBadge.innerText = `${cars.length} ta`;
  if (topCount) topCount.innerText = cars.length;

  if (!grid) return;

  if (cars.length === 0) {
    grid.innerHTML = `
      <div class="col-span-full py-16 text-center text-slate-400 bg-white rounded-3xl border border-slate-200">
        <i class="fa-solid fa-car-side text-4xl mb-3 text-slate-300"></i>
        <h3 class="text-sm font-bold text-slate-700">Hech qanday avtomobil topilmadi</h3>
        <p class="text-xs text-slate-400 mt-1">Qidiruv parametrlarini o'zgartirib ko'ring yoki filtrlarni tozalang.</p>
        <button onclick="resetAllFilters()" class="mt-4 px-4 py-2 bg-red-600 hover:bg-red-700 text-white rounded-full text-xs font-bold transition">
          Barcha auksionlarni ko'rsatish
        </button>
      </div>
    `;
    return;
  }

  grid.innerHTML = cars.map(car => {
    const timeLeft = getRemainingTime(car.end_time);
    const isCompleted = car.status === 'completed' || timeLeft.expired;

    let badgeBg = 'bg-red-600 text-white';
    if (car.badge === 'ELEKTR') badgeBg = 'bg-emerald-600 text-white';
    if (car.badge === 'GIBRID') badgeBg = 'bg-teal-600 text-white';
    if (car.badge === 'PLUS') badgeBg = 'bg-amber-500 text-white';
    if (car.badge === 'VIP' || car.badge === 'PREMIUM') badgeBg = 'bg-purple-600 text-white';
    if (car.badge === 'TOP') badgeBg = 'bg-blue-600 text-white';

    const fallbackImg = '/static/images/cars/cobalt.jpg';

    return `
      <div class="bg-white rounded-2xl border border-slate-200 overflow-hidden shadow-sm hover:shadow-xl transition-all duration-300 flex flex-col group">
        
        <!-- CAR IMAGE BOX -->
        <div onclick="openCarDetailModal(${car.id})" class="cursor-pointer relative w-full h-48 bg-slate-100 overflow-hidden" title="Batafsil ko'rish uchun bosing">
          <img src="${car.image_url || fallbackImg}" 
               alt="${car.title}" 
               loading="lazy"
               onerror="this.onerror=null; this.src='${fallbackImg}'"
               class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500">

          <!-- BADGE -->
          <div class="absolute top-3 left-3 flex items-center space-x-1.5">
            <span class="text-[10px] font-black tracking-wide px-2 py-0.5 rounded-md shadow-md uppercase ${badgeBg}">
              <i class="fa-solid fa-star text-[9px] mr-0.5"></i> ${car.badge || 'PRO'}
            </span>
            ${isCompleted ? `
              <span class="text-[10px] font-bold px-2 py-0.5 rounded-md shadow-md bg-slate-900 text-slate-200">
                🏁 Savdo Yopildi
              </span>
            ` : `
              <span class="text-[10px] font-bold px-2 py-0.5 rounded-md shadow-md bg-black/60 text-white backdrop-blur-sm countdown-pill" data-endtime="${car.end_time}">
                <i class="fa-regular fa-clock mr-1 text-red-400"></i>${timeLeft.text}
              </span>
            `}
          </div>

          <!-- CITY BADGE -->
          <div class="absolute bottom-3 left-3 text-[11px] font-bold text-white bg-black/50 backdrop-blur-sm px-2 py-0.5 rounded-md">
            <i class="fa-solid fa-location-dot text-red-400 mr-1 text-[10px]"></i>${car.city}
          </div>

          <div class="absolute bottom-3 right-3 text-[11px] font-bold text-white bg-black/50 backdrop-blur-sm px-2 py-0.5 rounded-md">
            ${car.year}-yil
          </div>
        </div>

        <!-- CONTENT -->
        <div class="p-4 flex-1 flex flex-col justify-between">
          <div>
            <h3 onclick="openCarDetailModal(${car.id})" class="cursor-pointer font-bold text-slate-900 text-sm line-clamp-1 hover:text-red-600 transition" title="${car.title}">
              ${car.title}
            </h3>

            <!-- KEY SPECS (SCREENSHOT 2 STYLE) -->
            <div class="text-xs text-slate-500 mt-1 flex items-center space-x-1.5 font-medium">
              <span>${car.year}</span>
              <span>•</span>
              <span>${formatKm(car.mileage_km)}</span>
              <span>•</span>
              <span>${car.transmission}</span>
              <span>•</span>
              <span class="${car.fuel_type === 'Elektr' ? 'text-emerald-600 font-bold' : ''}">${car.fuel_type}</span>
            </div>

            <!-- PRICE (SCREENSHOT STYLE: 6 000 y.e.) -->
            <div class="mt-3 pt-2.5 border-t border-slate-100 flex items-baseline justify-between">
              <div>
                <div class="text-[11px] text-slate-400 font-semibold uppercase">
                  ${isCompleted ? 'Sotilgan narxi:' : 'Hozirgi taklif:'}
                </div>
                <div class="text-xl font-black text-slate-900 flex items-baseline space-x-1">
                  <span>${Math.round(car.current_price_usd).toLocaleString()}</span>
                  <span class="text-sm font-bold text-red-600">y.e. ($)</span>
                </div>
                <div class="text-[10px] text-slate-400 font-medium">
                  ≈ ${formatUZS(car.current_price_usd)}
                </div>
              </div>

              <!-- BIDS & COMMENTS COUNTS -->
              <div class="text-right text-[11px] text-slate-500 space-y-0.5">
                <div class="font-bold text-slate-700">
                  <i class="fa-solid fa-gavel text-red-500 mr-1"></i>${car.bids_count || 0} taklif
                </div>
                <button onclick="openCommentModal(${car.id}, '${escapeQuote(car.title)}')" class="hover:text-blue-600 font-medium transition text-left">
                  <i class="fa-regular fa-comments text-blue-500 mr-1"></i>${car.comments_count || 0} izoh
                </button>
              </div>
            </div>

            ${car.winner_name ? `
              <div class="mt-2 text-[11px] bg-slate-50 border border-slate-200 px-2 py-1 rounded-lg text-slate-600 truncate">
                👑 G'olib: <strong class="text-slate-900 font-bold">${car.winner_name}</strong>
              </div>
            ` : ''}
          </div>

          <!-- ACTIONS -->
          <div class="mt-4 pt-3 border-t border-slate-100 flex items-center space-x-2">
            ${isCompleted ? `
              <button disabled class="flex-1 py-2 rounded-xl text-xs font-bold bg-slate-100 text-slate-400 cursor-not-allowed">
                Auksion Yakunlangan
              </button>
            ` : `
              <button onclick="openBidModal(${car.id}, '${escapeQuote(car.title)}', ${car.current_price_usd}, ${car.min_increment_usd})" 
                      class="flex-1 py-2 rounded-xl text-xs font-bold bg-red-600 hover:bg-red-700 text-white shadow-md shadow-red-600/25 transition flex items-center justify-center space-x-1">
                <i class="fa-solid fa-gavel text-xs"></i>
                <span>Taklif berish</span>
              </button>
            `}
            <button onclick="openCommentModal(${car.id}, '${escapeQuote(car.title)}')" 
                    class="p-2 rounded-xl text-slate-700 bg-slate-100 hover:bg-slate-200 transition" 
                    title="Savol berish / Izohlar">
              <i class="fa-regular fa-comment-dots text-xs"></i>
            </button>
          </div>

        </div>
      </div>
    `;
  }).join('');
}

function escapeQuote(str) {
  if (!str) return '';
  return str.replace(/'/g, "\\'").replace(/"/g, '&quot;');
}

// Countdown timer runner
function startCountdownTimer() {
  if (countdownInterval) clearInterval(countdownInterval);

  countdownInterval = setInterval(() => {
    const pills = document.querySelectorAll('.countdown-pill');
    pills.forEach(pill => {
      const endTime = pill.getAttribute('data-endtime');
      if (endTime) {
        const time = getRemainingTime(endTime);
        if (time.expired) {
          pill.innerHTML = '🏁 Vaqt tugadi';
          pill.classList.remove('bg-black/60');
          pill.classList.add('bg-slate-900');
        } else {
          pill.innerHTML = `<i class="fa-regular fa-clock mr-1 text-red-400"></i>${time.text}`;
        }
      }
    });
  }, 1000);
}

// ===================== FILTERS & SEARCH =====================

function handleSearch(val) {
  searchQuery = val;
  fetchCars();
}

function filterBrand(brand) {
  currentBrandFilter = brand;
  const select = document.getElementById('filterBrandSelect');
  if (select) select.value = brand;
  fetchCars();
  scrollToGrid();
}

function filterFuel(fuel) {
  currentFuelFilter = fuel;
  const select = document.getElementById('filterFuelSelect');
  if (select) select.value = fuel;
  fetchCars();
  scrollToGrid();
}

function filterTrans(trans) {
  currentTransFilter = trans;
  const select = document.getElementById('filterTransSelect');
  if (select) select.value = trans;
  fetchCars();
  scrollToGrid();
}

function filterStatus(status) {
  currentStatusFilter = status;
  const select = document.getElementById('statusFilterSelect');
  if (select) select.value = status;
  fetchCars();
  scrollToGrid();
}

function quickSearchModel(model) {
  searchQuery = model;
  const input = document.getElementById('headerSearchInput');
  if (input) input.value = model;
  fetchCars();
  scrollToGrid();
}

function applyAllFilters() {
  fetchCars();
  scrollToGrid();
}

function resetAllFilters() {
  currentBrandFilter = 'all';
  currentFuelFilter = 'all';
  currentTransFilter = 'all';
  currentStatusFilter = 'all';
  searchQuery = '';

  const input = document.getElementById('headerSearchInput');
  if (input) input.value = '';
  const brandSel = document.getElementById('filterBrandSelect');
  if (brandSel) brandSel.value = 'all';
  const fuelSel = document.getElementById('filterFuelSelect');
  if (fuelSel) fuelSel.value = 'all';
  const transSel = document.getElementById('filterTransSelect');
  if (transSel) transSel.value = 'all';
  const statusSel = document.getElementById('statusFilterSelect');
  if (statusSel) statusSel.value = 'all';

  fetchCars();
}

function scrollToGrid() {
  const el = document.getElementById('auctionGridSection');
  if (el) el.scrollIntoView({ behavior: 'smooth' });
}

// ===================== BIDDING MODAL =====================

function openBidModal(carId, title, currentPrice, minIncrement) {
  document.getElementById('bidCarId').value = carId;
  document.getElementById('bidCarTitle').innerText = title;
  document.getElementById('bidCarSubtitle').innerText = `Lot #${carId} bo'yicha taklif kiritish`;
  document.getElementById('bidCurrentPrice').innerText = formatUSD(currentPrice);
  document.getElementById('bidMinStep').innerText = '+' + formatUSD(minIncrement);
  
  const minAllowed = currentPrice + minIncrement;
  document.getElementById('bidMinAllowed').innerText = formatUSD(minAllowed);
  document.getElementById('bidAmount').value = minAllowed;
  document.getElementById('bidAmount').min = minAllowed;

  const bidderInput = document.getElementById('bidderName');
  const notice = document.getElementById('bidGuestNotice');

  if (currentUser) {
    bidderInput.value = `${currentUser.first_name} ${currentUser.last_name}`;
    bidderInput.readOnly = true;
    notice.classList.add('hidden');
  } else {
    bidderInput.value = '';
    bidderInput.readOnly = false;
    notice.classList.remove('hidden');
  }

  const errEl = document.getElementById('bidErrorMessage');
  errEl.classList.add('hidden');
  errEl.innerText = '';

  document.getElementById('bidModal').classList.remove('hidden');
}

function closeBidModal() {
  document.getElementById('bidModal').classList.add('hidden');
}

async function submitCarBid(event) {
  event.preventDefault();
  const carId = document.getElementById('bidCarId').value;
  const bidderName = document.getElementById('bidderName').value.trim();
  const amount = parseFloat(document.getElementById('bidAmount').value);
  const errEl = document.getElementById('bidErrorMessage');
  const btn = document.getElementById('bidSubmitBtn');

  if (!currentUser && !bidderName) {
    errEl.innerText = 'Taklif kiritish uchun avval tizimga kiring yoki ismingizni yozing.';
    errEl.classList.remove('hidden');
    return;
  }

  btn.disabled = true;
  btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> <span>Yuborilmoqda...</span>';

  const headers = { 'Content-Type': 'application/json' };
  if (authToken) {
    headers['Authorization'] = `Bearer ${authToken}`;
  }

  try {
    const res = await fetch(`/api/items/${carId}/bid`, {
      method: 'POST',
      headers: headers,
      body: JSON.stringify({ bidder_name: bidderName, amount_usd: amount })
    });

    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.detail || 'Taklifni qabul qilishda xatolik');
    }

    showToast(`Taklifingiz muvaffaqiyatli qabul qilindi: ${formatUSD(amount)}!`, 'success');
    closeBidModal();
    fetchCars();
  } catch (err) {
    errEl.innerText = err.message;
    errEl.classList.remove('hidden');
  } finally {
    btn.disabled = false;
    btn.innerHTML = 'Taklifni tasdiqlash';
  }
}

// ===================== COMMENTS MODAL =====================

async function openCommentModal(carId, title) {
  document.getElementById('commentCarId').value = carId;
  document.getElementById('commentCarTitle').innerText = title;
  document.getElementById('commentErrorMessage').classList.add('hidden');

  const authorInput = document.getElementById('commentAuthorName');
  if (currentUser) {
    authorInput.value = `${currentUser.first_name} ${currentUser.last_name}`;
    authorInput.readOnly = true;
  } else {
    authorInput.value = '';
    authorInput.readOnly = false;
  }

  document.getElementById('commentModal').classList.remove('hidden');
  loadCarComments(carId);
}

async function loadCarComments(carId) {
  const container = document.getElementById('commentsListContainer');
  container.innerHTML = '<div class="text-center py-6 text-slate-400"><i class="fa-solid fa-spinner fa-spin mr-1"></i> Izohlar yuklanmoqda...</div>';

  try {
    const res = await fetch(`/api/items/${carId}`);
    if (!res.ok) throw new Error('Izohlarni yuklab bo\'lmadi');
    const car = await res.json();

    if (!car.comments || car.comments.length === 0) {
      container.innerHTML = '<div class="text-center py-6 text-slate-400 bg-slate-50 rounded-2xl">Ushbu avtomobil bo\'yicha hali hech kim savol bermagan. Birinchi bo\'lib savol bering!</div>';
      return;
    }

    container.innerHTML = car.comments.map(c => `
      <div class="bg-slate-50 p-3 rounded-2xl border border-slate-200">
        <div class="flex items-center justify-between mb-1">
          <span class="font-bold text-slate-800 flex items-center space-x-1.5">
            <span class="w-5 h-5 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center text-[10px] font-bold">
              ${c.author_name.charAt(0).toUpperCase()}
            </span>
            <span>${c.author_name}</span>
          </span>
          <span class="text-[10px] text-slate-400">${formatDate(c.created_at)}</span>
        </div>
        <p class="text-xs text-slate-600 pl-6 leading-relaxed">${c.text}</p>
      </div>
    `).join('');
  } catch (err) {
    container.innerHTML = `<div class="text-rose-500 text-center py-4">${err.message}</div>`;
  }
}

function closeCommentModal() {
  document.getElementById('commentModal').classList.add('hidden');
}

async function submitCarComment(event) {
  event.preventDefault();
  const carId = document.getElementById('commentCarId').value;
  const author = document.getElementById('commentAuthorName').value.trim();
  const text = document.getElementById('commentText').value.trim();
  const errEl = document.getElementById('commentErrorMessage');
  const btn = document.getElementById('commentSubmitBtn');

  if (!author || !text) {
    errEl.innerText = 'Ismingiz va izoh matnini yozing.';
    errEl.classList.remove('hidden');
    return;
  }

  btn.disabled = true;
  btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> <span>Yuborilmoqda...</span>';

  const headers = { 'Content-Type': 'application/json' };
  if (authToken) {
    headers['Authorization'] = `Bearer ${authToken}`;
  }

  try {
    const res = await fetch(`/api/items/${carId}/comment`, {
      method: 'POST',
      headers: headers,
      body: JSON.stringify({ author_name: author, text: text })
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Izoh yuborishda xatolik');

    showToast('Izohingiz muvaffaqiyatli qoldirildi!', 'success');
    document.getElementById('commentText').value = '';
    loadCarComments(carId);
    fetchCars();
  } catch (err) {
    errEl.innerText = err.message;
    errEl.classList.remove('hidden');
  } finally {
    btn.disabled = false;
    btn.innerHTML = '<i class="fa-solid fa-paper-plane mr-1"></i> <span>Izoh qoldirish</span>';
  }
}

// ===================== SUPPORT MODAL =====================

function openSupportModal() {
  document.getElementById('suppErrorMessage').classList.add('hidden');
  if (currentUser) {
    document.getElementById('suppName').value = `${currentUser.first_name} ${currentUser.last_name}`;
    document.getElementById('suppPhone').value = currentUser.phone;
  }
  document.getElementById('supportModal').classList.remove('hidden');
}

function closeSupportModal() {
  document.getElementById('supportModal').classList.add('hidden');
}

async function submitSupportTicket(event) {
  event.preventDefault();
  const name = document.getElementById('suppName').value.trim();
  const phone = document.getElementById('suppPhone').value.trim();
  const subject = document.getElementById('suppSubject').value;
  const message = document.getElementById('suppMessage').value.trim();
  const errEl = document.getElementById('suppErrorMessage');
  const btn = document.getElementById('suppSubmitBtn');

  btn.disabled = true;
  btn.innerText = 'Yuborilmoqda...';

  try {
    const res = await fetch('/api/support', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_name: name, phone: phone, subject: subject, message: message })
    });

    if (!res.ok) throw new Error('Xabar yuborishda xatolik');

    showToast('Murojaatingiz qabul qilindi! Operator tez orada bog\'lanadi.', 'success');
    closeSupportModal();
    event.target.reset();
  } catch (err) {
    errEl.innerText = err.message;
    errEl.classList.remove('hidden');
  } finally {
    btn.disabled = false;
    btn.innerText = 'Xabarni yuborish';
  }
}

// ===================== CREATE CAR MODAL =====================

function openCreateCarModal() {
  document.getElementById('newCarErrorMessage').classList.add('hidden');
  document.getElementById('createCarModal').classList.remove('hidden');
}

function closeCreateCarModal() {
  document.getElementById('createCarModal').classList.add('hidden');
}

async function submitNewCarLot(event) {
  event.preventDefault();
  const title = document.getElementById('newCarTitle').value.trim();
  const brand = document.getElementById('newCarBrand').value;
  const modelName = document.getElementById('newCarModel').value.trim();
  const year = parseInt(document.getElementById('newCarYear').value);
  const mileage = parseInt(document.getElementById('newCarMileage').value) || 0;
  const fuel = document.getElementById('newCarFuel').value;
  const trans = document.getElementById('newCarTrans').value;
  const city = document.getElementById('newCarCity').value.trim() || 'Toshkent';
  const price = parseFloat(document.getElementById('newCarPrice').value);
  const step = parseFloat(document.getElementById('newCarStep').value) || 100;
  const img = document.getElementById('newCarImg').value.trim();
  const desc = document.getElementById('newCarDesc').value.trim();
  const errEl = document.getElementById('newCarErrorMessage');
  const btn = document.getElementById('createCarSubmitBtn');

  btn.disabled = true;
  btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> <span>Joylashtirilmoqda...</span>';

  try {
    const res = await fetch('/api/items', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        title,
        brand,
        model_name: modelName,
        year,
        mileage_km: mileage,
        fuel_type: fuel,
        transmission: trans,
        city,
        starting_price_usd: price,
        min_increment_usd: step,
        image_url: img || '/static/images/cars/cobalt.jpg',
        description: desc || undefined,
        duration_minutes: 180,
        badge: 'YANGI',
        created_by: currentUser ? `${currentUser.first_name} ${currentUser.last_name}` : 'Valiyev Jahongir'
      })
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Avtomobilni qo\'shishda xatolik');

    showToast(`"${title}" muvaffaqiyatli auksionga qo'yildi!`, 'success');
    closeCreateCarModal();
    event.target.reset();
    fetchCars();
    scrollToGrid();
  } catch (err) {
    errEl.innerText = err.message;
    errEl.classList.remove('hidden');
  } finally {
    btn.disabled = false;
    btn.innerHTML = 'Auksionga chiqarish';
  }
}

// Toast notification
function showToast(message, type = 'success') {
  const toast = document.getElementById('toast');
  const content = document.getElementById('toastContent');
  const msg = document.getElementById('toastMessage');
  const icon = document.getElementById('toastIcon');

  msg.innerText = message;
  if (type === 'success') {
    content.className = 'px-4 py-3 rounded-2xl shadow-2xl flex items-center space-x-2 text-xs font-bold bg-slate-900 text-white border border-slate-800';
    icon.className = 'fa-solid fa-circle-check text-emerald-400 text-sm';
  } else if (type === 'error') {
    content.className = 'px-4 py-3 rounded-2xl shadow-2xl flex items-center space-x-2 text-xs font-bold bg-rose-900 text-white border border-rose-800';
    icon.className = 'fa-solid fa-triangle-exclamation text-rose-300 text-sm';
  } else {
    content.className = 'px-4 py-3 rounded-2xl shadow-2xl flex items-center space-x-2 text-xs font-bold bg-slate-900 text-white border border-slate-800';
    icon.className = 'fa-solid fa-circle-info text-blue-400 text-sm';
  }

  toast.classList.remove('-translate-y-24', 'opacity-0');
  setTimeout(() => {
    toast.classList.add('-translate-y-24', 'opacity-0');
  }, 4000);
}

// Quick bid step increment
function addBidStep(step) {
  const input = document.getElementById('bidAmount');
  if (input) {
    const current = parseFloat(input.value) || 0;
    input.value = current + step;
  }
}

// ===================== CAR DETAIL INSPECTION MODAL =====================
async function openCarDetailModal(carId) {
  try {
    const res = await fetch(`/api/items/${carId}`);
    if (!res.ok) throw new Error("Avtomobil ma'lumotlarini yuklab bo'lmadi");
    const car = await res.json();
    
    document.getElementById('detailCarImg').src = car.image_url || '/static/images/cars/cobalt.jpg';
    document.getElementById('detailCarTitle').textContent = car.title;
    document.getElementById('detailCarBadge').textContent = car.badge || 'PRO';
    document.getElementById('detailCarYear').textContent = car.year + '-yil';
    document.getElementById('detailCarKm').textContent = formatKm(car.mileage_km);
    document.getElementById('detailCarTrans').textContent = car.transmission;
    document.getElementById('detailCarFuel').textContent = car.fuel_type;
    document.getElementById('detailCarCity').textContent = car.city;
    document.getElementById('detailCarSeller').textContent = car.created_by || 'Rasmiy Diler';
    document.getElementById('detailCarDesc').textContent = car.description || "Qo'shimcha ma'lumot kiritilmagan.";
    document.getElementById('detailCarPrice').textContent = formatUSD(car.current_price_usd);
    document.getElementById('detailCarUzs').textContent = '≈ ' + formatUZS(car.current_price_usd);
    document.getElementById('detailCarMinStep').textContent = '+' + formatUSD(car.min_increment_usd || 100);
    
    const bidsContainer = document.getElementById('detailBidsList');
    if (bidsContainer) {
      if (!car.bids || car.bids.length === 0) {
        bidsContainer.innerHTML = '<div class="text-slate-400 text-xs py-3 text-center">Hali hech kim stavka qo\'ymagan. Birinchi bo\'ling!</div>';
      } else {
        bidsContainer.innerHTML = car.bids.slice(0, 10).map(b => `
          <div class="flex items-center justify-between py-2 border-b border-slate-100 text-xs">
            <span class="font-bold text-slate-800 flex items-center space-x-1.5">
              <span class="w-5 h-5 rounded-full bg-slate-200 text-slate-700 flex items-center justify-center text-[10px]">👤</span>
              <span>${b.bidder_name}</span>
            </span>
            <div class="text-right">
              <span class="font-black text-emerald-600">${formatUSD(b.amount_usd)}</span>
              <span class="text-[10px] text-slate-400 block">${formatDate(b.created_at)}</span>
            </div>
          </div>
        `).join('');
      }
    }
    
    const bidBtn = document.getElementById('detailBidBtn');
    if (bidBtn) {
      if (car.status === 'completed') {
        bidBtn.disabled = true;
        bidBtn.textContent = '🏁 Auksion Yakunlangan';
        bidBtn.className = 'w-full py-3 bg-slate-200 text-slate-500 font-bold rounded-2xl cursor-not-allowed text-xs';
      } else {
        bidBtn.disabled = false;
        bidBtn.textContent = '⚡ Ushbu avtomobilga taklif (stavka) berish';
        bidBtn.className = 'w-full py-3 bg-red-600 hover:bg-red-700 text-white font-bold rounded-2xl shadow-lg shadow-red-600/30 transition text-xs cursor-pointer';
        bidBtn.onclick = () => {
          closeCarDetailModal();
          openBidModal(car.id, car.title, car.current_price_usd, car.min_increment_usd);
        };
      }
    }
    
    document.getElementById('carDetailModal').classList.remove('hidden');
  } catch (err) {
    showToast('Xatolik: ' + err.message, 'error');
  }
}

function closeCarDetailModal() {
  const m = document.getElementById('carDetailModal');
  if (m) m.classList.add('hidden');
}

// Document Ready
document.addEventListener('DOMContentLoaded', () => {
  initUserAuth();
  fetchCars();
  startCountdownTimer();

  // Polling every 10 seconds for real-time live bidding
  setInterval(() => {
    fetchCars();
  }, 10000);
});
