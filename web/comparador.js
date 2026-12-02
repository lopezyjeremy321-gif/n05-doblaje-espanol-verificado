// Comparador: un solo reproductor y tres versiones del mismo minuto. Al cambiar de versión se conserva el segundo y si estaba sonando.
"use strict";
(function () {
  const v = document.getElementById("comparador-video");
  if (!v) return;
  const botones = [...document.querySelectorAll("[data-version]")];
  const estado = document.getElementById("comparador-estado");
  function elegir(b) {
    const t = v.currentTime, sonando = !v.paused;
    botones.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    [...v.querySelectorAll("track")].forEach((x) => x.remove());
    v.src = b.dataset.src;
    v.poster = b.dataset.poster;
    const tr = document.createElement("track");
    tr.kind = "captions"; tr.src = b.dataset.vtt; tr.srclang = b.dataset.lang; tr.label = b.textContent.trim(); tr.default = true;
    v.appendChild(tr);
    v.addEventListener("loadedmetadata", function una() {
      v.removeEventListener("loadedmetadata", una);
      v.currentTime = Math.min(t, v.duration || t);
      if (v.textTracks[0]) v.textTracks[0].mode = "showing";
      if (sonando) v.play().catch(() => {});
    });
    v.load();
    estado.textContent = b.dataset.anuncio;
  }
  botones.forEach((b) => b.addEventListener("click", () => elegir(b)));
})();
