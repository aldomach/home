const root = document.documentElement;
try { if (localStorage.getItem("home-theme") === "light") root.dataset.theme = "light"; } catch {}
document.getElementById("theme").addEventListener("click", () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  try { localStorage.setItem("home-theme", root.dataset.theme); } catch {}
});
