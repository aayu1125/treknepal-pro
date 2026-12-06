/* Trekking menu: the region under the mouse (or keyboard focus) shows its treks. */
document.querySelectorAll(".mega-region").forEach((item) => {
  function open() {
    document.querySelectorAll(".mega-region").forEach((other) => other.classList.remove("active"));
    item.classList.add("active");
  }
  item.addEventListener("mouseenter", open);
  item.addEventListener("focusin", open);
});
