// 땅 색: 지도(index.html), 결과 카드(card.html), 영상 도구가 똑같이 쓴다. 바꿀 때는 세 곳이 함께 맞아야 한다.
// - 번호 LEGACY_MAX까지: 예전 공식 그대로. 큰 땅과 색이 겹치던 작은 땅 몇 명만 OVERRIDE로 바꿨다(2026-12-15).
// - 그 뒤 번호: PALETTE에서, 자기보다 앞 번호 사람들의 색과 가장 먼 색을 고른다(같으면 앞의 것).
// 거리는 정수 계산만 써서 어느 언어로 옮겨도 같은 결과가 나온다.
var DDANG_COLOR = (function () {
  var LEGACY_MAX = 25;
  var OVERRIDE = {"14": "#338c21", "23": "#7b218c", "24": "#ca2191", "25": "#caca21", "22": "#54de99", "21": "#33218c"};
  var PALETTE = ["#ca2121", "#ca5921", "#ca9121", "#caca21", "#91ca21", "#59ca21", "#21ca21", "#21ca59", "#21ca91", "#21caca", "#2191ca", "#2159ca", "#2121ca", "#5921ca", "#9121ca", "#ca21ca", "#ca2191", "#ca2159", "#de6b54", "#de9954", "#dec754", "#c7de54", "#99de54", "#6bde54", "#54de6b", "#54de99", "#54dec7", "#54c7de", "#5499de", "#546bde", "#6b54de", "#9954de", "#c754de", "#de54c7", "#de5499", "#de546b", "#8c3321", "#8c5721", "#8c7b21", "#7b8c21", "#578c21", "#338c21", "#218c33", "#218c57", "#218c7b", "#217b8c", "#21578c", "#21338c", "#33218c", "#57218c", "#7b218c", "#8c217b", "#8c2157", "#8c2133"];
  var table = [];
  function hex(h) { return [parseInt(h.substr(1, 2), 16), parseInt(h.substr(3, 2), 16), parseInt(h.substr(5, 2), 16)]; }
  function legacy(id) {
    var h = (id * 137.508) % 360, s = (55 + (id * 7 % 3) * 12) / 100, l = (44 + (id * 5 % 4) * 7) / 100, a = s * Math.min(l, 1 - l);
    var f = function (n) { var k = (n + h / 30) % 12; return Math.round((l - a * Math.max(-1, Math.min(k - 3, Math.min(9 - k, 1)))) * 255); };
    return [f(0), f(8), f(4)];
  }
  function dist(a, b) {
    var rm = (a[0] + b[0]) >> 1, dr = a[0] - b[0], dg = a[1] - b[1], db = a[2] - b[2];
    return (((512 + rm) * dr * dr) >> 8) + 4 * dg * dg + (((767 - rm) * db * db) >> 8);
  }
  function rgb(id) {
    while (table.length <= id) {
      var i = table.length, c;
      if (OVERRIDE[i]) c = hex(OVERRIDE[i]);
      else if (i <= LEGACY_MAX) c = legacy(i);
      else {
        var best = -1;
        for (var k = 0; k < PALETTE.length; k++) {
          var p = hex(PALETTE[k]), m = 1e9;
          for (var j = 0; j < i; j++) { var d = dist(p, table[j]); if (d < m) m = d; }
          if (m > best) { best = m; c = p; }
        }
      }
      table.push(c);
    }
    return table[id];
  }
  var f = function (id) { var c = rgb(id); return 'rgb(' + c[0] + ',' + c[1] + ',' + c[2] + ')'; };
  f.rgb = function (id) { return rgb(id).slice(); };
  return f;
})();
