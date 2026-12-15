// ===== ChitladaCV interactions =====
document.addEventListener("DOMContentLoaded", () => {
  const toast = document.getElementById("toast");
  const showToast = (msg) => {
    toast.textContent = msg;
    toast.classList.add("show");
    setTimeout(() => toast.classList.remove("show"), 2200);
  };

  // 1) Dark / light theme (remembered in localStorage)
  const themeBtn = document.getElementById("themeToggle");
  try { if (localStorage.getItem("cvTheme") === "dark") document.body.classList.add("dark"); } catch (e) {}
  const setIcon = () => themeBtn.querySelector(".ico").textContent =
    document.body.classList.contains("dark") ? "☀️" : "🌙";
  setIcon();
  themeBtn.addEventListener("click", () => {
    document.body.classList.toggle("dark");
    try { localStorage.setItem("cvTheme", document.body.classList.contains("dark") ? "dark" : "light"); } catch (e) {}
    setIcon();
  });

  // 2) Connect button
  const connectBtn = document.getElementById("connectBtn");
  connectBtn.addEventListener("click", () => {
    const pending = connectBtn.classList.toggle("pending");
    connectBtn.textContent = pending ? "Pending" : "+ Connect";
    showToast(pending ? "ส่งคำขอเชื่อมต่อแล้ว" : "ยกเลิกคำขอเชื่อมต่อ");
  });

  // 3) Message + contact modal
  const modal = document.getElementById("contactModal");
  const openModal = (e) => { e.preventDefault(); modal.classList.add("open"); };
  document.getElementById("messageBtn").addEventListener("click", openModal);
  document.getElementById("contactLink").addEventListener("click", openModal);
  document.getElementById("closeModal").addEventListener("click", () => modal.classList.remove("open"));
  modal.addEventListener("click", (e) => { if (e.target === modal) modal.classList.remove("open"); });

  // 4) About: see more / see less
  const aboutText = document.getElementById("aboutText");
  const aboutBtn = document.getElementById("aboutToggle");
  aboutBtn.addEventListener("click", () => {
    const collapsed = aboutText.classList.toggle("collapsed");
    aboutBtn.textContent = collapsed ? "...see more" : "see less";
  });

  // 5) Skills: show all + endorse counter
  const skillsCard = document.getElementById("skills");
  const skillBtn = document.getElementById("skillToggle");
  const total = skillsCard.querySelectorAll(".skill").length;
  skillBtn.addEventListener("click", () => {
    const open = skillsCard.classList.toggle("show-all");
    skillBtn.textContent = open ? "Show less ↑" : `Show all ${total} skills →`;
  });
  skillsCard.querySelectorAll(".endorse-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const countEl = btn.closest(".skill").querySelector(".endorse-count");
      const done = btn.classList.toggle("endorsed");
      countEl.textContent = parseInt(countEl.textContent) + (done ? 1 : -1);
      btn.textContent = done ? "✓ Endorsed" : "Endorse";
    });
  });

  // 6) Project tag filter (buttons built from the tags in the page)
  const projects = document.querySelectorAll(".project");
  const tags = new Set();
  projects.forEach((p) => p.dataset.tags.split(",").forEach((t) => tags.add(t)));
  const filterBar = document.getElementById("filterBar");
  ["All", ...tags].forEach((tag, i) => {
    const b = document.createElement("button");
    b.textContent = tag;
    if (i === 0) b.classList.add("active");
    b.addEventListener("click", () => {
      filterBar.querySelectorAll("button").forEach((x) => x.classList.remove("active"));
      b.classList.add("active");
      projects.forEach((p) => {
        const match = tag === "All" || p.dataset.tags.split(",").includes(tag);
        p.classList.toggle("hide", !match);
      });
    });
    filterBar.appendChild(b);
  });

  // 7) Search box: jump to the first section containing the text
  document.getElementById("searchBox").addEventListener("keydown", (e) => {
    if (e.key !== "Enter") return;
    const q = e.target.value.trim().toLowerCase();
    if (!q) return;
    const hit = [...document.querySelectorAll(".main-col .card, .side-col .card")]
      .find((c) => c.textContent.toLowerCase().includes(q));
    if (hit) { hit.scrollIntoView({ behavior: "smooth" }); showToast(`พบ "${q}"`); }
    else showToast(`ไม่พบ "${q}"`);
  });

  // 8) Fade-in cards on scroll + highlight active nav item
  const cards = document.querySelectorAll(".card");
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) en.target.classList.add("visible"); });
  }, { threshold: 0.1 });
  cards.forEach((c) => { c.classList.add("fade"); io.observe(c); });

  const navItems = document.querySelectorAll(".nav-links a");
  window.addEventListener("scroll", () => {
    let current = "";
    ["about", "experience", "projects", "skills"].forEach((id) => {
      const el = document.getElementById(id);
      if (el && el.getBoundingClientRect().top < 120) current = id;
    });
    navItems.forEach((a) => a.classList.toggle("active", a.getAttribute("href") === "#" + current));
  });
});
