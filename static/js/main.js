// ConfusIQ Labs — main.js
// Abhi koi custom JS logic nahi hai; htmx zyada tar interactivity khud
// sambhal leta hai (dekho templates me hx-get/hx-post attributes).
// Future custom JS (charts init, map init, chatbot widget) yahi file me
// ya feature-specific static/js/<feature>.js me daalna.

document.addEventListener("htmx:afterSwap", (event) => {
    // Example hook: har htmx swap ke baad console me log (debug ke liye).
    // Production me isse hata dena ya console.debug rakhna.
    console.debug("htmx swap complete:", event.detail.target);
});
