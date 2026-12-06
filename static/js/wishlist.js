(function () {
  const box = document.getElementById("wishlist");

  async function loadWishlist() {
    if (!session.loggedIn) {
      box.innerHTML = `<p><a href="${loginUrl()}">Log in</a> to see your saved treks.</p>`;
      return;
    }
    showLoading(box, "Loading your wishlist...");
    try {
      const items = await api("/wishlist/");
      if (!items.length) {
        box.innerHTML = `<p class="text-muted">Nothing saved yet. <a href="/treks/">Browse treks</a>.</p>`;
        return;
      }
      box.innerHTML = `<ul class="list-group">` + items.map((w) => `
        <li class="list-group-item d-flex justify-content-between align-items-center gap-2">
          <div><a class="fw-semibold" href="/treks/${esc(w.trek)}/">${esc(w.trek_name)}</a>
            <div class="meta">${esc(w.region)}, ${w.duration_days} days</div></div>
          <button class="btn btn-sm btn-outline-danger" data-remove="${w.id}">Remove</button>
        </li>`).join("") + `</ul>`;
      box.querySelectorAll("[data-remove]").forEach((btn) => btn.addEventListener("click", async () => {
        try {
          await api("/wishlist/" + btn.dataset.remove + "/", { method: "DELETE" });
          loadWishlist();
        } catch (e) { showError(box, e.message); }
      }));
    } catch (e) { showError(box, e.message); }
  }

  loadWishlist();
})();
