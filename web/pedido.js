// Pedido y presupuesto automático. Misma fórmula que localiza/precios.py (los tests comparan). No envía nada a ningún servidor:
// el botón abre un correo con el pedido para que el cliente lo revise y lo envíe.
"use strict";
const N5 = {
  presupuesto(c, minutos, nivel, cliente, videosMes, urgente) {
    const m = Math.max(c.MINIMO_MIN, Math.ceil(Math.max(0, Number(minutos) || 0)));
    const v = Math.max(1, Math.floor(Number(videosMes) || 1));
    const porMin = c.TARIFAS[cliente][nivel];
    const bruto = m * porMin * v;
    const r2 = (x) => Math.round(x * 100) / 100;
    const descuento = v >= 4 ? r2(bruto * c.DESCUENTO_PAQUETE) : 0;
    const recargo = urgente ? r2((bruto - descuento) * c.URGENTE) : 0;
    return { minutos_facturados: m, por_minuto: porMin, videos: v, bruto, descuento, recargo_urgente: recargo, total: r2(bruto - descuento + recargo) };
  },
};
if (typeof module !== "undefined") module.exports = N5;

if (typeof document !== "undefined") {
  const f = document.getElementById("pedido");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-precios").textContent);
    const es = document.documentElement.lang === "es";
    const fmt = (x) => "US$" + x.toLocaleString(es ? "es-ES" : "en-US", { useGrouping: "always", maximumFractionDigits: 2 });
    const out = document.getElementById("pedido-total");
    const det = document.getElementById("pedido-detalle");
    const calc = () => {
      const d = new FormData(f);
      const r = N5.presupuesto(c, d.get("minutos"), d.get("nivel"), d.get("cliente"), d.get("videos"), d.get("urgente") === "si");
      out.textContent = fmt(r.total);
      det.textContent = c.textos.detalle.replace("{m}", r.minutos_facturados).replace("{p}", fmt(r.por_minuto)).replace("{v}", r.videos)
        + (r.descuento ? " " + c.textos.desc.replace("{d}", fmt(r.descuento)) : "") + (r.recargo_urgente ? " " + c.textos.urg.replace("{u}", fmt(r.recargo_urgente)) : "");
      return r;
    };
    f.addEventListener("input", calc);
    f.addEventListener("change", calc);
    calc();
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const r = calc();
      const d = new FormData(f);
      const lineas = [...f.querySelectorAll("[data-etiqueta]")].map((el) => {
        const val = el.type === "radio" ? (f.querySelector(`[name="${el.name}"]:checked`) || {}).dataset?.texto : (el.tagName === "SELECT" ? el.selectedOptions[0].textContent : el.value);
        return `${el.dataset.etiqueta}: ${String(val || "—").trim()}`;
      }).filter((x, i, a) => a.indexOf(x) === i);
      lineas.push(`${c.textos.total}: ${fmt(r.total)}`);
      const asunto = encodeURIComponent((es ? "Pedido de doblaje: " : "Dubbing order: ") + (d.get("enlace") || ""));
      window.location.href = `mailto:jeremy@jeiperdservices.com?subject=${asunto}&body=${encodeURIComponent(lineas.join("\n"))}`;
    });
  }
}
