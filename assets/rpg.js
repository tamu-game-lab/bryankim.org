/* Interactive Top-Down 4-Town RPG ("Choose Your Path") — Full Scene-Transition Edition
   Walk into any town (High School, Texas A&M, Ph.D. City, Collaborator Foundry) to enter its
   playable interior square with 3 interactive stations (Guide, Focus, Email Dr. Kim) and an
   integrated in-game RPG dialogue HUD. Controls: WASD / Arrows, click or tap anywhere, Esc to exit. */
(function(){
  'use strict';
  var TOWNS = [
    {
      id: 'highschool', name: 'High School', shortName: 'High School', sub: 'Prospective Undergrad',
      x: 205, y: 140, exitX: 205, exitY: 226,
      col: '#c94a38', bg: '#f9ece8', dark: false,
      floor: '#efe6d5', accentFloor: '#d4745f', wall: '#a83c2f',
      stNames: ['PVFA Kiosk', 'Focus Board', 'Dr. Kim Mailbox'],
      line: 'Start with 1–2 small playable prototypes and explore Visualization or the Game Design Minor at Texas A&M.',
      links: [
        {text: 'B.S. in Visualization ↗', url: 'https://pvfa.tamu.edu/academics/visualization-program/b-s-in-visualization/'},
        {text: 'Game Design Minor ↗', url: 'https://pvfa.tamu.edu/academics/visualization-program/minor-in-game-design-and-development/'}
      ],
      tag: 'Prospective Undergrad',
      greet: 'Howdy Dr. Kim,\n\nI am a high school / prospective undergraduate student excited about game design at Texas A&M.'
    },
    {
      id: 'tamu', name: 'Texas A&M', shortName: 'Texas A&M', sub: 'Current Aggie Student',
      x: 755, y: 140, exitX: 755, exitY: 226,
      col: '#500000', bg: '#f5eae8', dark: false,
      floor: '#ece6d9', accentFloor: '#500000', wall: '#500000',
      stNames: ['Course Board', 'Focus Seal', 'Lab Postbox'],
      line: 'Take Dr. Kim\'s sequence (VIST 205, 305, 405, 386, 428/638, 487/CSCE 443) and share a playable build.',
      links: [
        {text: 'Game Design Minor ↗', url: 'https://pvfa.tamu.edu/academics/visualization-program/minor-in-game-design-and-development/'},
        {text: 'TAMU Game Developers ↗', url: 'https://getinvolved.tamu.edu/org/tagd'}
      ],
      tag: 'Current TAMU Student',
      greet: 'Howdy Dr. Kim,\n\nI am a current Texas A&M student (Major / Year: ___) interested in your game design courses and the Texas A&M Game Lab.'
    },
    {
      id: 'phd', name: 'Ph.D. City', shortName: 'Ph.D. City', sub: 'Prospective Ph.D. · VCIM',
      x: 205, y: 378, exitX: 205, exitY: 288,
      col: '#38bdf8', btnCol: '#3b5bdb', bg: '#eaeefa', dark: true,
      floor: '#111829', accentFloor: '#38bdf8', wall: '#1d2b4a',
      stNames: ['VCIM Portal', 'BCI Core', 'Direct Uplink'],
      line: 'Research serious games, digital therapeutics, XR, accessible BCI gaming, and AI in games via PVFA\'s VCIM Ph.D.',
      links: [
        {text: 'PVFA VCIM Ph.D. ↗', url: 'https://pvfa.tamu.edu/academics/visualization-program/ph-d-in-visual-computing-and-interactive-media/'},
        {text: 'Dr. Kim\'s Publications ↗', url: 'https://bryankim.org/#publications'}
      ],
      tag: 'Prospective Ph.D. (VCIM)',
      greet: 'Howdy Dr. Kim,\n\nI am exploring the Ph.D. in Visual Computing & Interactive Media (VCIM) at Texas A&M and would love to share my research interests.'
    },
    {
      id: 'collab', name: 'Collaborator Foundry', shortName: 'Foundry', sub: 'Faculty · Clinical · Industry',
      x: 755, y: 378, exitX: 755, exitY: 288,
      col: '#f59e0b', btnCol: '#d97706', bg: '#f9f0e2', dark: true,
      floor: '#211f1c', accentFloor: '#f59e0b', wall: '#322f2b',
      stNames: ['Prototype Bay', 'Domain Bench', 'Partner Dispatch'],
      line: 'Partner on working prototypes across health, aging, rehabilitation, education, XR, and AI.',
      links: [
        {text: 'Play All 8 Prototypes ↗', url: 'https://tamu.games/projects/'},
        {text: 'Dr. Bryan Kim ↗', url: 'https://bryankim.org/'}
      ],
      tag: 'Collaboration',
      greet: 'Howdy Dr. Kim,\n\nI am reaching out regarding a potential research or prototype collaboration with the Texas A&M Game Lab.'
    }
  ];

  var FOCUSES = ['Game Design & Dev', 'Think It Rover / BCI', 'Therapeutic Games', 'XR & Accessibility', 'Educational & AI'];
  var STATIONS = [
    {id: 'info', x: 195, y: 188},
    {id: 'focus', x: 480, y: 184},
    {id: 'mail', x: 765, y: 188}
  ];
  var EXIT_PAD = {x: 480, y: 298};

  function rr(ctx, x, y, w, h, r){
    if (ctx.roundRect) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); return; }
    ctx.beginPath();
    ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
  }

  function initRPG(rootEl, opts){
    if (!rootEl) return;
    opts = opts || {};
    var W = 960, H = 520;
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var canvas = rootEl.querySelector('.rpg-canvas');
    if (!canvas) return;
    var ctx = canvas.getContext('2d');
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = W * dpr; canvas.height = H * dpr;

    var exitBtn = rootEl.querySelector('.rpg-exit');
    var locEl = rootEl.querySelector('.rpg-loc');
    var warpsEl = rootEl.querySelector('.rpg-warps');
    var warpBtns = rootEl.querySelectorAll('[data-warp]');
    var countEl = rootEl.querySelector('.rpg-count');
    var dlg = rootEl.querySelector('.rpg-dlg');
    var tabBtns = rootEl.querySelectorAll('[data-st]');
    var panes = rootEl.querySelectorAll('[data-pane]');
    var focusBtns = rootEl.querySelectorAll('[data-rfocus]');

    var mode = 'overworld'; /* 'overworld' | 'town' */
    var currentTown = null, activeStation = 'info', focus = FOCUSES[0];
    var player = {x: W / 2, y: H / 2, vx: 0, vy: 0, step: 0};
    var target = null, keys = {}, visited = {}, rings = [], dust = [], t = 0;
    var hasMoved = false, exitGraceUntil = 0;
    var wipe = null; /* {phase:'in'|'out', p:0..1, cx, cy, col, onMid} */

    function updateCount(){
      var n = Object.keys(visited).length;
      if (countEl) countEl.textContent = n + '/4';
      warpBtns.forEach(function(b){ b.classList.toggle('is-visited', !!visited[b.dataset.warp]); });
    }

    function setStation(stId, pulse){
      activeStation = stId;
      tabBtns.forEach(function(b){ b.setAttribute('aria-selected', String(b.dataset.st === stId)); });
      panes.forEach(function(p){ p.hidden = p.dataset.pane !== stId; });
      if (pulse && currentTown) {
        var st = STATIONS.find(function(s){ return s.id === stId; });
        if (st) rings.push({x: st.x, y: st.y, r: 16, max: 78, col: currentTown.col, a: .95});
      }
    }

    function renderTownDialogue(){
      if (!currentTown || !dlg) return;
      dlg.style.setProperty('--tc', currentTown.col);
      rootEl.querySelector('.rpg-dlg-kicker').textContent = currentTown.sub;
      rootEl.querySelector('.rpg-dlg-name').textContent = currentTown.name;
      rootEl.querySelector('.rpg-c-line').textContent = currentTown.line;
      rootEl.querySelector('.rpg-c-links').innerHTML = currentTown.links.map(function(l){
        return '<a class="rpg-link-pill" href="' + l.url + '" target="_blank" rel="noopener">' + l.text + '</a>';
      }).join('');
      var subj = '[' + (opts.prefix || 'TAMU Game Lab') + ' · ' + currentTown.tag + ' · ' + focus + ']';
      var body = currentTown.greet + '\n\nFocus: ' + focus + '\nLink / Portfolio / CV: [optional]\n\nBest,\n[Your Name]';
      rootEl.querySelector('.rpg-c-subj').textContent = subj;
      rootEl.querySelector('.rpg-c-mail').href = 'mailto:bryankim@tamu.edu?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
      var cp = rootEl.querySelector('.rpg-c-copy');
      if (cp) cp.dataset.tpl = 'To: bryankim@tamu.edu\nSubject: ' + subj + '\n\n' + body;
    }

    function startWipe(cx, cy, col, onMid){
      if (reduce) { onMid(); return; }
      wipe = {phase: 'close', p: 0, cx: cx, cy: cy, col: col || '#500000', onMid: onMid};
    }

    function enterTown(tw){
      if (!tw || (wipe && wipe.phase === 'close')) return;
      hasMoved = true; target = null; keys = {};
      startWipe(tw.x, tw.y, tw.btnCol || tw.col, function(){
        mode = 'town';
        currentTown = tw;
        rootEl.setAttribute('data-scene', tw.id);
        player.x = 480; player.y = 250; player.vx = 0; player.vy = 0;
        rings = [{x: 480, y: 184, r: 18, max: 140, col: tw.col, a: .9}];
        dust = [];
        if (exitBtn) exitBtn.hidden = false;
        if (warpsEl) warpsEl.hidden = true;
        if (locEl) locEl.textContent = tw.name.toUpperCase() + ' · WALK TO ANY STATION';
        if (dlg) dlg.hidden = false;
        renderTownDialogue();
        setStation('info', false);
        if (!visited[tw.id]) {
          visited[tw.id] = 1;
          updateCount();
          if (opts.onDiscover) {
            var rect = canvas.getBoundingClientRect();
            opts.onDiscover(tw.id, rect.left + rect.width * .5, rect.top + rect.height * .35);
          }
        }
      });
    }

    function exitTown(){
      if (mode !== 'town' || (wipe && wipe.phase === 'close')) return;
      var from = currentTown;
      target = null; keys = {};
      startWipe(EXIT_PAD.x, EXIT_PAD.y, from ? (from.btnCol || from.col) : '#500000', function(){
        mode = 'overworld';
        currentTown = null;
        rootEl.setAttribute('data-scene', 'overworld');
        player.x = from ? from.exitX : W / 2;
        player.y = from ? from.exitY : H / 2;
        player.vx = 0; player.vy = 0;
        exitGraceUntil = performance.now() + 950;
        rings = [{x: player.x, y: player.y, r: 10, max: 55, col: '#500000', a: .7}];
        dust = [];
        if (exitBtn) exitBtn.hidden = true;
        if (warpsEl) warpsEl.hidden = false;
        if (locEl) locEl.textContent = 'OVERWORLD · GAME LAB HUB';
        if (dlg) dlg.hidden = true;
      });
    }

    /* HUD controls */
    if (exitBtn) exitBtn.addEventListener('click', exitTown);
    warpBtns.forEach(function(b){
      b.addEventListener('click', function(){
        var tw = TOWNS.find(function(x){ return x.id === b.dataset.warp; });
        if (tw) enterTown(tw);
      });
    });
    tabBtns.forEach(function(b){
      b.addEventListener('click', function(){
        var stId = b.dataset.st;
        setStation(stId, true);
        var st = STATIONS.find(function(s){ return s.id === stId; });
        if (st && mode === 'town') {
          target = {x: st.x, y: st.y + 42, station: stId};
          if (reduce) { player.x = target.x; player.y = target.y; target = null; }
        }
      });
    });
    focusBtns.forEach(function(b){
      b.addEventListener('click', function(){
        focus = b.dataset.rfocus;
        focusBtns.forEach(function(x){ x.setAttribute('aria-pressed', String(x === b)); });
        renderTownDialogue();
        if (currentTown) rings.push({x: 480, y: 202, r: 14, max: 110, col: currentTown.col, a: 1});
      });
    });
    var cpBtn = rootEl.querySelector('.rpg-c-copy');
    if (cpBtn) cpBtn.addEventListener('click', function(){
      var txt = cpBtn.dataset.tpl || '';
      var done = function(){ cpBtn.textContent = 'Copied!'; setTimeout(function(){ cpBtn.textContent = 'Copy Template'; }, 1800); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, done); else done();
    });

    /* Click / tap directly on canvas */
    canvas.addEventListener('pointerdown', function(e){
      if (wipe) return;
      var r = canvas.getBoundingClientRect();
      var mx = (e.clientX - r.left) / r.width * W;
      var my = (e.clientY - r.top) / r.height * H;
      hasMoved = true;
      canvas.focus({preventScroll:true});

      if (mode === 'overworld') {
        var hit = TOWNS.find(function(tw){ return Math.hypot(mx - tw.x, my - tw.y) < 96; });
        if (hit) {
          target = {x: hit.x, y: hit.y + 8, enter: hit};
          rings.push({x: hit.x, y: hit.y, r: 10, max: 60, col: hit.btnCol || hit.col, a: .9});
          if (reduce) enterTown(hit);
        } else {
          target = {x: Math.max(42, Math.min(W - 42, mx)), y: Math.max(42, Math.min(H - 42, my))};
          rings.push({x: mx, y: my, r: 6, max: 32, col: '#500000', a: .7});
          if (reduce) { player.x = target.x; player.y = target.y; target = null; }
        }
      } else {
        /* Inside town: check exit pad or 3 stations */
        if (Math.hypot(mx - EXIT_PAD.x, my - EXIT_PAD.y) < 52) {
          target = {x: EXIT_PAD.x, y: EXIT_PAD.y, exit: true};
          rings.push({x: EXIT_PAD.x, y: EXIT_PAD.y, r: 8, max: 44, col: currentTown.col, a: .85});
          if (reduce) exitTown();
          return;
        }
        var stHit = STATIONS.find(function(st){ return Math.hypot(mx - st.x, my - st.y) < 76; });
        if (stHit) {
          setStation(stHit.id, true);
          target = {x: stHit.x, y: stHit.y + 42, station: stHit.id};
          if (reduce) { player.x = target.x; player.y = target.y; target = null; }
        } else {
          var cy = Math.max(115, Math.min(340, my));
          var cx = Math.max(70, Math.min(W - 70, mx));
          target = {x: cx, y: cy};
          rings.push({x: cx, y: cy, r: 5, max: 28, col: currentTown.col, a: .7});
          if (reduce) { player.x = cx; player.y = cy; target = null; }
        }
      }
    });

    /* WASD + Arrows + Esc */
    function isInView(){
      var r = canvas.getBoundingClientRect();
      return r.top < window.innerHeight && r.bottom > 0 && r.width > 0 && r.height > 0;
    }
    window.addEventListener('keydown', function(e){
      if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      if (e.key === 'Escape' && mode === 'town' && isInView()) { exitTown(); return; }
      var k = e.key.toLowerCase();
      var isWasd = k === 'w' || k === 'a' || k === 's' || k === 'd';
      var isArrow = k === 'arrowup' || k === 'arrowdown' || k === 'arrowleft' || k === 'arrowright';
      if (!isWasd && !isArrow) return;
      if (isArrow && !rootEl.contains(document.activeElement)) return;
      if (!isInView()) return;
      if (isArrow) e.preventDefault();
      hasMoved = true;
      keys[k] = true; target = null;
    });
    window.addEventListener('keyup', function(e){ keys[e.key.toLowerCase()] = false; });

    /* ---------- Drawing Overworld Towns ---------- */
    function drawOverworldTown(tw){
      var x = tw.x, y = tw.y, vis = !!visited[tw.id], near = Math.hypot(player.x - x, player.y - y) < 125;
      var col = tw.btnCol || tw.col;
      ctx.save();
      ctx.fillStyle = tw.bg;
      ctx.strokeStyle = near ? col : (vis ? col : 'rgba(27,26,25,.18)');
      ctx.lineWidth = near ? 3.5 : 1.8;
      ctx.beginPath(); ctx.ellipse(x, y + 6, 98, 60, 0, 0, 6.28); ctx.fill(); ctx.stroke();

      if (near) {
        ctx.strokeStyle = col; ctx.globalAlpha = .3 + Math.sin(t * 5) * .15; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.ellipse(x, y + 6, 108, 67, 0, 0, 6.28); ctx.stroke();
        ctx.globalAlpha = 1;
      }

      if (tw.id === 'highschool') {
        ctx.strokeStyle = '#d4745f'; ctx.lineWidth = 5.5;
        ctx.beginPath(); ctx.ellipse(x - 54, y + 12, 23, 14, 0, 0, 6.28); ctx.stroke();
        ctx.fillStyle = '#7da669';
        ctx.beginPath(); ctx.ellipse(x - 54, y + 12, 18, 9, 0, 0, 6.28); ctx.fill();
        ctx.fillStyle = 'rgba(0,0,0,.12)'; ctx.fillRect(x - 20, y + 11, 60, 12);
        ctx.fillStyle = '#b94435'; ctx.fillRect(x - 22, y - 16, 58, 30);
        ctx.fillStyle = '#3c3a39';
        ctx.beginPath(); ctx.moveTo(x - 29, y - 16); ctx.lineTo(x + 7, y - 39); ctx.lineTo(x + 43, y - 16); ctx.closePath(); ctx.fill();
        ctx.fillStyle = '#f5f2ea'; ctx.fillRect(x, y - 49, 14, 13);
        ctx.fillStyle = '#500000';
        ctx.beginPath(); ctx.moveTo(x - 2, y - 49); ctx.lineTo(x + 7, y - 59); ctx.lineTo(x + 16, y - 49); ctx.closePath(); ctx.fill();
        ctx.fillStyle = '#fef3c7';
        [-14, 18].forEach(function(ox){ ctx.fillRect(x + ox, y - 9, 10, 10); });
        ctx.fillStyle = '#4a261d'; ctx.fillRect(x + 2, y - 2, 10, 16);
        ctx.fillStyle = '#f2b21c'; rr(ctx, x + 41, y + 12, 26, 12, 3); ctx.fill();
        ctx.fillStyle = '#242322'; ctx.fillRect(x + 44, y + 14.5, 18, 4.5);
      } else if (tw.id === 'tamu') {
        ctx.fillStyle = '#5e824d';
        [[-56, 10], [56, 11], [-46, -24]].forEach(function(tr){ ctx.beginPath(); ctx.arc(x + tr[0], y + tr[1], 14, 0, 6.28); ctx.fill(); });
        ctx.fillStyle = 'rgba(0,0,0,.14)'; ctx.fillRect(x - 36, y + 11, 72, 12);
        ctx.fillStyle = '#ede8dc'; ctx.fillRect(x - 34, y - 15, 68, 29);
        ctx.fillStyle = '#500000'; ctx.fillRect(x - 36, y - 20, 72, 6);
        ctx.fillStyle = '#ffffff';
        for (var c = -25; c <= 25; c += 12.5) ctx.fillRect(x + c - 2, y - 12, 4.5, 24);
        ctx.fillStyle = '#d4d0c7'; ctx.beginPath(); ctx.arc(x, y - 20, 21, Math.PI, 0); ctx.fill();
        ctx.strokeStyle = '#500000'; ctx.lineWidth = 2.2; ctx.stroke();
        ctx.fillStyle = '#500000'; ctx.fillRect(x - 1.5, y - 50, 3, 11);
        ctx.fillStyle = '#500000'; ctx.fillRect(x + 44, y - 28, 2.5, 36);
        ctx.beginPath(); ctx.moveTo(x + 46.5, y - 28); ctx.lineTo(x + 62, y - 23 + Math.sin(t * 4) * 2.2); ctx.lineTo(x + 46.5, y - 18); ctx.fill();
      } else if (tw.id === 'phd') {
        ctx.fillStyle = '#192036';
        ctx.fillRect(x - 50, y - 36, 22, 50);
        ctx.fillRect(x + 28, y - 44, 24, 58);
        ctx.fillRect(x - 24, y - 26, 17, 40);
        ctx.fillStyle = '#38bdf8';
        for (var wy = -30; wy <= 4; wy += 9) { ctx.fillRect(x - 45, y + wy, 12, 3); ctx.fillRect(x + 33, y + wy - 6, 14, 3); }
        var grd = ctx.createRadialGradient(x + 4, y - 2, 4, x + 4, y + 6, 25);
        grd.addColorStop(0, '#93c5fd'); grd.addColorStop(1, '#3b5bdb');
        ctx.fillStyle = grd; ctx.beginPath(); ctx.arc(x + 4, y + 10, 23, Math.PI, 0); ctx.fill();
        ctx.strokeStyle = '#e0f2fe'; ctx.lineWidth = 1.4; ctx.stroke();
        ctx.save(); ctx.translate(x + 4, y - 21);
        ctx.strokeStyle = 'rgba(56,189,248,.9)'; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.ellipse(0, 0, 34, 10, Math.sin(t * 1.4) * .16, 0, 6.28); ctx.stroke();
        ctx.fillStyle = '#f2b21c'; ctx.beginPath(); ctx.arc(Math.cos(t * 2.2) * 34, Math.sin(t * 2.2) * 10, 4.5, 0, 6.28); ctx.fill();
        ctx.restore();
      } else if (tw.id === 'collab') {
        ctx.fillStyle = 'rgba(0,0,0,.13)'; ctx.fillRect(x - 50, y + 13, 98, 10);
        ctx.fillStyle = '#32302d'; ctx.fillRect(x - 50, y - 11, 70, 27);
        for (var s = 0; s < 3; s++) {
          var sx = x - 50 + s * 23;
          ctx.fillStyle = '#4e4b46';
          ctx.beginPath(); ctx.moveTo(sx, y - 11); ctx.lineTo(sx + 17, y - 26); ctx.lineTo(sx + 23, y - 11); ctx.closePath(); ctx.fill();
          ctx.fillStyle = '#ffa826'; ctx.fillRect(sx + 15.5, y - 24, 4.5, 13);
        }
        ctx.strokeStyle = '#d97706'; ctx.lineWidth = 3.2;
        ctx.beginPath(); ctx.moveTo(x + 36, y + 16); ctx.lineTo(x + 36, y - 36); ctx.stroke();
        var swing = Math.sin(t * 1.2) * 15;
        ctx.beginPath(); ctx.moveTo(x + 15, y - 32); ctx.lineTo(x + 58 + swing * .4, y - 32); ctx.stroke();
        ctx.strokeStyle = '#1b1a19'; ctx.lineWidth = 1.6;
        ctx.beginPath(); ctx.moveTo(x + 51 + swing * .3, y - 32); ctx.lineTo(x + 51 + swing * .3, y - 12); ctx.stroke();
        ctx.fillStyle = '#ffa826'; ctx.fillRect(x + 45.5 + swing * .3, y - 12, 11, 9);
      }

      /* Town pill label cleanly below plaza */
      ctx.font = '700 14px "Oswald","Arial Narrow",sans-serif';
      var lbl = (vis ? '✓ ' : '') + tw.name.toUpperCase();
      var twW = ctx.measureText(lbl).width + 26;
      ctx.fillStyle = near ? col : '#1b1a19';
      rr(ctx, x - twW / 2, y + 40, twW, 25, 5); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText(lbl, x, y + 53);
      ctx.restore();
    }

    /* ---------- Drawing Unique Town Interiors ---------- */
    function drawTownInterior(tw){
      ctx.save();
      /* Ground & architectural backdrop */
      ctx.fillStyle = tw.floor; ctx.fillRect(0, 0, W, H);

      if (tw.id === 'highschool') {
        /* Sunlit quad grass borders + brick courtyard + school facade top */
        ctx.fillStyle = '#cde0bd'; ctx.fillRect(0, 0, W, H);
        ctx.fillStyle = '#f3ebdc'; rr(ctx, 54, 96, W - 108, 240, 18); ctx.fill();
        ctx.strokeStyle = '#d4745f'; ctx.lineWidth = 3; ctx.stroke();
        /* Subtle brick walkway pavers */
        ctx.fillStyle = 'rgba(185,68,53,.09)';
        for (var bx = 90; bx < W - 90; bx += 42) ctx.fillRect(bx, 206, 24, 14);
        /* Top brick schoolhouse wall + arched windows (clear of central banner) */
        ctx.fillStyle = '#b94435'; ctx.fillRect(0, 0, W, 94);
        ctx.fillStyle = '#3c3a39'; ctx.fillRect(0, 86, W, 10);
        [72, 162, 252, 666, 756, 846].forEach(function(wx){
          ctx.fillStyle = '#fef3c7'; rr(ctx, wx, 24, 42, 46, 6); ctx.fill();
          ctx.strokeStyle = '#7c2d23'; ctx.lineWidth = 3; ctx.stroke();
        });
        /* Central school banner */
        ctx.fillStyle = '#500000'; rr(ctx, 355, 22, 250, 46, 6); ctx.fill();
        ctx.fillStyle = '#fff'; ctx.font = '700 18px "Oswald",sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('HIGH SCHOOL QUAD', 480, 46);
      } else if (tw.id === 'tamu') {
        /* Aggie limestone plaza + maroon runner + Academic Building rotunda colonnade */
        ctx.fillStyle = '#e7e1d4'; ctx.fillRect(0, 0, W, H);
        ctx.strokeStyle = 'rgba(80,0,0,.1)'; ctx.lineWidth = 1.5;
        for (var tx = 0; tx < W; tx += 48) { ctx.beginPath(); ctx.moveTo(tx, 96); ctx.lineTo(tx, H); ctx.stroke(); }
        for (var ty = 96; ty < H; ty += 48) { ctx.beginPath(); ctx.moveTo(0, ty); ctx.lineTo(W, ty); ctx.stroke(); }
        /* Century oaks on far edges */
        ctx.fillStyle = '#587c47';
        [[46, 150], [34, 275], [914, 150], [926, 275]].forEach(function(tr){ ctx.beginPath(); ctx.arc(tr[0], tr[1], 34, 0, 6.28); ctx.fill(); });
        /* Maroon carpet paths to the 3 stations */
        ctx.fillStyle = 'rgba(80,0,0,.1)';
        ctx.fillRect(452, 210, 56, 136); ctx.fillRect(195, 225, 570, 24);
        /* Academic colonnade wall */
        ctx.fillStyle = '#f5f1e7'; ctx.fillRect(0, 0, W, 96);
        ctx.fillStyle = '#500000'; ctx.fillRect(0, 0, W, 16); ctx.fillRect(0, 86, W, 10);
        for (var cx = 76; cx < W - 40; cx += 88) {
          ctx.fillStyle = '#fff'; ctx.fillRect(cx, 16, 14, 70);
          ctx.fillStyle = 'rgba(0,0,0,.08)'; ctx.fillRect(cx + 14, 16, 4, 70);
        }
        /* Central maroon crest */
        ctx.fillStyle = '#500000'; rr(ctx, 355, 26, 250, 44, 6); ctx.fill();
        ctx.fillStyle = '#fff'; ctx.font = '700 18px "Oswald",sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('TEXAS A&M PLAZA', 480, 49);
      } else if (tw.id === 'phd') {
        /* Sci-fi dark glass cyber-research atrium + glowing cyan grid + spinning holographic dome */
        var sky = ctx.createLinearGradient(0, 0, 0, H);
        sky.addColorStop(0, '#0a1020'); sky.addColorStop(1, '#121c34');
        ctx.fillStyle = sky; ctx.fillRect(0, 0, W, H);
        /* Glowing cyan floor perspective grid */
        ctx.strokeStyle = 'rgba(56,189,248,.16)'; ctx.lineWidth = 1;
        for (var px = 0; px < W; px += 48) { ctx.beginPath(); ctx.moveTo(px, 98); ctx.lineTo(px, H); ctx.stroke(); }
        for (var py = 98; py < H; py += 42) { ctx.beginPath(); ctx.moveTo(0, py); ctx.lineTo(W, py); ctx.stroke(); }
        /* Skyline glass facade at top */
        ctx.fillStyle = '#0e172c'; ctx.fillRect(0, 0, W, 98);
        ctx.fillStyle = '#38bdf8'; ctx.fillRect(0, 95, W, 3);
        [60, 140, 230, 690, 780, 860].forEach(function(bx, idx){
          ctx.fillStyle = '#1b2948'; ctx.fillRect(bx, 18 + (idx % 2) * 14, 48, 77 - (idx % 2) * 14);
          ctx.fillStyle = 'rgba(56,189,248,.65)';
          for (var ry = 28; ry < 86; ry += 14) ctx.fillRect(bx + 8, ry, 32, 3);
        });
        /* Central glowing holographic dome + orbiting rings */
        var dg = ctx.createRadialGradient(480, 88, 8, 480, 96, 86);
        dg.addColorStop(0, 'rgba(125,211,252,.7)'); dg.addColorStop(1, 'rgba(59,91,219,0)');
        ctx.fillStyle = dg; ctx.beginPath(); ctx.arc(480, 96, 86, Math.PI, 0); ctx.fill();
        ctx.save(); ctx.translate(480, 48);
        ctx.strokeStyle = 'rgba(56,189,248,.75)'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.ellipse(0, 0, 96, 18, Math.sin(t * 1.1) * .1, 0, 6.28); ctx.stroke();
        ctx.fillStyle = '#f2b21c'; ctx.beginPath(); ctx.arc(Math.cos(t * 2.1) * 96, Math.sin(t * 2.1) * 18, 4.5, 0, 6.28); ctx.fill();
        ctx.restore();
        ctx.fillStyle = '#e0f2fe'; ctx.font = '700 18px "Oswald",sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('PH.D. CITY · VCIM CORE', 480, 50);
      } else if (tw.id === 'collab') {
        /* Minimalist Industrial Foundry: concrete floor + sawtooth amber sunlight shafts + overhead gantry */
        ctx.fillStyle = '#24221f'; ctx.fillRect(0, 0, W, H);
        /* Poured concrete floor slabs */
        ctx.strokeStyle = 'rgba(255,255,255,.06)'; ctx.lineWidth = 1.5;
        for (var fx = 0; fx < W; fx += 80) { ctx.beginPath(); ctx.moveTo(fx, 96); ctx.lineTo(fx, H); ctx.stroke(); }
        for (var fy = 96; fy < H; fy += 80) { ctx.beginPath(); ctx.moveTo(0, fy); ctx.lineTo(W, fy); ctx.stroke(); }
        /* Warm amber light shafts across concrete */
        [150, 440, 730].forEach(function(lx){
          var lg = ctx.createLinearGradient(lx, 96, lx + 70, 340);
          lg.addColorStop(0, 'rgba(245,158,11,.15)'); lg.addColorStop(1, 'rgba(245,158,11,0)');
          ctx.fillStyle = lg;
          ctx.beginPath(); ctx.moveTo(lx, 96); ctx.lineTo(lx + 110, 96); ctx.lineTo(lx + 150, 340); ctx.lineTo(lx + 40, 340); ctx.closePath(); ctx.fill();
        });
        /* Industrial steel & sawtooth skylight top wall */
        ctx.fillStyle = '#181614'; ctx.fillRect(0, 0, W, 94);
        ctx.fillStyle = '#f59e0b'; ctx.fillRect(0, 92, W, 4);
        /* Moving overhead steel gantry trolley */
        var craneX = 480 + Math.sin(t * .85) * 260;
        ctx.fillStyle = '#3f3b36'; ctx.fillRect(0, 14, W, 8);
        ctx.fillStyle = '#f59e0b'; ctx.fillRect(craneX - 24, 10, 48, 16);
        ctx.strokeStyle = '#9ca3af'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(craneX, 26); ctx.lineTo(craneX, 50); ctx.stroke();
        ctx.fillStyle = '#f5f0e6'; ctx.font = '700 18px "Oswald",sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('COLLABORATOR FOUNDRY', 480, 58);
      }

      /* Draw 3 interactive stations across the town square */
      STATIONS.forEach(function(st, idx){
        var isOn = activeStation === st.id;
        var col = tw.col;
        ctx.save();
        /* Floor pad */
        ctx.fillStyle = tw.dark ? (isOn ? 'rgba(255,255,255,.11)' : 'rgba(255,255,255,.04)') : (isOn ? 'rgba(80,0,0,.09)' : 'rgba(27,26,25,.05)');
        ctx.strokeStyle = isOn ? col : (tw.dark ? 'rgba(255,255,255,.2)' : 'rgba(27,26,25,.18)');
        ctx.lineWidth = isOn ? 3 : 1.5;
        ctx.beginPath(); ctx.ellipse(st.x, st.y + 8, 66, 36, 0, 0, 6.28); ctx.fill(); ctx.stroke();

        if (isOn) {
          ctx.strokeStyle = col; ctx.globalAlpha = .35 + Math.sin(t * 4.5) * .18; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.ellipse(st.x, st.y + 8, 74, 42, 0, 0, 6.28); ctx.stroke();
          ctx.globalAlpha = 1;
        }

        /* Station icon/prop */
        if (idx === 0) {
          /* Left: Guide / Links Kiosk */
          ctx.fillStyle = tw.dark ? '#1e293b' : '#fff'; ctx.strokeStyle = col; ctx.lineWidth = 2.5;
          rr(ctx, st.x - 24, st.y - 26, 48, 34, 6); ctx.fill(); ctx.stroke();
          ctx.fillStyle = col; ctx.fillRect(st.x - 15, st.y - 17, 30, 4); ctx.fillRect(st.x - 15, st.y - 9, 22, 4); ctx.fillRect(st.x - 15, st.y - 1, 26, 4);
          ctx.fillStyle = tw.dark ? '#64748b' : '#363532'; ctx.fillRect(st.x - 3, st.y + 8, 6, 12);
        } else if (idx === 1) {
          /* Center: Focus Pedestal / Beacon */
          ctx.fillStyle = tw.dark ? '#172554' : '#f5f2ea'; ctx.strokeStyle = col; ctx.lineWidth = 2.5;
          ctx.beginPath(); ctx.arc(st.x, st.y - 8, 22, 0, 6.28); ctx.fill(); ctx.stroke();
          ctx.fillStyle = col;
          ctx.save(); ctx.translate(st.x, st.y - 8); ctx.rotate(t * 1.4);
          ctx.fillRect(-7, -7, 14, 14);
          ctx.restore();
        } else {
          /* Right: Email Dr. Kim Mailbox */
          ctx.fillStyle = col;
          rr(ctx, st.x - 24, st.y - 24, 48, 32, 6); ctx.fill();
          ctx.strokeStyle = '#fff'; ctx.lineWidth = 2.2;
          ctx.beginPath(); ctx.moveTo(st.x - 20, st.y - 20); ctx.lineTo(st.x, st.y - 6); ctx.lineTo(st.x + 20, st.y - 20); ctx.stroke();
          ctx.fillStyle = tw.dark ? '#94a3b8' : '#363532'; ctx.fillRect(st.x - 3, st.y + 8, 6, 12);
        }

        /* Crisp station label pill */
        ctx.font = '700 12.5px "Oswald","Arial Narrow",sans-serif';
        var slbl = tw.stNames[idx].toUpperCase();
        var sw = ctx.measureText(slbl).width + 20;
        ctx.fillStyle = isOn ? col : (tw.dark ? '#0f172a' : '#1b1a19');
        rr(ctx, st.x - sw / 2, st.y + 26, sw, 22, 4); ctx.fill();
        ctx.fillStyle = (isOn && tw.dark) ? '#0b101b' : '#fff';
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(slbl, st.x, st.y + 37.5);
        ctx.restore();
      });

      /* South Exit Mat */
      ctx.save();
      ctx.fillStyle = tw.dark ? 'rgba(255,255,255,.1)' : 'rgba(80,0,0,.1)';
      ctx.strokeStyle = tw.col; ctx.lineWidth = 2; ctx.setLineDash([5, 4]);
      rr(ctx, EXIT_PAD.x - 58, EXIT_PAD.y - 16, 116, 28, 14); ctx.fill(); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = tw.dark ? '#f8fafc' : '#500000';
      ctx.font = '700 12px "Oswald",sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('▼ EXIT TO MAP', EXIT_PAD.x, EXIT_PAD.y - 1.5);
      ctx.restore();

      ctx.restore();
    }

    function drawPlayer(moving){
      var bob = moving ? Math.abs(Math.sin(player.step)) * 4.5 : Math.sin(t * 2.6) * 1.4;
      ctx.fillStyle = 'rgba(0,0,0,.26)';
      ctx.beginPath(); ctx.ellipse(player.x, player.y + 13, 12, 5, 0, 0, 6.28); ctx.fill();
      ctx.fillStyle = '#500000';
      rr(ctx, player.x - 8.5, player.y - 6 - bob, 17, 17, 5); ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 1.2; ctx.stroke();
      ctx.fillStyle = '#f5e4d3';
      ctx.beginPath(); ctx.arc(player.x, player.y - 11.5 - bob, 9, 0, 6.28); ctx.fill();
      /* Aggie maroon cap */
      ctx.fillStyle = '#500000';
      ctx.beginPath(); ctx.arc(player.x, player.y - 13.5 - bob, 9.2, Math.PI, 0); ctx.fill();
      ctx.fillRect(player.x - 10.5, player.y - 14.5 - bob, 21, 3);
      /* Eyes */
      ctx.fillStyle = '#1b1a19';
      ctx.fillRect(player.x - 3.6, player.y - 11.5 - bob, 2.2, 2.6);
      ctx.fillRect(player.x + 1.6, player.y - 11.5 - bob, 2.2, 2.6);
    }

    function draw(now){
      t = now * 0.001;

      /* Iris transition animation */
      if (wipe) {
        wipe.p += 0.075;
        if (wipe.phase === 'close' && wipe.p >= 1) {
          wipe.onMid();
          wipe.phase = 'open'; wipe.p = 0; wipe.cx = W / 2; wipe.cy = H * .44;
        } else if (wipe.phase === 'open' && wipe.p >= 1) {
          wipe = null;
        }
      }

      /* Physics step */
      var dx = 0, dy = 0, spd = 4.2;
      if (!wipe) {
        if (keys['w'] || keys['arrowup']) dy -= 1;
        if (keys['s'] || keys['arrowdown']) dy += 1;
        if (keys['a'] || keys['arrowleft']) dx -= 1;
        if (keys['d'] || keys['arrowright']) dx += 1;
      }
      if (dx || dy) {
        var len = Math.hypot(dx, dy);
        player.vx = (dx / len) * spd; player.vy = (dy / len) * spd;
      } else if (target && !wipe) {
        var tx = target.x - player.x, ty = target.y - player.y, dist = Math.hypot(tx, ty);
        if (dist < 8) {
          player.x = target.x; player.y = target.y; player.vx = 0; player.vy = 0;
          var reached = target; target = null;
          if (reached.enter) enterTown(reached.enter);
          else if (reached.exit) exitTown();
          else if (reached.station) setStation(reached.station, true);
        } else {
          player.vx = (tx / dist) * (spd * 1.6); player.vy = (ty / dist) * (spd * 1.6);
        }
      } else { player.vx *= .7; player.vy *= .7; }

      var minY = mode === 'town' ? 114 : 38, maxY = mode === 'town' ? 344 : H - 38;
      var minX = mode === 'town' ? 66 : 38, maxX = mode === 'town' ? W - 66 : W - 38;
      player.x = Math.max(minX, Math.min(maxX, player.x + player.vx));
      player.y = Math.max(minY, Math.min(maxY, player.y + player.vy));
      var moving = Math.hypot(player.vx, player.vy) > .45;

      if (moving && !wipe) {
        player.step += 0.25;
        if (Math.random() < .26) dust.push({x: player.x, y: player.y + 11, a: .55, r: 3});
        if (mode === 'overworld' && now > exitGraceUntil) {
          var hitTown = TOWNS.find(function(tw){ return Math.hypot(player.x - tw.x, player.y - tw.y) < 76; });
          if (hitTown) enterTown(hitTown);
        } else if (mode === 'town') {
          if (Math.hypot(player.x - EXIT_PAD.x, player.y - EXIT_PAD.y) < 30 && (dy > 0 || (target && target.exit))) {
            exitTown();
          } else {
            var nearSt = STATIONS.find(function(st){ return Math.hypot(player.x - st.x, player.y - st.y) < 68; });
            if (nearSt && activeStation !== nearSt.id) setStation(nearSt.id, true);
          }
        }
      }

      /* Render Scene */
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      if (mode === 'overworld') {
        ctx.fillStyle = '#f5f2ea'; ctx.fillRect(0, 0, W, H);
        ctx.fillStyle = 'rgba(27,26,25,.08)';
        for (var gx = 20; gx < W; gx += 28) for (var gy = 20; gy < H; gy += 28) ctx.fillRect(gx, gy, 2, 2);

        /* Transit roads */
        TOWNS.forEach(function(tw){
          var col = tw.btnCol || tw.col;
          ctx.strokeStyle = 'rgba(27,26,25,.11)'; ctx.lineWidth = 14; ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(W / 2, H / 2); ctx.quadraticCurveTo(W / 2, tw.y, tw.x, tw.y); ctx.stroke();
          ctx.strokeStyle = visited[tw.id] ? col : 'rgba(80,0,0,.22)';
          ctx.lineWidth = visited[tw.id] ? 3.5 : 2.5; ctx.setLineDash([7, 7]);
          ctx.beginPath(); ctx.moveTo(W / 2, H / 2); ctx.quadraticCurveTo(W / 2, tw.y, tw.x, tw.y); ctx.stroke();
          ctx.setLineDash([]);
        });

        /* Central Hub */
        ctx.fillStyle = '#fff'; ctx.strokeStyle = '#500000'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(W / 2, H / 2, 36, 0, 6.28); ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#500000'; ctx.font = '700 11.5px "Oswald",sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('GAME LAB', W / 2, H / 2 - 5);
        ctx.fillStyle = '#636059'; ctx.font = '600 9.5px sans-serif'; ctx.fillText('HUB', W / 2, H / 2 + 10);

        TOWNS.forEach(drawOverworldTown);
      } else if (currentTown) {
        drawTownInterior(currentTown);
      }

      /* Arrival rings */
      for (var i = rings.length - 1; i >= 0; i--) {
        var rg = rings[i]; rg.r += 3.8; rg.a -= .034;
        if (rg.a <= 0) { rings.splice(i, 1); continue; }
        ctx.strokeStyle = rg.col; ctx.globalAlpha = rg.a; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(rg.x, rg.y, rg.r, 0, 6.28); ctx.stroke();
        ctx.globalAlpha = 1;
      }

      /* Footstep dust */
      for (var j = dust.length - 1; j >= 0; j--) {
        var ds = dust[j]; ds.a -= .03; ds.r += .15;
        if (ds.a <= 0) { dust.splice(j, 1); continue; }
        ctx.fillStyle = (mode === 'town' && currentTown && currentTown.dark) ? 'rgba(255,255,255,' + (ds.a * .35) + ')' : 'rgba(80,0,0,' + (ds.a * .32) + ')';
        ctx.beginPath(); ctx.arc(ds.x, ds.y, ds.r, 0, 6.28); ctx.fill();
      }

      drawPlayer(moving);

      /* Starter prompt in overworld */
      if (mode === 'overworld' && !hasMoved) {
        var hy = player.y - 44 + Math.sin(t * 3.2) * 3;
        ctx.font = '700 12px "Oswald","Arial Narrow",sans-serif';
        var hint = 'WALK OR TAP A TOWN TO ENTER';
        var hw = ctx.measureText(hint).width + 22;
        ctx.fillStyle = '#1b1a19'; rr(ctx, player.x - hw / 2, hy - 12, hw, 24, 12); ctx.fill();
        ctx.fillStyle = '#ffa826'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(hint, player.x, hy + 0.5);
      }

      /* Circular iris transition overlay */
      if (wipe) {
        var maxR = Math.hypot(W, H) * .78;
        var rad = wipe.phase === 'close' ? maxR * (1 - wipe.p * wipe.p) : maxR * Math.sqrt(wipe.p);
        ctx.save();
        ctx.fillStyle = '#141210';
        ctx.beginPath();
        ctx.rect(0, 0, W, H);
        ctx.arc(wipe.cx, wipe.cy, Math.max(0, rad), 0, 6.28, true);
        ctx.fill('evenodd');
        ctx.strokeStyle = wipe.col; ctx.lineWidth = 4;
        ctx.beginPath(); ctx.arc(wipe.cx, wipe.cy, Math.max(0, rad), 0, 6.28); ctx.stroke();
        ctx.restore();
      }

      requestAnimationFrame(draw);
    }
    updateCount();
    requestAnimationFrame(draw);
  }

  window.initTamuRPG = initRPG;
  document.addEventListener('DOMContentLoaded', function(){
    document.querySelectorAll('[data-rpg]').forEach(function(el){
      if (el.dataset.rpgManual === '1') return;
      initRPG(el, {prefix: el.dataset.rpgPrefix || 'TAMU Game Lab'});
    });
  });
})();
