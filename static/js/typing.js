/* Home heading: deletes the word "Nepal" and types it again. */
(function () {
  const words = ["Nepal"];
  const box = document.getElementById("typed");
  if (!box || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  let word = 0;
  let letters = words[0].length;
  let deleting = true;

  function tick() {
    letters += deleting ? -1 : 1;
    box.textContent = words[word].slice(0, letters);
    let wait = deleting ? 70 : 130;
    if (!deleting && letters === words[word].length) { deleting = true; wait = 1800; }
    else if (deleting && letters === 0) { deleting = false; word = (word + 1) % words.length; wait = 300; }
    setTimeout(tick, wait);
  }
  setTimeout(tick, 1800);
})();
