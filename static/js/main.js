// ── Modal helpers ────────────────────────────────────────────────────────
function toggleModal(id) {
  const el = document.getElementById(id);
  if (!el) return;
  el.classList.toggle('open');
}

function closeModalOutside(event, id) {
  if (event.target.id === id) {
    document.getElementById(id).classList.remove('open');
  }
}

// ── Auto-dismiss flash messages after 4 seconds ──────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.flash').forEach(el => {
    setTimeout(() => el.remove(), 4000);
  });
});
