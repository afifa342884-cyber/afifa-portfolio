// ========== 1. MOBILE MENU ==========
const menuBtn = document.getElementById("menuBtn");
const navLinks = document.getElementById("navLinks");

menuBtn.addEventListener("click", () => {
  const isOpen = navLinks.classList.toggle("open");
  menuBtn.setAttribute("aria-expanded", isOpen);
});

// close the menu after tapping a link
navLinks.querySelectorAll("a").forEach((link) =>
  link.addEventListener("click", () => navLinks.classList.remove("open"))
);

// ========== 2. DARK MODE (remembered with localStorage) ==========
const themeBtn = document.getElementById("themeBtn");
// the page starts in dark mode; switch to light only if the visitor chose it before
if (localStorage.getItem("theme") === "light") document.body.classList.remove("dark");

themeBtn.addEventListener("click", () => {
  document.body.classList.toggle("dark");
  localStorage.setItem("theme", document.body.classList.contains("dark") ? "dark" : "light");
});

// ========== 3. NAVBAR BORDER ON SCROLL ==========
const navbar = document.getElementById("navbar");
window.addEventListener("scroll", () => {
  navbar.classList.toggle("scrolled", window.scrollY > 10);
});

// ========== 4. FADE-IN SECTIONS WHILE SCROLLING ==========
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.15 }
);
document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

// ========== 5. CONTACT FORM (sends to Python /contact) ==========
const form = document.getElementById("contactForm");
const statusEl = document.getElementById("formStatus");

form.addEventListener("submit", async (event) => {
  event.preventDefault(); // stop the page from reloading

  const data = {
    name: form.name.value.trim(),
    email: form.email.value.trim(),
    message: form.message.value.trim(),
  };

  if (!data.name || !data.email || !data.message) {
    showStatus("Please fill in every field.", "error");
    return;
  }

  const button = form.querySelector("button");
  button.disabled = true;
  button.textContent = "Sending...";

  try {
    const response = await fetch("/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    const result = await response.json();

    if (result.ok) {
      showStatus(result.message, "success");
      form.reset();
    } else {
      showStatus(result.error, "error");
    }
  } catch (error) {
    showStatus("Something went wrong. Please try again.", "error");
  } finally {
    button.disabled = false;
    button.textContent = "Send message";
  }
});

function showStatus(text, type) {
  statusEl.textContent = text;
  statusEl.className = "form-status " + type;
}