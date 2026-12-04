let currentAdmin = null;
let adminToken = localStorage.getItem("avtozor_admin_token") || localStorage.getItem("avtozor_token");
let allAdminCars = [];

document.addEventListener("DOMContentLoaded", () => {
  initAdminAuth();
});

function initAdminAuth() {
  if (!adminToken) {
    showLoginScreen(true);
    return;
  }

  // Validate token via /api/auth/me
  fetch("/api/auth/me", {
    headers: { "Authorization": `Bearer ${adminToken}` }
  })
  .then(res => {
    if (!res.ok) throw new Error("Invalid session");
    return res.json();
  })
  .then(user => {
    if (!user.is_admin) {
      showToast("Faqat administratorlar uchun ruxsat berilgan!", "error");
      handleAdminLogout();
      return;
    }
    currentAdmin = user;
    document.getElementById("adminNameDisplay").textContent = `${user.first_name} ${user.last_name}`;
    showLoginScreen(false);
    loadAllAdminData();
  })
  .catch(() => {
    showLoginScreen(true);
  });
}

function showLoginScreen(show) {
  const el = document.getElementById("adminLoginScreen");
  if (!el) return;
  if (show) {
    el.classList.remove("hidden");
    el.style.display = "flex";
  } else {
    el.classList.add("hidden");
    el.style.display = "none";
  }
}

async function handleAdminLogin(e) {
  e.preventDefault();
  const phone = document.getElementById("adminLoginInput").value.trim();
  const password = document.getElementById("adminPasswordInput").value.trim();
  const errEl = document.getElementById("adminLoginError");
  const btn = document.getElementById("adminLoginBtn");

  errEl.classList.add("hidden");
  btn.disabled = true;
  btn.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Tekshirilmoqda...`;

  try {
    const res = await fetch("/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ phone, password })
    });
    const data = await res.json();

    if (!res.ok) {
      throw new Error(data.detail || "Kirishda xatolik");
    }

    if (!data.user.is_admin) {
      throw new Error("Ushbu hisobda Admin huquqlari mavjud emas! Faqat administrator hisobidan kiring.");
    }

    adminToken = data.token;
    currentAdmin = data.user;
    localStorage.setItem("avtozor_admin_token", data.token);
    localStorage.setItem("avtozor_token", data.token);
    localStorage.setItem("avtozor_user", JSON.stringify(data.user));

    document.getElementById("adminNameDisplay").textContent = `${data.user.first_name} ${data.user.last_name}`;
    showLoginScreen(false);
    showToast("Xush kelibsiz, Administrator!", "success");
    loadAllAdminData();
  } catch (err) {
    errEl.textContent = err.message;
    errEl.classList.remove("hidden");
  } finally {
    btn.disabled = false;
    btn.innerHTML = `<i class="fa-solid fa-right-to-bracket"></i> Boshqaruv Paneliga Kirish`;
  }
}

function handleAdminLogout() {
  adminToken = null;
  currentAdmin = null;
  localStorage.removeItem("avtozor_admin_token");
  showLoginScreen(true);
  showToast("Administrator sessiyasi yakunlandi.", "info");
}

function switchTab(tabName) {
  const tabs = ["stats", "cars", "bids", "users", "comments", "support"];
  tabs.forEach(t => {
    const btn = document.getElementById(`tab-${t}`);
    const panel = document.getElementById(`panel-${t}`);
    if (t === tabName) {
      btn.className = "tab-btn px-4 py-2 rounded-xl transition flex items-center space-x-2 bg-red-600 text-white shadow-sm";
      panel.classList.remove("hidden");
    } else {
      btn.className = "tab-btn px-4 py-2 rounded-xl transition flex items-center space-x-2 hover:bg-slate-200 text-slate-700";
      panel.classList.add("hidden");
    }
  });
}

async function loadAllAdminData() {
  await Promise.all([
    loadOverview(),
    loadCars(),
    loadBids(),
    loadUsers(),
    loadComments(),
    loadSupport()
  ]);
}

async function loadOverview() {
  try {
    const res = await fetch("/api/admin/overview", {
      headers: { "Authorization": `Bearer ${adminToken}` }
    });
    if (!res.ok) return;
    const data = await res.json();
    const stats = data.stats;

    document.getElementById("statTotalCars").textContent = stats.total_cars;
    document.getElementById("statActiveCars").textContent = stats.active_auctions;
    document.getElementById("statCompletedCars").textContent = stats.completed_auctions;
    document.getElementById("statTotalBids").textContent = stats.total_bids;
    document.getElementById("statTotalUsers").textContent = stats.total_users;
    document.getElementById("statVolume").textContent = `$${stats.total_volume_usd.toLocaleString()}`;

    // Recent bids overview
    const bidsList = document.getElementById("overviewBidsList");
    if (data.recent_bids && data.recent_bids.length > 0) {
      bidsList.innerHTML = data.recent_bids.slice(0, 6).map(b => `
        <div class="flex items-center justify-between p-2.5 rounded-xl bg-slate-50 border border-slate-100">
          <div class="flex items-center space-x-2">
            <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
            <span class="font-bold text-slate-800">${b.bidder_name}</span>
            <span class="text-slate-400 text-[11px]">• Lot #${b.item_id}</span>
          </div>
          <div class="font-black text-red-600">$${b.amount_usd.toLocaleString()}</div>
        </div>
      `).join("");
    } else {
      bidsList.innerHTML = `<div class="text-slate-400 text-center py-4">Takliflar mavjud emas</div>`;
    }

    // Recent users overview
    const usersList = document.getElementById("overviewUsersList");
    if (data.recent_users && data.recent_users.length > 0) {
      usersList.innerHTML = data.recent_users.slice(0, 6).map(u => `
        <div class="flex items-center justify-between p-2.5 rounded-xl bg-slate-50 border border-slate-100">
          <div class="flex items-center space-x-2">
            <div class="w-6 h-6 rounded-full bg-indigo-100 text-indigo-700 font-bold flex items-center justify-center text-[10px]">
              ${u.first_name[0]}
            </div>
            <div>
              <div class="font-bold text-slate-800">${u.first_name} ${u.last_name} ${u.is_admin ? '<span class="text-[9px] bg-red-100 text-red-700 px-1 py-0.2 rounded font-bold">ADMIN</span>' : ''}</div>
              <div class="text-[10px] text-slate-400">${u.phone}</div>
            </div>
          </div>
          <div class="text-emerald-700 font-bold text-xs">$${u.balance_usd.toLocaleString()}</div>
        </div>
      `).join("");
    } else {
      usersList.innerHTML = `<div class="text-slate-400 text-center py-4">Foydalanuvchilar mavjud emas</div>`;
    }
  } catch (err) {
    console.error("Failed to load overview:", err);
  }
}

async function loadCars() {
  try {
    const res = await fetch("/api/items?status=all");
    if (!res.ok) return;
    allAdminCars = await res.json();
    document.getElementById("tabCountCars").textContent = allAdminCars.length;
    renderAdminCars();
  } catch (err) {
    console.error("Failed to load cars:", err);
  }
}

function renderAdminCars() {
  const tbody = document.getElementById("adminCarsTableBody");
  const filterStatus = document.getElementById("adminCarFilterStatus").value;
  const searchVal = (document.getElementById("adminCarSearch").value || "").toLowerCase().trim();

  let filtered = allAdminCars.filter(c => {
    if (filterStatus !== "all" && c.status !== filterStatus) return false;
    if (searchVal) {
      const match = c.title.toLowerCase().includes(searchVal) ||
                    c.brand.toLowerCase().includes(searchVal) ||
                    c.city.toLowerCase().includes(searchVal);
      if (!match) return false;
    }
    return true;
  });

  if (filtered.length === 0) {
    tbody.innerHTML = `<tr><td colspan="8" class="p-6 text-center text-slate-400">Hech qanday avtomobil topilmadi</td></tr>`;
    return;
  }

  tbody.innerHTML = filtered.map(car => `
    <tr class="hover:bg-slate-50 transition">
      <td class="p-3.5 font-bold text-slate-400">#${car.id}</td>
      <td class="p-3.5">
        <div class="flex items-center space-x-3">
          <img src="${car.image_url}" alt="${car.title}" class="w-12 h-9 rounded-lg object-cover border border-slate-200 flex-shrink-0" onerror="this.src='/static/images/cars/cobalt.jpg'">
          <div>
            <div class="font-bold text-slate-900">${car.title}</div>
            <div class="text-[10px] text-slate-500">${car.city} • ${car.transmission} • ${car.fuel_type}</div>
          </div>
        </div>
      </td>
      <td class="p-3.5">
        <span class="font-semibold text-slate-800">${car.brand}</span>
        <div class="text-[10px] text-slate-500">${car.year}-yil • ${car.mileage_km.toLocaleString()} km</div>
      </td>
      <td class="p-3.5 text-slate-600 font-bold">$${car.starting_price_usd.toLocaleString()}</td>
      <td class="p-3.5 font-black text-red-600 text-sm">$${car.current_price_usd.toLocaleString()}</td>
      <td class="p-3.5">
        ${car.status === 'active' 
          ? '<span class="inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-100 text-emerald-800"><span class="w-1.5 h-1.5 rounded-full bg-emerald-500 mr-1 animate-pulse"></span>Faol</span>'
          : '<span class="inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold bg-slate-200 text-slate-700">Yopilgan</span>'}
      </td>
      <td class="p-3.5">
        <span class="font-bold text-slate-800">${car.bids_count}</span> <span class="text-slate-400 text-[10px]">ta</span>
      </td>
      <td class="p-3.5 text-right space-x-1">
        <button onclick="openEditCarModal(${car.id})" class="px-2.5 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-lg text-xs font-semibold transition" title="Tahrirlash">
          <i class="fa-solid fa-pen"></i>
        </button>
        <button onclick="toggleCarStatus(${car.id}, '${car.status}')" class="px-2.5 py-1 ${car.status === 'active' ? 'bg-amber-100 text-amber-800 hover:bg-amber-200' : 'bg-emerald-100 text-emerald-800 hover:bg-emerald-200'} rounded-lg text-xs font-semibold transition" title="${car.status === 'active' ? 'Savdoni yopish' : 'Faollashtirish'}">
          <i class="fa-solid ${car.status === 'active' ? 'fa-lock' : 'fa-lock-open'}"></i>
        </button>
        <button onclick="deleteCar(${car.id})" class="px-2.5 py-1 bg-rose-100 hover:bg-rose-200 text-rose-700 rounded-lg text-xs font-semibold transition" title="O'chirish">
          <i class="fa-solid fa-trash"></i>
        </button>
      </td>
    </tr>
  `).join("");
}

function filterAdminCars(val) {
  renderAdminCars();
}

function openEditCarModal(carId) {
  const car = allAdminCars.find(c => c.id === carId);
  if (!car) return;

  document.getElementById("editCarId").value = car.id;
  document.getElementById("editCarTitle").value = car.title;
  document.getElementById("editCarPrice").value = car.current_price_usd;
  document.getElementById("editCarStatus").value = car.status;
  document.getElementById("editCarBadge").value = car.badge || "PRO";
  document.getElementById("editCarImage").value = car.image_url || "";
  document.getElementById("editCarDesc").value = car.description || "";

  document.getElementById("adminEditCarModal").classList.remove("hidden");
}

function closeAdminEditModal() {
  document.getElementById("adminEditCarModal").classList.add("hidden");
}

function openAdminCreateModal() {
  const modal = document.getElementById("adminCreateCarModal");
  if (modal) modal.classList.remove("hidden");
}

function closeAdminCreateModal() {
  const modal = document.getElementById("adminCreateCarModal");
  if (modal) modal.classList.add("hidden");
}

async function handleAdminCreateCar(e) {
  e.preventDefault();
  const payload = {
    title: document.getElementById("createCarTitle").value.trim(),
    brand: document.getElementById("createCarBrand").value,
    model_name: document.getElementById("createCarModel").value.trim(),
    year: parseInt(document.getElementById("createCarYear").value, 10) || 2024,
    mileage_km: parseInt(document.getElementById("createCarMileage").value, 10) || 0,
    transmission: document.getElementById("createCarTrans").value,
    fuel_type: document.getElementById("createCarFuel").value,
    city: document.getElementById("createCarCity").value.trim() || "Toshkent",
    starting_price_usd: parseFloat(document.getElementById("createCarPrice").value) || 10000,
    min_increment_usd: parseFloat(document.getElementById("createCarStep").value) || 500,
    duration_minutes: 720,
    badge: document.getElementById("createCarBadge").value.trim() || "PRO",
    image_url: document.getElementById("createCarImage").value.trim() || "/static/images/cars/mercedes_g63.jpg",
    description: document.getElementById("createCarDesc").value.trim() || "Administrator tomonidan qo'shilgan avtomobil.",
    created_by: currentAdmin ? `${currentAdmin.first_name} ${currentAdmin.last_name}` : "Administrator"
  };

  try {
    const res = await fetch("/api/items", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || "Qo'shishda xatolik");
    }
    showToast("Yangi avtomobil loti qo'shildi!", "success");
    closeAdminCreateModal();
    e.target.reset();
    loadCars();
    loadOverview();
  } catch (err) {
    showToast(err.message, "error");
  }
}

async function handleSaveEditCar(e) {
  e.preventDefault();
  const carId = document.getElementById("editCarId").value;
  const payload = {
    title: document.getElementById("editCarTitle").value.trim(),
    current_price_usd: parseFloat(document.getElementById("editCarPrice").value),
    status: document.getElementById("editCarStatus").value,
    badge: document.getElementById("editCarBadge").value.trim(),
    image_url: document.getElementById("editCarImage").value.trim(),
    description: document.getElementById("editCarDesc").value.trim()
  };

  try {
    const res = await fetch(`/api/admin/items/${carId}`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${adminToken}`
      },
      body: JSON.stringify(payload)
    });
    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || "Tahrirlashda xatolik");
    }
    showToast("Avtomobil ma'lumotlari saqlandi!", "success");
    closeAdminEditModal();
    loadCars();
    loadOverview();
  } catch (err) {
    showToast(err.message, "error");
  }
}

async function toggleCarStatus(carId, currentStatus) {
  const newStatus = currentStatus === "active" ? "completed" : "active";
  try {
    const res = await fetch(`/api/admin/items/${carId}`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${adminToken}`
      },
      body: JSON.stringify({ status: newStatus })
    });
    if (!res.ok) throw new Error("Statusni o'zgartirib bo'lmadi");
    showToast(`Lot holati: ${newStatus === 'active' ? 'Faol qilindi' : 'Yopildi'}!`, "success");
    loadCars();
    loadOverview();
  } catch (err) {
    showToast(err.message, "error");
  }
}

async function deleteCar(carId) {
  if (!confirm(`Haqiqatan ham #${carId} raqamli avtomobilni o'chirmoqchimisiz?`)) return;

  try {
    const res = await fetch(`/api/admin/items/${carId}`, {
      method: "DELETE",
      headers: { "Authorization": `Bearer ${adminToken}` }
    });
    if (!res.ok) throw new Error("O'chirishda xatolik");
    showToast("Avtomobil auksiondan o'chirildi!", "info");
    loadCars();
    loadOverview();
  } catch (err) {
    showToast(err.message, "error");
  }
}

async function loadBids() {
  try {
    const res = await fetch("/api/admin/bids", {
      headers: { "Authorization": `Bearer ${adminToken}` }
    });
    if (!res.ok) return;
    const bids = await res.json();
    document.getElementById("tabCountBids").textContent = bids.length;
    document.getElementById("bidsTotalCount").textContent = bids.length;

    const tbody = document.getElementById("adminBidsTableBody");
    if (bids.length === 0) {
      tbody.innerHTML = `<tr><td colspan="5" class="p-6 text-center text-slate-400">Takliflar mavjud emas</td></tr>`;
      return;
    }

    tbody.innerHTML = bids.map(b => `
      <tr class="hover:bg-slate-50 transition">
        <td class="p-3.5 font-bold text-slate-400">#${b.id}</td>
        <td class="p-3.5 font-bold text-slate-900">${b.bidder_name}</td>
        <td class="p-3.5 text-slate-600 font-semibold">Lot #${b.item_id}</td>
        <td class="p-3.5 font-black text-red-600 text-sm">$${b.amount_usd.toLocaleString()}</td>
        <td class="p-3.5 text-slate-500 text-[11px]">${new Date(b.created_at).toLocaleString('uz-UZ')}</td>
      </tr>
    `).join("");
  } catch (err) {
    console.error("Failed to load bids:", err);
  }
}

async function loadUsers() {
  try {
    const res = await fetch("/api/admin/users", {
      headers: { "Authorization": `Bearer ${adminToken}` }
    });
    if (!res.ok) return;
    const users = await res.json();
    document.getElementById("tabCountUsers").textContent = users.length;
    document.getElementById("usersTotalCount").textContent = users.length;

    const tbody = document.getElementById("adminUsersTableBody");
    tbody.innerHTML = users.map(u => `
      <tr class="hover:bg-slate-50 transition">
        <td class="p-3.5 font-bold text-slate-400">#${u.id}</td>
        <td class="p-3.5 font-bold text-slate-900 flex items-center space-x-2">
          <span>${u.first_name} ${u.last_name}</span>
          ${u.is_admin ? '<span class="px-2 py-0.5 bg-red-100 text-red-700 font-black rounded text-[10px]">ADMIN</span>' : ''}
        </td>
        <td class="p-3.5 text-slate-600 font-mono font-medium">${u.phone}</td>
        <td class="p-3.5">
          <span class="px-2.5 py-1 rounded-full text-[10px] font-bold ${u.is_admin ? 'bg-purple-100 text-purple-800' : 'bg-slate-100 text-slate-700'}">
            ${u.is_admin ? 'Administrator' : 'Foydalanuvchi'}
          </span>
        </td>
        <td class="p-3.5 font-bold text-emerald-600">$${u.balance_usd.toLocaleString()}</td>
        <td class="p-3.5 text-slate-500 text-[11px]">${new Date(u.created_at).toLocaleDateString('uz-UZ')}</td>
      </tr>
    `).join("");
  } catch (err) {
    console.error("Failed to load users:", err);
  }
}

async function loadComments() {
  try {
    const res = await fetch("/api/admin/comments", {
      headers: { "Authorization": `Bearer ${adminToken}` }
    });
    if (!res.ok) return;
    const comments = await res.json();
    document.getElementById("tabCountComments").textContent = comments.length;
    document.getElementById("commentsTotalCount").textContent = comments.length;

    const tbody = document.getElementById("adminCommentsTableBody");
    if (comments.length === 0) {
      tbody.innerHTML = `<tr><td colspan="6" class="p-6 text-center text-slate-400">Izohlar mavjud emas</td></tr>`;
      return;
    }

    tbody.innerHTML = comments.map(c => `
      <tr class="hover:bg-slate-50 transition">
        <td class="p-3.5 font-bold text-slate-400">#${c.id}</td>
        <td class="p-3.5 font-semibold text-slate-700">Lot #${c.item_id}</td>
        <td class="p-3.5 font-bold text-slate-900">${c.author_name}</td>
        <td class="p-3.5 text-slate-800 max-w-xs break-words">${c.text}</td>
        <td class="p-3.5 text-slate-500 text-[11px]">${new Date(c.created_at).toLocaleString('uz-UZ')}</td>
        <td class="p-3.5 text-right">
          <button onclick="deleteComment(${c.id})" class="px-2.5 py-1 bg-rose-100 hover:bg-rose-200 text-rose-700 rounded-lg text-xs font-semibold transition" title="O'chirish">
            <i class="fa-solid fa-trash"></i>
          </button>
        </td>
      </tr>
    `).join("");
  } catch (err) {
    console.error("Failed to load comments:", err);
  }
}

async function deleteComment(commentId) {
  if (!confirm("Ushbu izohni o'chirmoqchimisiz?")) return;
  try {
    const res = await fetch(`/api/admin/comments/${commentId}`, {
      method: "DELETE",
      headers: { "Authorization": `Bearer ${adminToken}` }
    });
    if (!res.ok) throw new Error("Izohni o'chirib bo'lmadi");
    showToast("Izoh o'chirildi!", "info");
    loadComments();
    loadOverview();
  } catch (err) {
    showToast(err.message, "error");
  }
}

async function loadSupport() {
  try {
    const res = await fetch("/api/admin/support", {
      headers: { "Authorization": `Bearer ${adminToken}` }
    });
    if (!res.ok) return;
    const tickets = await res.json();
    document.getElementById("tabCountSupport").textContent = tickets.length;
    document.getElementById("supportTotalCount").textContent = tickets.length;

    const tbody = document.getElementById("adminSupportTableBody");
    if (tickets.length === 0) {
      tbody.innerHTML = `<tr><td colspan="7" class="p-6 text-center text-slate-400">Support murojaatlari mavjud emas</td></tr>`;
      return;
    }

    tbody.innerHTML = tickets.map(t => `
      <tr class="hover:bg-slate-50 transition">
        <td class="p-3.5 font-bold text-slate-400">#${t.id}</td>
        <td class="p-3.5 font-bold text-slate-900">${t.user_name}</td>
        <td class="p-3.5 text-slate-600 font-mono font-medium">${t.phone}</td>
        <td class="p-3.5 font-semibold text-slate-800">${t.subject}</td>
        <td class="p-3.5 text-slate-700 max-w-xs break-words">${t.message}</td>
        <td class="p-3.5">
          <span class="px-2 py-0.5 rounded-full text-[10px] font-bold ${
            t.status === 'resolved' ? 'bg-emerald-100 text-emerald-800' :
            t.status === 'in_progress' ? 'bg-amber-100 text-amber-800' : 'bg-red-100 text-red-800'
          }">
            ${t.status === 'resolved' ? 'Hal qilindi' : t.status === 'in_progress' ? 'Jarayonda' : 'Yangi'}
          </span>
        </td>
        <td class="p-3.5 text-right">
          <select onchange="updateTicketStatus(${t.id}, this.value)" class="bg-slate-50 border border-slate-200 rounded-lg px-2 py-1 text-[11px] font-semibold text-slate-700 focus:outline-none">
            <option value="open" ${t.status === 'open' ? 'selected' : ''}>Yangi</option>
            <option value="in_progress" ${t.status === 'in_progress' ? 'selected' : ''}>Jarayonda</option>
            <option value="resolved" ${t.status === 'resolved' ? 'selected' : ''}>Hal qilindi</option>
          </select>
        </td>
      </tr>
    `).join("");
  } catch (err) {
    console.error("Failed to load support:", err);
  }
}

async function updateTicketStatus(ticketId, status) {
  try {
    const res = await fetch(`/api/admin/support/${ticketId}`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${adminToken}`
      },
      body: JSON.stringify({ status })
    });
    if (!res.ok) throw new Error("Statusni yangilab bo'lmadi");
    showToast("Murojaat holati yangilandi!", "success");
    loadSupport();
  } catch (err) {
    showToast(err.message, "error");
  }
}

function showToast(msg, type = "success") {
  const toast = document.getElementById("toast");
  const icon = document.getElementById("toastIcon");
  const message = document.getElementById("toastMessage");
  const content = document.getElementById("toastContent");

  message.textContent = msg;
  if (type === "success") {
    content.className = "px-4 py-3 rounded-2xl shadow-2xl flex items-center space-x-2 text-xs font-bold border bg-emerald-600 text-white border-emerald-500";
    icon.className = "fa-solid fa-circle-check";
  } else if (type === "error") {
    content.className = "px-4 py-3 rounded-2xl shadow-2xl flex items-center space-x-2 text-xs font-bold border bg-rose-600 text-white border-rose-500";
    icon.className = "fa-solid fa-circle-exclamation";
  } else {
    content.className = "px-4 py-3 rounded-2xl shadow-2xl flex items-center space-x-2 text-xs font-bold border bg-slate-900 text-white border-slate-700";
    icon.className = "fa-solid fa-info-circle";
  }

  toast.classList.remove("-translate-y-24", "opacity-0");
  setTimeout(() => {
    toast.classList.add("-translate-y-24", "opacity-0");
  }, 3500);
}
