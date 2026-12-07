/* Prism light background for the static guide pages (port of the Next.js components/PrismBackground.tsx).
   Soft diagonal light streaks with rainbow fringes. One WebGL fragment shader at half resolution.
   Hosts: .hero-box and .sx-box (dark: opaque, over the box's own background colour),
          .ph-box and .vs-box (light: transparent, white cores + pastel fringes).
   Text columns marked data-prism-calm (added automatically below) dim the light so copy stays readable.
   Page speed: nothing GPU-related runs until the page has loaded AND the visitor first scrolls, taps,
   presses a key or moves the mouse. Pauses off-screen and in background tabs; one still frame for
   prefers-reduced-motion. Without WebGL the box keeps its plain background. */
(function () {
  var VERT = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.0,1.0);}';
  var FRAG = [
    'precision mediump float;',
    'uniform vec2 res;uniform float t;uniform float tilt;uniform float gain;uniform float feather;uniform float lightTone;',
    'uniform vec3 base;uniform vec4 calmBox[3];uniform float calmK[3];',
    'const vec3 CORE=vec3(0.988,0.800,0.847);',
    'vec3 spectrum(float h){return 0.5+0.5*cos(6.28318*(h+vec3(0.0,0.33,0.67)));}',
    'vec3 gLight;float gWhite;vec3 gRain;float gRainA;float gShade;',
    'void streak(vec2 p,float c,float w,float k,float seed){',
    ' vec2 dir=normalize(vec2(1.0,tilt));vec2 nrm=vec2(-dir.y,dir.x);float along=dot(p,dir);',
    ' float bend=0.10*sin(along*1.6+t*0.21+seed)+0.05*sin(along*3.1-t*0.17+seed*2.3);',
    ' float d=dot(p,nrm)-c-bend;d=mod(d+1.0,2.0)-1.0;',
    ' float ww=w*(0.75+0.35*sin(along*1.3+seed*1.7+t*0.13));',
    ' float glow=0.55+0.45*smoothstep(-0.2,0.9,sin(along*1.1+seed*3.0-t*0.19));',
    ' float core=exp(-d*d/(ww*ww));float halo=exp(-d*d/(9.0*ww*ww));',
    ' float fe=(d-ww*1.0)/(ww*0.55);float fringe=exp(-fe*fe);',
    ' vec3 rainbow=mix(spectrum(clamp(0.5+0.5*fe,0.0,1.0)*0.82+0.02),vec3(1.0),0.12);',
    ' float se=(d+ww*1.1)/(ww*0.9);float m=glow*k;',
    ' gLight+=(CORE*(core*0.56+halo*0.12)+rainbow*fringe*0.85)*m;gWhite+=(core*0.8+halo*0.15)*m;',
    ' gRain+=rainbow*fringe*m;gRainA+=fringe*m;gShade+=exp(-se*se)*m;}',
    'void main(){',
    ' vec2 p=(gl_FragCoord.xy-0.5*res)/(res.x>res.y?min(res.y,res.x*0.5):res.x*1.5);',
    ' gLight=vec3(0.0);gWhite=0.0;gRain=vec3(0.0);gRainA=0.0;gShade=0.0;',
    ' streak(p,0.40+0.04*sin(t*0.11),0.13,1.00,0.0);',
    ' streak(p,0.12+0.05*sin(t*0.09+1.0),0.07,0.55,2.1);',
    ' streak(p,-0.30+0.05*sin(t*0.10+2.0),0.15,0.90,4.3);',
    ' streak(p,-0.58+0.04*sin(t*0.08+3.0),0.08,0.65,5.9);',
    ' vec2 fc=gl_FragCoord.xy;float dim=1.0;float calmScale=res.y>res.x?0.5:1.0;',
    ' for(int i=0;i<3;i++){vec2 o=max(max(calmBox[i].xy-fc,fc-calmBox[i].zw),0.0);',
    '  dim=min(dim,1.0-calmK[i]*calmScale*(1.0-smoothstep(0.0,feather,length(o))));}',
    ' if(lightTone>0.5){float s=0.55*gain*dim;float aS=0.35*(1.0-exp(-gShade*s));',
    '  float aR=1.0-exp(-gRainA*s*0.9);float aW=1.0-exp(-gWhite*s);vec3 rcol=gRain/max(gRainA,1e-4);',
    '  vec4 acc=vec4(vec3(0.929,0.710,0.769)*aS,aS);acc=vec4(rcol*aR,aR)+acc*(1.0-aR);',
    '  acc=vec4(vec3(aW),aW)+acc*(1.0-aW);gl_FragColor=acc;return;}',
    ' vec3 l=gLight*0.62*gain*dim;vec3 col=base+0.7*(1.0-exp(-l/0.7));gl_FragColor=vec4(col,1.0);}'
  ].join('\n');
  var SCALE = 0.5;
  var HOSTS = [
    ['.hero-box', { tone: 'dark', tilt: 0.42, phase: 40, gain: 1.0 }],
    ['.sx-box', { tone: 'dark', tilt: 0.36, phase: 70, gain: 0.9 }],
    ['.ph-box', { tone: 'light', tilt: 0.42, phase: 55, gain: 1.3 }],
    ['.vs-box', { tone: 'light', tilt: 0.38, phase: 85, gain: 1.2 }]
  ];

  function compile(gl, type, src) {
    var s = gl.createShader(type); if (!s) return null;
    gl.shaderSource(s, src); gl.compileShader(s);
    return gl.getShaderParameter(s, gl.COMPILE_STATUS) ? s : null;
  }
  function rgb(el) {
    var m = getComputedStyle(el).backgroundColor.match(/\d+(\.\d+)?/g) || [61, 24, 56];
    return [m[0] / 255, m[1] / 255, m[2] / 255];
  }

  function setup(host, o) {
    var canvas = document.createElement('canvas');
    canvas.className = 'prism-bg' + (o.tone === 'light' ? ' prism-light' : '');
    canvas.setAttribute('aria-hidden', 'true');
    host.insertBefore(canvas, host.firstChild);
    host.classList.add('prism-host');
    var gl = canvas.getContext('webgl', { antialias: false, alpha: o.tone === 'light', powerPreference: 'low-power' });
    if (!gl) return;
    var vs = compile(gl, gl.VERTEX_SHADER, VERT), fs = compile(gl, gl.FRAGMENT_SHADER, FRAG), prog = gl.createProgram();
    if (!vs || !fs || !prog) return;
    gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
    gl.useProgram(prog);
    var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var loc = gl.getAttribLocation(prog, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    var U = function (n) { return gl.getUniformLocation(prog, n); };
    var uRes = U('res'), uT = U('t'), uCalm = U('calmBox'), uCalmK = U('calmK');
    gl.uniform1f(U('tilt'), o.tilt); gl.uniform1f(U('gain'), o.gain); gl.uniform1f(U('feather'), 90 * SCALE);
    gl.uniform1f(U('lightTone'), o.tone === 'light' ? 1 : 0);
    var b = rgb(host); gl.uniform3f(U('base'), b[0], b[1], b[2]);
    var calmEls = [].slice.call(host.querySelectorAll('[data-prism-calm]'), 0, 3);
    var calmK = new Float32Array(3);
    calmEls.forEach(function (el, i) { calmK[i] = Number(el.getAttribute('data-prism-calm')) || 0.6; });
    var calm = new Float32Array(12).fill(-1e4);
    var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var start = performance.now() - o.phase * 1000, raf = 0, onScreen = true, last = 0;
    function resize() {
      var w = Math.max(1, Math.round(canvas.clientWidth * SCALE)), h = Math.max(1, Math.round(canvas.clientHeight * SCALE));
      if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; gl.viewport(0, 0, w, h); }
    }
    function measure() {
      var c = canvas.getBoundingClientRect(), h = c.height * SCALE;
      calmEls.forEach(function (el, i) {
        var r = el.getBoundingClientRect();
        calm.set([(r.left - c.left) * SCALE, h - (r.bottom - c.top) * SCALE, (r.right - c.left) * SCALE, h - (r.top - c.top) * SCALE], i * 4);
      });
    }
    function draw(now) {
      resize(); gl.uniform4fv(uCalm, calm); gl.uniform1fv(uCalmK, calmK);
      gl.uniform2f(uRes, canvas.width, canvas.height); gl.uniform1f(uT, (now - start) / 1000);
      gl.drawArrays(gl.TRIANGLES, 0, 3); canvas.classList.add('is-on');
    }
    function loop(now) { if (now - last >= 32) { last = now; draw(now); } raf = requestAnimationFrame(loop); }
    function play() {
      cancelAnimationFrame(raf);
      if (still) draw(start + o.phase * 1000);
      else if (onScreen && !document.hidden) raf = requestAnimationFrame(loop);
    }
    new IntersectionObserver(function (e) { onScreen = e[0].isIntersecting; if (onScreen) play(); else cancelAnimationFrame(raf); }).observe(canvas);
    document.addEventListener('visibilitychange', function () { if (document.hidden) cancelAnimationFrame(raf); else play(); });
    var ro = new ResizeObserver(function () { measure(); if (still) play(); });
    ro.observe(canvas); calmEls.forEach(function (el) { ro.observe(el); });
    measure(); play();
  }

  function init() {
    HOSTS.forEach(function (h) {
      [].forEach.call(document.querySelectorAll(h[0]), function (host) {
        if (host.classList.contains('prism-host')) return;
        // dim the light under the main text column so copy stays easy to read
        var txt = host.querySelector('.hero-in > div, .ph-in > div');
        if (txt && !txt.hasAttribute('data-prism-calm')) txt.setAttribute('data-prism-calm', h[1].tone === 'dark' ? '0.6' : '0.55');
        setup(host, h[1]);
      });
    });
  }

  var loaded = document.readyState === 'complete', poked = false, started = false;
  var WAKE = ['pointermove', 'pointerdown', 'touchstart', 'scroll', 'keydown', 'wheel'];
  function maybe() {
    if (started || !loaded || !poked) return;
    started = true;
    WAKE.forEach(function (ev) { window.removeEventListener(ev, poke); });
    init();
  }
  function poke() { poked = true; maybe(); }
  WAKE.forEach(function (ev) { window.addEventListener(ev, poke, { passive: true }); });
  if (!loaded) window.addEventListener('load', function () { loaded = true; maybe(); }, { once: true });
})();
