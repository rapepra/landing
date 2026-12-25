/* Calculadora de presupuesto de obra: margen e IVA. Todo se calcula en el navegador. */
(function () {
  "use strict";
  var f = document.getElementById("calc-obra");
  if (!f) return;
  function v(id) { var n = parseFloat(String(document.getElementById(id).value).replace(",", ".")); return isFinite(n) && n > 0 ? n : 0; }
  function eur(n) { var p = n.toFixed(2).split("."); return p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ".") + "," + p[1] + " €"; }
  function put(id, t) { document.getElementById(id).textContent = t; }
  function calc() {
    var mat = v("co-mat"), mo = v("co-horas") * v("co-hora"), otros = v("co-otros");
    var coste = mat + mo + otros, base = coste * (1 + v("co-margen") / 100);
    var viv = document.getElementById("co-viv").checked, pctMat = base ? mat / base * 100 : 0;
    var iva = viv && pctMat <= 40 ? 10 : 21, porque;
    if (!viv) porque = "21 %: no es una reforma de vivienda de un particular con más de 2 años.";
    else if (pctMat > 40) porque = "21 %: los materiales son el " + pctMat.toFixed(1).replace(".", ",") + " % de la base (más del 40 %).";
    else porque = "10 %: vivienda de particular y materiales al " + pctMat.toFixed(1).replace(".", ",") + " % de la base (40 % o menos).";
    var cuota = base * iva / 100;
    put("co-r-coste", eur(coste)); put("co-r-base", eur(base)); put("co-r-iva-t", "IVA " + iva + " %"); put("co-r-iva", eur(cuota));
    put("co-r-total", eur(base + cuota));
    put("co-r-ben", eur(base - coste)); put("co-r-ben-t", "Tu beneficio" + (base ? " · " + ((base - coste) / base * 100).toFixed(1).replace(".", ",") + " % del precio" : ""));
    put("co-r-porque", porque);
  }
  f.addEventListener("input", calc);
  f.addEventListener("change", calc);
  calc();
})();
