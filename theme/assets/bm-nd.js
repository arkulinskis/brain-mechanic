/* Brain Mechanic's little brass engine (landing page). It rattles a bit; the knob, the slider or slow breathing calm it.
   BMEngine.mount(host) finds inside host: .bmq-stage (the ND.stage element with its still), [data-e="slider"],
   [data-e="breathe"], [data-e="say"]. Nothing flashes, nothing moves suddenly, no sound. The canvas is decoration: every
   action is the slider or the button. */
(function () {
  'use strict';
  var BREATH = { in: 4, out: 6 };
  function mount(host) {
    var el = host.querySelector('.bmq-stage'), slider = host.querySelector('[data-e="slider"]'), btn = host.querySelector('[data-e="breathe"]'), say = host.querySelector('[data-e="say"]');
    var st = { goal: 0.25, calm: 0.25, breathing: false, t: 0 }, handle = null, words = '';
    function set(text) { if (text !== words) { words = text; say.textContent = text; } }
    function feel() { return st.goal > 0.85 ? 'Quiet. It runs by itself now.' : st.goal > 0.5 ? 'Softer already.' : 'It rattles a little. Turn it down.'; }
    function level(v) { st.goal = Math.max(0, Math.min(1, v)); slider.value = Math.round(st.goal * 100); slider.setAttribute('aria-valuetext', Math.round(st.goal * 100) + ' percent calm'); if (!st.breathing) set(feel()); if (handle) handle.redraw(); }
    slider.addEventListener('input', function () { level(slider.value / 100); });
    btn.addEventListener('click', function () {
      st.breathing = !st.breathing; st.t = 0; btn.setAttribute('aria-pressed', st.breathing ? 'true' : 'false');
      btn.textContent = st.breathing ? 'Stop' : 'Breathe with it';
      if (!st.breathing) set(feel()); else tick();
    });
    /* the words follow the clock, not the drawing, so they also work without 3D and with reduced motion */
    var from = 0;
    function tick() {
      if (!st.breathing || !host.isConnected) return;
      if (!from) from = performance.now();
      st.t = (performance.now() - from) / 1000;
      var c = st.t % (BREATH.in + BREATH.out);
      set(c < BREATH.in ? 'Breathe in, slowly' : 'And out');
      if (st.goal < 1) { st.goal = Math.min(1, st.goal + 0.012); slider.value = Math.round(st.goal * 100); }
      setTimeout(tick, 200);
    }
    btn.addEventListener('click', function () { from = 0; });
    level(0.25);
    if (!window.ND) return;
    handle = ND.stage(el, { fov: 30, camera: [0.5, 1.75, 8.2], look: [0.1, 0.95, 0], build: function (ctx) { return build(ctx, st, function () { level(st.goal > 0.9 ? 0.2 : st.goal + 0.2); }); } });
  }

  function build(ctx, st, turn) {
    var T = ctx.THREE, scene = ctx.scene, g = new T.Group(); scene.add(g);
    /* a small room of soft lights for the brass to reflect */
    var room = new T.Scene(); room.background = new T.Color(0x1a100a);
    [[0, 5, 0, 7, .1, 7, 0xffe2b0, 2.6], [-6, 2, 2, .1, 4, 5, 0xffd9a0, 3], [6, 1.5, 3, .1, 3, 3, 0xbfd0e0, 1.1], [0, 1, 7, 5, 1.2, .1, 0xfff0d6, 2]].forEach(function (b) {
      var m = new T.Mesh(new T.BoxGeometry(b[3], b[4], b[5]), new T.MeshBasicMaterial({ color: new T.Color(b[6]).multiplyScalar(b[7]) })); m.position.set(b[0], b[1], b[2]); room.add(m);
    });
    var pm = new T.PMREMGenerator(ctx.renderer), env = pm.fromScene(room, 0.03).texture; scene.environment = env; pm.dispose();
    ctx.renderer.toneMapping = T.ACESFilmicToneMapping; ctx.renderer.toneMappingExposure = 1.02;
    ctx.renderer.shadowMap.enabled = !ctx.small; ctx.renderer.shadowMap.type = T.PCFSoftShadowMap;
    var brass = new T.MeshStandardMaterial({ color: 0xc9a05a, metalness: 1, roughness: .27 }), brassDull = new T.MeshStandardMaterial({ color: 0xa8803f, metalness: 1, roughness: .46 }),
      iron = new T.MeshStandardMaterial({ color: 0x2b2522, metalness: .75, roughness: .5 }), steel = new T.MeshStandardMaterial({ color: 0xcfc6b8, metalness: 1, roughness: .2 }),
      wood = new T.MeshStandardMaterial({ color: 0x4a2a18, metalness: 0, roughness: .5 }), red = new T.MeshStandardMaterial({ color: 0x7a2a1d, metalness: .1, roughness: .42 });
    function mesh(geo, mat, x, y, z, parent) { var m = new T.Mesh(geo, mat); m.position.set(x || 0, y || 0, z || 0); m.castShadow = m.receiveShadow = true; (parent || g).add(m); return m; }
    function cyl(r1, r2, h, s) { return new T.CylinderGeometry(r1, r2, h, s || 48); }
    function box(w, h, d, r) { // rounded box
      var s = new T.Shape(), x = w / 2 - r, y = d / 2 - r;
      s.moveTo(-x, -y - r); s.lineTo(x, -y - r); s.absarc(x, -y, r, -Math.PI / 2, 0); s.lineTo(x + r, y); s.absarc(x, y, r, 0, Math.PI / 2); s.lineTo(-x, y + r); s.absarc(-x, y, r, Math.PI / 2, Math.PI); s.lineTo(-x - r, -y); s.absarc(-x, -y, r, Math.PI, Math.PI * 1.5);
      var e = new T.ExtrudeGeometry(s, { depth: h - .06, bevelEnabled: true, bevelThickness: .03, bevelSize: .03, bevelSegments: 4, curveSegments: 10 }); e.rotateX(-Math.PI / 2); e.translate(0, -h / 2 + .03, 0); return e;
    }
    /* plinth */
    mesh(box(4.5, .26, 1.9, .2), wood, 0, .13); mesh(box(4.1, .08, 1.55, .16), brassDull, 0, .3);
    [[-1.85, .55], [1.85, .55], [-1.85, -.55], [1.85, -.55]].forEach(function (p) { mesh(new T.SphereGeometry(.055, 16, 10), brass, p[0], .35, p[1]); });
    var works = new T.Group(); g.add(works); // everything that rattles
    /* the cylinder */
    var X = -.95;
    mesh(cyl(.5, .56, .16), brass, X, .42, 0, works); mesh(cyl(.4, .4, .95), red, X, .97, 0, works);
    mesh(new T.TorusGeometry(.405, .035, 14, 48).rotateX(Math.PI / 2), brass, X, .72, 0, works); mesh(new T.TorusGeometry(.405, .035, 14, 48).rotateX(Math.PI / 2), brass, X, 1.2, 0, works);
    mesh(cyl(.47, .47, .09), brass, X, 1.48, 0, works); mesh(cyl(.15, .19, .14), brass, X, 1.59, 0, works);
    for (var i = 0; i < 8; i++) { var a = i / 8 * Math.PI * 2; mesh(cyl(.032, .032, .05, 6), steel, X + Math.cos(a) * .38, 1.545, Math.sin(a) * .38, works); }
    var rod = mesh(cyl(.055, .055, 1.05, 24), steel, X, 1.7, 0, works), cap = mesh(new T.SphereGeometry(.12, 24, 16), brass, X, 2.2, 0, works);
    /* two guide posts */
    [-.3, .3].forEach(function (z) { mesh(cyl(.032, .032, 1.25, 16), brass, X, 2.1, z, works); mesh(new T.SphereGeometry(.055, 16, 12), brass, X, 2.74, z, works); });
    var head = mesh(box(.2, .1, .78, .05), iron, X, 2.2, 0, works);
    /* the flywheel */
    var wheel = new T.Group(); wheel.position.set(.85, 1.33, 0); works.add(wheel);
    mesh(new T.TorusGeometry(.82, .085, 20, 80), iron, 0, 0, 0, wheel); mesh(new T.TorusGeometry(.82, .03, 12, 80), brass, 0, 0, .075, wheel);
    for (i = 0; i < 6; i++) { a = i / 6 * Math.PI * 2; var sp = mesh(cyl(.026, .042, .7, 14), brass, Math.cos(a) * .41, Math.sin(a) * .41, 0, wheel); sp.rotation.z = a - Math.PI / 2; sp.rotation.order = 'ZXY'; }
    var hub = mesh(cyl(.15, .15, .26), brass, 0, 0, 0, wheel); hub.rotation.x = Math.PI / 2; var CR = .4, pin = mesh(cyl(.05, .05, .2, 20), steel, CR, 0, .17, wheel); pin.rotation.x = Math.PI / 2;
    [-.32, .32].forEach(function (z) { var s = mesh(box(.3, .98, .1, .05), iron, .85, .82, z, works); s.scale.x = .75; }); var axle = mesh(cyl(.06, .06, .84, 24), steel, .85, 1.33, 0, works); axle.rotation.x = Math.PI / 2;
    /* the beam from piston to wheel: a long rod whose ends follow both */
    var link = mesh(cyl(.042, .042, 1, 20), brass, 0, 0, .27, works), endA = mesh(cyl(.095, .095, .08, 24), brass, 0, 0, .27, works), endB = mesh(cyl(.095, .095, .08, 24), brass, 0, 0, .27, works); endA.rotation.x = endB.rotation.x = Math.PI / 2;
    /* the gauge */
    var c = document.createElement('canvas'); c.width = c.height = 256; var p = c.getContext('2d');
    p.fillStyle = '#f6ead0'; p.fillRect(0, 0, 256, 256); p.translate(128, 128); p.strokeStyle = '#3a2418'; p.lineWidth = 5; p.lineCap = 'round';
    for (i = 0; i <= 10; i++) { a = Math.PI * (.75 + 1.5 * i / 10); p.beginPath(); p.moveTo(Math.cos(a) * 92, Math.sin(a) * 92); p.lineTo(Math.cos(a) * (i % 5 ? 80 : 70), Math.sin(a) * (i % 5 ? 80 : 70)); p.stroke(); }
    p.fillStyle = '#3a2418'; p.font = '600 27px Georgia'; p.textAlign = 'center'; p.fillText('calm', 0, 66);
    var tex = new T.CanvasTexture(c); tex.colorSpace = T.SRGBColorSpace;
    var dial = new T.Group(); dial.position.set(-.02, .78, .62); dial.rotation.x = -.12; works.add(dial);
    var rim = mesh(new T.TorusGeometry(.33, .045, 18, 56), brass, 0, 0, .02, dial), back = mesh(cyl(.33, .33, .1), brassDull, 0, 0, -.04, dial); back.rotation.x = Math.PI / 2; mesh(cyl(.05, .07, .42, 20), brass, 0, -.42, -.03, dial);
    var face = new T.Mesh(new T.CircleGeometry(.31, 48), new T.MeshBasicMaterial({ map: tex, toneMapped: false })); face.position.z = .02; dial.add(face);
    var hand = new T.Group(); hand.position.z = .035; dial.add(hand); var nd = new T.Mesh(new T.BoxGeometry(.018, .23, .006), new T.MeshBasicMaterial({ color: 0x8a1f14 })); nd.position.y = .085; hand.add(nd); var np = new T.Mesh(new T.CircleGeometry(.032, 20), new T.MeshBasicMaterial({ color: 0x3a2418 })); np.position.z = .005; hand.add(np);
    /* the knob */
    var knob = new T.Group(); knob.position.set(.78, .44, .62); g.add(knob); mesh(cyl(.2, .23, .09), brassDull, 0, -.02, 0, knob); var kt = mesh(cyl(.145, .165, .17, 28), iron, 0, .1, 0, knob); mesh(cyl(.1, .1, .02), brass, 0, .195, 0, knob); mesh(new T.BoxGeometry(.03, .012, .12), brass, 0, .208, .07, knob); kt.userData.knob = true; ctx.pickables.push(kt);
    /* the one warm lamp */
    var lamp = new T.Group(); lamp.position.set(-1.78, .34, .42); g.add(lamp); mesh(cyl(.17, .2, .12), brass, 0, .04, 0, lamp); mesh(cyl(.05, .05, .2, 16), brass, 0, .16, 0, lamp);
    var bulbMat = new T.MeshStandardMaterial({ color: 0xffd08a, emissive: 0xffa640, emissiveIntensity: 1.5, roughness: .4 }), bulb = new T.Mesh(new T.SphereGeometry(.1, 24, 18), bulbMat); bulb.position.y = .33; lamp.add(bulb);
    var glass = new T.Mesh(new T.SphereGeometry(.2, 32, 24), new T.MeshStandardMaterial({ color: 0xffe9c4, transparent: true, opacity: .2, roughness: .06, metalness: 0 })); glass.position.y = .35; lamp.add(glass);
    var warm = new T.PointLight(0xffb35c, 3, 6, 1.6); warm.position.set(-1.6, .95, .9); g.add(warm);
    var key = new T.DirectionalLight(0xffe6c0, 2); key.position.set(-3, 5, 4); key.castShadow = !ctx.small; key.shadow.mapSize.set(1024, 1024); key.shadow.camera.left = -3; key.shadow.camera.right = 3; key.shadow.camera.top = 3.4; key.shadow.camera.bottom = -1; key.shadow.radius = 5; key.shadow.bias = -.0008; key.shadow.normalBias = .02; scene.add(key);
    var fill = new T.DirectionalLight(0xc8d6e6, .5); fill.position.set(4, 2, 3); scene.add(fill);
    /* soft shadow on the desk */
    var sc = document.createElement('canvas'); sc.width = 256; sc.height = 128; var q = sc.getContext('2d'), gr = q.createRadialGradient(128, 64, 8, 128, 64, 122); q.setTransform(1, 0, 0, .5, 0, 32); gr.addColorStop(0, 'rgba(10,5,2,.62)'); gr.addColorStop(.6, 'rgba(10,5,2,.26)'); gr.addColorStop(1, 'rgba(10,5,2,0)'); q.fillStyle = gr; q.fillRect(0, 0, 256, 256);
    var blob = new T.Mesh(new T.PlaneGeometry(7.4, 4.2), new T.MeshBasicMaterial({ map: new T.CanvasTexture(sc), transparent: true, depthWrite: false })); blob.rotation.x = -Math.PI / 2; blob.position.y = -.002; g.add(blob);
    g.rotation.y = -.2;

    var ang = .8, phase = 0, A = new T.Vector3(), B = new T.Vector3(), up = new T.Vector3(0, 1, 0), dir = new T.Vector3();
    function pose() {
      /* breathing: the piston rises with the breath in; otherwise the wheel turns, slower the calmer it is */
      var y = 2.02 + Math.sin(ang) * .32;
      rod.position.y = y - .5; cap.position.y = y; head.position.y = y;
      wheel.rotation.z = ang; A.set(X, y, .27); B.set(wheel.position.x + Math.cos(ang) * CR, wheel.position.y + Math.sin(ang) * CR, .27);
      endA.position.copy(A); endB.position.copy(B); link.position.copy(A).add(B).multiplyScalar(.5); dir.copy(B).sub(A); link.scale.y = dir.length(); link.quaternion.setFromUnitVectors(up, dir.normalize());
      hand.rotation.z = -Math.PI * (st.calm * 1.5 - .75); knob.rotation.y = -st.calm * 4.4 + 2.2;
      bulbMat.emissiveIntensity = 1.9 - st.calm * .7; warm.intensity = 3.6 - st.calm * 1.3;
    }
    pose();
    return {
      frame: function (t, dt) {
        st.calm += (st.goal - st.calm) * Math.min(1, dt * 1.4);
        if (ctx.still) st.calm = st.goal;
        if (st.breathing) {
          var c = st.t % 10, k = c < 4 ? c / 4 : 1 - (c - 4) / 6, want = -Math.PI / 2 + Math.PI * (.5 - .5 * Math.cos(Math.PI * k)), near = Math.round((ang - want) / (Math.PI * 2)) * Math.PI * 2 + want;
          ang += (near - ang) * Math.min(1, dt * 2.2);
        } else if (!ctx.still) ang += dt * (1.5 - st.calm * 1.1);
        phase += dt * 23; var r = ctx.still ? 0 : Math.pow(1 - st.calm, 1.6) * .011;
        works.position.set(Math.sin(phase * 1.3) * r, Math.abs(Math.sin(phase)) * r * .9, 0); works.rotation.z = Math.sin(phase * .9) * r * .35;
        pose();
      },
      pick: function (o) { turn(); },
      resize: function (w, h) { g.scale.setScalar(w / h < 1.05 ? Math.max(.62, w / h * .86) : 1); },
      dispose: function () { env.dispose(); tex.dispose(); }
    };
  }
  window.BMEngine = { mount: mount };
})();
