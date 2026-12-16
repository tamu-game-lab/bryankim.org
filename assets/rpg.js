/* Dual-Mode Interactive "Choose Your Path" Experience (V7):
   1) RPG — CC0 Kenney isometric 4-town hub with 5 switchable character styles
      (3D Stylized Aggie Explorer, 3D Mini Gamer, 8-Dir Campus Cruiser, Urban Citizen, Studio Pawn)
      and circular iris transitions into each district plaza.
   2) Spatial AR (Webcam) — Two-Hand Rhythm-Arcade Interface:
      - Live mirrored webcam centered so you see yourself clearly.
      - Tracks Left & Right Thumb (4), Index (8), Middle (12) fingers via MediaPipe (2 hands, 100% local).
      - Top finger-status indicators above each curved wheel; unlocks only once BOTH hands are tracked.
      - Rotate Left Hand -> rotates Left Sector wheel; Rotate Right Hand -> rotates Right Interest wheel.
      - Bring both hands close together while holding rotation -> locks wheels, counts 3-2-1, and hovers
        the matched external links + pre-filled email launch card!
      - Includes full Interactive Sim (No Camera) mode so every visitor can try the exact gesture flow. */
(function(){
  'use strict';

  var ATLAS_RECTS = {"lamp_y":[2,2,99,98],"fn_b3":[103,2,99,96],"ph_b3":[204,2,99,96],"wall_m1":[305,2,99,96],"fn_b1":[406,2,100,95],"fn_b2":[508,2,100,95],"fn_b4":[610,2,100,95],"tm_b1":[712,2,100,95],"tm_b2":[814,2,100,95],"tm_b3":[916,2,100,95],"tm_b4":[2,102,100,95],"hs_b1":[104,102,99,95],"hs_b2":[205,102,99,95],"hs_b3":[306,102,99,95],"hs_cafe":[407,102,99,95],"ph_b1":[508,102,99,95],"ph_b2":[609,102,99,95],"ph_b4":[710,102,99,95],"trees_x":[811,102,99,92],"trees_y":[912,102,99,92],"lamp_x":[2,199,99,86],"tree1":[103,199,99,85],"lawn_y":[204,199,100,76],"wall_m2":[306,199,100,76],"xwalk_y":[408,199,100,76],"cross":[510,199,99,76],"cross2":[611,199,99,76],"curb":[712,199,99,76],"fount":[813,199,99,76],"lawn_x":[914,199,99,76],"plaza":[2,287,99,76],"pool":[103,287,99,76],"road_x":[204,287,99,76],"road_y":[305,287,99,76],"t_ne":[406,287,99,76],"t_nw":[507,287,99,76],"t_se":[608,287,99,76],"t_sw":[709,287,99,76],"xwalk_x":[810,287,99,76],"asph":[911,287,99,74],"dirt":[2,365,99,74],"gcross":[103,365,99,74],"grass":[204,365,99,74],"grass2":[305,365,99,74],"groad_x":[406,365,99,74],"groad_y":[507,365,99,74],"fn_up2":[608,365,75,64],"hs_up1":[685,365,75,64],"hs_up2":[762,365,75,64],"tm_up1":[839,365,75,64],"fn_up1":[916,365,74,64],"ph_up1":[2,441,74,64],"ph_up2":[78,441,74,64],"ph_up3":[154,441,74,64],"tm_up2":[230,441,74,64],"water":[306,441,99,62],"exp_3_1":[407,441,53,52],"exp_3_2":[462,441,53,52],"exp_3_3":[517,441,53,52],"exp_3_4":[572,441,53,52],"exp_7_1":[627,441,53,52],"exp_7_2":[682,441,53,52],"exp_7_3":[737,441,53,52],"exp_7_4":[792,441,53,52],"exp_0_1":[847,441,38,52],"exp_0_2":[887,441,38,52],"exp_0_3":[927,441,38,52],"exp_0_4":[967,441,38,52],"exp_2_1":[2,507,38,52],"exp_2_2":[42,507,38,52],"exp_2_3":[82,507,38,52],"exp_2_4":[122,507,38,52],"exp_4_1":[162,507,38,52],"exp_4_2":[202,507,38,52],"exp_4_3":[242,507,38,52],"exp_4_4":[282,507,38,52],"exp_6_1":[322,507,38,52],"exp_6_2":[362,507,38,52],"exp_6_3":[402,507,38,52],"exp_6_4":[442,507,38,52],"exp_3_0":[482,507,21,52],"exp_7_0":[505,507,20,52],"exp_2_0":[527,507,19,52],"exp_0_0":[548,507,18,52],"exp_4_0":[568,507,18,52],"exp_6_0":[588,507,18,52],"exp_1_0":[608,507,17,52],"exp_5_0":[627,507,17,52],"exp_1_1":[646,507,15,52],"exp_1_2":[663,507,15,52],"exp_1_3":[680,507,15,52],"exp_1_4":[697,507,15,52],"exp_5_1":[714,507,15,52],"exp_5_2":[731,507,15,52],"exp_5_3":[748,507,15,52],"exp_5_4":[765,507,15,52],"fn_rf1":[782,507,74,47],"fn_rf2":[858,507,74,46],"hs_rf2":[934,507,74,46],"tm_rf2":[2,561,74,46],"fn_rf3":[78,561,74,45],"hs_rf1":[154,561,74,45],"tm_rf1":[230,561,74,45],"mini_3_1":[306,561,43,44],"mini_3_2":[351,561,43,44],"mini_3_0":[396,561,40,44],"mini_7_0":[438,561,40,44],"mini_7_1":[480,561,39,44],"mini_7_2":[521,561,39,44],"mini_2_2":[562,561,38,44],"mini_4_1":[602,561,38,44],"mini_6_2":[642,561,35,44],"mini_0_1":[679,561,34,44],"mini_2_1":[715,561,31,44],"mini_2_0":[748,561,30,44],"mini_4_0":[780,561,30,44],"mini_4_2":[812,561,30,44],"mini_0_2":[844,561,29,44],"mini_1_2":[875,561,29,44],"mini_5_1":[906,561,29,44],"mini_6_0":[937,561,29,44],"mini_6_1":[968,561,29,44],"mini_0_0":[2,609,28,44],"mini_1_1":[32,609,28,44],"mini_5_0":[62,609,28,44],"mini_5_2":[92,609,28,44],"mini_1_0":[122,609,27,44],"ph_rf1":[151,609,74,40],"ph_rf2":[227,609,74,40],"urb_e":[303,609,36,36],"urb_n":[341,609,36,36],"urb_s":[379,609,36,36],"urb_w":[417,609,36,36],"prop_tree":[455,609,24,34],"prop_lamp1":[481,609,16,34],"prop_lamp2":[499,609,16,34],"car_med":[517,609,26,26],"car_util":[545,609,26,25],"drv_2":[573,609,30,23],"drv_4":[605,609,29,23],"drv_6":[636,609,29,23],"drv_1":[667,609,29,22],"car_tamu1":[698,609,25,22],"drv_5":[725,609,29,21],"drv_0":[756,609,30,20],"car_sedan":[788,609,24,20],"car_taxi":[814,609,24,20],"drv_3":[840,609,16,20],"drv_7":[858,609,16,20],"car_tamu2":[876,609,24,19]};
  var SCRIPT_SRC = (document.currentScript && document.currentScript.src) ? document.currentScript.src : '';

  var AVATARS = [
    {id: 'explorer',  label: 'Explorer'},
    {id: 'minigamer', label: 'Mini Gamer'},
    {id: 'cruiser',   label: 'Cruiser'},
    {id: 'citizen',   label: 'Citizen'},
    {id: 'pawn',      label: 'Studio Pawn'}
  ];

  var TOWNS = [
    {
      id: 'highschool', code: '01', name: 'High School Quad', shortName: 'High School', sub: 'Prospective Undergrad',
      gx: 2.0, gy: 2.0, exitGx: 2.8, exitGy: 2.8, labelGx: 0.7, labelGy: 0.2,
      col: '#e05a47', btnCol: '#c94a38', skyTop: '#1d2b3a', skyBot: '#2f4558', dark: false,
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
      id: 'tamu', code: '02', name: 'Texas A&M Plaza', shortName: 'Texas A&M', sub: 'Current Aggie Student',
      gx: 6.0, gy: 2.0, exitGx: 5.2, exitGy: 2.8, labelGx: 7.4, labelGy: 0.3,
      col: '#c43c3c', btnCol: '#500000', skyTop: '#241418', skyBot: '#391f24', dark: false,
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
      id: 'phd', code: '03', name: 'Ph.D. City · VCIM', shortName: 'Ph.D. City', sub: 'Prospective Ph.D. · VCIM',
      gx: 6.0, gy: 6.0, exitGx: 5.2, exitGy: 5.2, labelGx: 7.4, labelGy: 7.9,
      col: '#38bdf8', btnCol: '#0284c7', skyTop: '#080e1c', skyBot: '#132240', dark: true,
      stNames: ['VCIM Portal', 'BCI Core', 'Direct Uplink'],
      line: 'Research serious games, social AI in games, digital therapeutics, embodied XR, and accessible BCI gaming via PVFA\'s VCIM Ph.D.',
      links: [
        {text: 'PVFA VCIM Ph.D. ↗', url: 'https://pvfa.tamu.edu/academics/visualization-program/ph-d-in-visual-computing-and-interactive-media/'},
        {text: 'Dr. Kim\'s Publications ↗', url: 'https://bryankim.org/#publications'}
      ],
      tag: 'Prospective Ph.D. (VCIM)',
      greet: 'Howdy Dr. Kim,\n\nI am exploring the Ph.D. in Visual Computing & Interactive Media (VCIM) at Texas A&M and would love to share my research interests.'
    },
    {
      id: 'collab', code: '04', name: 'Collaborator Foundry', shortName: 'Foundry', sub: 'Faculty · Clinical · Industry',
      gx: 2.0, gy: 6.0, exitGx: 2.8, exitGy: 5.2, labelGx: 0.4, labelGy: 7.4,
      col: '#f59e0b', btnCol: '#d97706', skyTop: '#161514', skyBot: '#292520', dark: true,
      stNames: ['Prototype Bay', 'Domain Bench', 'Partner Dispatch'],
      line: 'Partner on working prototypes across serious games, social AI, health, aging, rehabilitation, and embodied XR.',
      links: [
        {text: 'Play All 8 Prototypes ↗', url: 'https://tamu.games/projects/'},
        {text: 'Dr. Bryan Kim ↗', url: 'https://bryankim.org/'}
      ],
      tag: 'Collaboration',
      greet: 'Howdy Dr. Kim,\n\nI am reaching out regarding a potential research or prototype collaboration with the Texas A&M Game Lab.'
    }
  ];

  var FOCUSES = [
    {id: 'gd',     name: 'Game Design & Dev',         short: 'GAME DESIGN',       sub: 'Mechanics & Prototyping'},
    {id: 'ai',     name: 'Social AI in Games',        short: 'SOCIAL AI',         sub: 'Agents & LLM Debrief'},
    {id: 'health', name: 'Serious & Therapeutic Games', short: 'THERAPEUTIC',     sub: 'Health & Digital Rehab'},
    {id: 'xr',     name: 'XR & Embodied Interaction', short: 'EMBODIED XR',       sub: 'Spatial & Motion UI'},
    {id: 'bci',    name: 'Think It Rover / BCI',      short: 'ROVER · BCI',       sub: 'Alzheimer\'s & EEG'}
  ];

  var HAND_EDGES = [
    [0,1],[1,2],[2,3],[3,4],
    [0,5],[5,6],[6,7],[7,8],
    [5,9],[9,10],[10,11],[11,12],
    [9,13],[13,14],[14,15],[15,16],
    [13,17],[17,18],[18,19],[19,20],[0,17]
  ];

  /* ---------- Overworld 9x9 Kenney Map ---------- */
  var OW_N = 9, OW_TW = 99, OW_TH = 49.5, OW_OX = 480, OW_OY = 62;
  var OW_BLDGS = {
    '1,0': ['hs_b1', ['hs_rf1']],
    '0,1': ['hs_cafe', ['hs_rf2']],
    '2,0': ['hs_b2', ['hs_up1', 'hs_rf1']],
    '0,2': ['hs_b3', ['hs_rf2']],
    '7,0': ['tm_b1', ['tm_up1', 'tm_rf1']],
    '8,1': ['tm_b2', ['tm_rf2']],
    '6,0': ['tm_b3', ['tm_rf1']],
    '8,2': ['tm_b4', ['tm_rf2']],
    '7,7': ['ph_b1', ['ph_up1', 'ph_up2', 'ph_rf1']],
    '8,6': ['ph_b2', ['ph_up3', 'ph_rf2']],
    '6,8': ['ph_b3', ['ph_up1', 'ph_rf1']],
    '8,8': ['ph_b4', ['ph_rf2']],
    '1,7': ['fn_b1', ['fn_up1', 'fn_rf1']],
    '0,6': ['fn_b2', ['fn_rf2']],
    '2,8': ['fn_b3', ['fn_rf3']],
    '0,8': ['fn_b4', ['fn_rf1']]
  };
  var OW_VEHICLES = [
    {k: 'car_taxi', gx: 3.1, gy: 4.02, dz: 22},
    {k: 'car_tamu1', gx: 5.55, gy: 3.98, dz: 22},
    {k: 'car_sedan', gx: 4.02, gy: 5.65, dz: 22},
    {k: 'car_util', gx: 1.5, gy: 5.4, dz: 22}
  ];
  function owGround(gx, gy){
    if (gx === 4 && gy === 4) return 'fount';
    if (gx === 4 && (gy === 2 || gy === 6)) return 'xwalk_x';
    if (gy === 4 && (gx === 2 || gx === 6)) return 'xwalk_y';
    if (gx === 4) return 'road_x';
    if (gy === 4) return 'road_y';
    if ((gx === 3 && gy === 1) || (gx === 5 && gy === 1) || (gx === 3 && gy === 7) || (gx === 5 && gy === 7)) return 'trees_y';
    if ((gx === 1 && gy === 3) || (gx === 7 && gy === 3) || (gx === 1 && gy === 5) || (gx === 7 && gy === 5)) return 'trees_x';
    if (gx === 7 && gy === 6) return 'pool';
    if (gx === 6 && gy === 1) return 'wall_m2';
    if (gx <= 2 && gy <= 2) return (gx + gy) % 2 === 0 ? 'grass' : 'grass2';
    if (gx >= 6 && gy >= 6) return 'curb';
    if (gx <= 2 && gy >= 6) return 'asph';
    return 'plaza';
  }
  function owSolid(gx, gy){
    var ix = Math.round(gx), iy = Math.round(gy);
    if (ix < 0 || ix >= OW_N || iy < 0 || iy >= OW_N) return true;
    if (OW_BLDGS[ix + ',' + iy]) return true;
    if (ix === 4 && iy === 4) return true;
    if (ix === 7 && iy === 6) return true;
    return false;
  }

  /* ---------- Town Interior 7x7 Kenney Plazas ---------- */
  var TW_N = 7, TW_TW = 96, TW_TH = 48, TW_OX = 480, TW_OY = 24;
  var STATIONS = [
    {id: 'info',  gx: 1.5, gy: 4.2},
    {id: 'focus', gx: 2.8, gy: 2.8},
    {id: 'mail',  gx: 4.2, gy: 1.5}
  ];
  var EXIT_TILE = {gx: 4.8, gy: 4.8};

  var TOWN_MAPS = {
    highschool: {
      bldgs: {'0,0':['hs_b2',['hs_up1','hs_rf1']],'1,0':['hs_b1',['hs_rf1']],'2,0':['hs_cafe',['hs_rf2']],'3,0':['hs_b3',['hs_rf1']],'0,1':['hs_b1',['hs_rf2']],'0,2':['hs_b2',['hs_rf1']],'0,3':['hs_cafe',['hs_rf2']]},
      ground: function(gx, gy){
        if (gx === 5 && gy === 5) return 'xwalk_y';
        if (gx === 2 && gy === 2) return 'fount';
        if ((gx === 4 && gy === 0) || (gx === 0 && gy === 4)) return 'trees_x';
        if (gx === 5 && gy === 0) return 'tree1';
        if (gx === 0 && gy === 5) return 'tree1';
        if (gx >= 5 && gy <= 2) return 'grass';
        if (gy >= 5 && gx <= 2) return 'grass2';
        if (gx === 1 || gy === 1) return 'grass';
        return 'plaza';
      },
      vehicles: [{k: 'car_taxi', gx: 5.5, gy: 3.2, dz: 22}],
      solid: function(ix, iy){ return (ix === 2 && iy === 2); }
    },
    tamu: {
      bldgs: {'0,0':['tm_b1',['tm_up1','tm_rf1']],'1,0':['tm_b2',['tm_up2','tm_rf2']],'2,0':['tm_b3',['tm_rf1']],'3,0':['tm_b1',['tm_rf2']],'0,1':['tm_b2',['tm_up1','tm_rf1']],'0,2':['tm_b4',['tm_rf2']],'0,3':['tm_b3',['tm_rf1']]},
      ground: function(gx, gy){
        if (gx === 5 && gy === 5) return 'xwalk_y';
        if (gx === 2 && gy === 2) return 'fount';
        if (gx === 4 && gy === 0) return 'wall_m1';
        if (gx === 0 && gy === 4) return 'wall_m2';
        if ((gx === 5 && gy === 1) || (gx === 1 && gy === 5)) return 'trees_y';
        return 'plaza';
      },
      vehicles: [{k: 'car_tamu1', gx: 5.4, gy: 3.1, dz: 22}],
      solid: function(ix, iy){ return (ix === 2 && iy === 2); }
    },
    phd: {
      bldgs: {'0,0':['ph_b1',['ph_up1','ph_up2','ph_rf1']],'1,0':['ph_b2',['ph_up3','ph_rf2']],'2,0':['ph_b3',['ph_up1','ph_rf1']],'3,0':['ph_b4',['ph_rf2']],'0,1':['ph_b2',['ph_up1','ph_up2','ph_rf1']],'0,2':['ph_b3',['ph_up3','ph_rf2']],'0,3':['ph_b4',['ph_rf1']]},
      ground: function(gx, gy){
        if (gx === 5 && gy === 5) return 'xwalk_y';
        if (gx === 2 && gy === 2) return 'pool';
        if ((gx === 4 && gy === 0) || (gx === 0 && gy === 4)) return 'pool';
        if (gx === 5 && gy === 1) return 'lamp_y';
        if (gx === 1 && gy === 5) return 'lamp_x';
        return 'curb';
      },
      vehicles: [{k: 'car_sedan', gx: 5.5, gy: 3.2, dz: 22}],
      solid: function(ix, iy){ return (ix === 2 && iy === 2); }
    },
    collab: {
      bldgs: {'0,0':['fn_b1',['fn_up1','fn_rf1']],'1,0':['fn_b2',['fn_rf2']],'2,0':['fn_b3',['fn_up2','fn_rf3']],'3,0':['fn_b4',['fn_rf1']],'0,1':['fn_b2',['fn_up1','fn_rf2']],'0,2':['fn_b3',['fn_rf3']],'0,3':['fn_b1',['fn_rf1']]},
      ground: function(gx, gy){
        if (gx === 5 && gy === 5) return 'xwalk_y';
        if (gx === 2 && gy === 2) return 'curb';
        if ((gx === 4 && gy === 0) || (gx === 0 && gy === 4)) return 'trees_x';
        if (gx >= 4 && gy >= 4) return 'asph';
        if (gx === 1 || gy === 1) return 'curb';
        return 'asph';
      },
      vehicles: [{k: 'car_util', gx: 5.4, gy: 2.7, dz: 22}, {k: 'car_med', gx: 2.3, gy: 5.4, dz: 22}],
      solid: function(){ return false; }
    }
  };

  function rr(ctx, x, y, w, h, r){
    if (ctx.roundRect) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); return; }
    ctx.beginPath();
    ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
  }

  function wrapAngle(a){
    while (a > Math.PI) a -= Math.PI * 2;
    while (a < -Math.PI) a += Math.PI * 2;
    return a;
  }

  function modIdx(v, n){
    return ((Math.round(v) % n) + n) % n;
  }

  function vecToDir(vx, vy){
    var ang = Math.atan2(vy, vx) * 180 / Math.PI;
    var idx = Math.round((ang + 45) / 45);
    return ((idx % 8) + 8) % 8;
  }

  var sharedImg = null, sharedReady = false;
  function getAtlasImage(customSrc){
    if (sharedImg) return sharedImg;
    sharedImg = new Image();
    sharedImg.decoding = 'async';
    sharedImg.onload = function(){ sharedReady = true; };
    if (customSrc) sharedImg.src = customSrc;
    else if (window.__ISO_ATLAS_SRC__) sharedImg.src = window.__ISO_ATLAS_SRC__;
    else if (SCRIPT_SRC) {
      try { sharedImg.src = new URL('iso-atlas.webp', SCRIPT_SRC).href; }
      catch (e) { sharedImg.src = (window.__TAMU_BASE__ || '') + 'assets/iso-atlas.webp'; }
    } else {
      sharedImg.src = (window.__TAMU_BASE__ || '') + 'assets/iso-atlas.webp';
    }
    return sharedImg;
  }

  /* Lazy singleton MediaPipe HandLandmarker (2 hands, automatic GPU -> CPU fallback) */
  var mpPromise = null, mpLandmarker = null, mpFailed = false;
  function loadHandLandmarker(){
    if (mpLandmarker) return Promise.resolve(mpLandmarker);
    if (mpFailed) return Promise.resolve(null);
    if (mpPromise) return mpPromise;
    mpPromise = new Promise(function(resolve){
      try {
        var modUrl = 'https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/vision_bundle.mjs';
        import(modUrl).then(function(vision){
          return vision.FilesetResolver.forVisionTasks('https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/wasm').then(function(fs){
            var makeOpts = function(del){
              return {
                baseOptions: {
                  modelAssetPath: 'https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task',
                  delegate: del
                },
                runningMode: 'VIDEO',
                numHands: 2,
                minHandDetectionConfidence: 0.45,
                minHandPresenceConfidence: 0.45,
                minTrackingConfidence: 0.45
              };
            };
            return vision.HandLandmarker.createFromOptions(fs, makeOpts('GPU')).catch(function(){
              return vision.HandLandmarker.createFromOptions(fs, makeOpts('CPU'));
            });
          });
        }).then(function(hl){
          mpLandmarker = hl;
          resolve(hl);
        }).catch(function(){
          mpFailed = true;
          resolve(null);
        });
      } catch (e) {
        mpFailed = true;
        resolve(null);
      }
    });
    return mpPromise;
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

    var atlasImg = getAtlasImage(opts.atlasSrc);

    var modeBtns = rootEl.querySelectorAll('[data-imode]');
    var charBtn = rootEl.querySelector('.rpg-char-btn');
    var camStopBtn = rootEl.querySelector('.rpg-cam-stop');
    var arGate = rootEl.querySelector('.rpg-ar-gate');
    var arStartBtn = rootEl.querySelector('.rpg-ar-start');
    var arSimBtn = rootEl.querySelector('.rpg-ar-sim');
    var arErrEl = rootEl.querySelector('.rpg-ar-err');
    var simBar = rootEl.querySelector('.rpg-sim-bar');
    var simClapBtn = rootEl.querySelector('.rpg-sim-clap');
    var simLeftBtns = rootEl.querySelectorAll('[data-sim-l]');
    var simRightBtns = rootEl.querySelectorAll('[data-sim-r]');
    var arLaunchEl = rootEl.querySelector('.rpg-ar-launch');
    var arResetBtn = rootEl.querySelector('.rpg-ar-launch-reset');
    var exitBtn = rootEl.querySelector('.rpg-exit');
    var locEl = rootEl.querySelector('.rpg-loc');
    var warpsEl = rootEl.querySelector('.rpg-warps');
    var warpBtns = rootEl.querySelectorAll('[data-warp]');
    var countEl = rootEl.querySelector('.rpg-count');
    var dlg = rootEl.querySelector('.rpg-dlg');
    var tabBtns = rootEl.querySelectorAll('[data-st]');
    var panes = rootEl.querySelectorAll('[data-pane]');
    var focusBtns = rootEl.querySelectorAll('[data-rfocus]');

    /* Top-level interaction mode: 'ar' | 'rpg' (Spatial AR first) */
    var imode = (rootEl.getAttribute('data-mode') === 'rpg') ? 'rpg' : 'ar';
    var avatarIdx = 0;

    /* RPG state */
    var mode = 'overworld'; /* 'overworld' | 'town' */
    var currentTown = null, activeStation = 'info', focus = FOCUSES[0].name;
    var player = {gx: 4.0, gy: 5.0, dir: 2, anim: 0};
    var target = null, keys = {}, visited = {}, rings = [], dust = [], t = 0;
    var hasMoved = false, exitGraceUntil = 0, wipe = null;

    /* Two-Hand Rhythm-Arcade Spatial AR state */
    var arState = 'gate'; /* 'gate' | 'cam' | 'sim' */
    var arStream = null, arVideo = null, arLandmarker = null, arLastVideoTime = -1, arLastMpTs = 0;
    var arModelLoading = false, arStarting = false;
    var arLeftHand = {ok: false, cx: 270, cy: 264, angle: -0.6, thumb: null, index: null, middle: null, lm: null};
    var arRightHand = {ok: false, cx: 690, cy: 264, angle: -2.5, thumb: null, index: null, middle: null, lm: null};
    var arBothReady = false, arCalib = null;
    var arLeftTarget = 0, arLeftPos = 0;   /* 0..3 sector wheel continuous pos */
    var arRightTarget = 0, arRightPos = 0; /* 0..4 interest wheel continuous pos */
    var arLockFreeze = false, arCountdown = 0; /* 0..2.7s -> 3, 2, 1, LAUNCH! */
    var arLaunched = false, arSpreadTimer = 0;
    var arSimHolding = false, arSimWarmup = 0, arSimDrag = null;
    var arLastFrameTs = 0;
    var arWheelHits = []; /* cached clickable arcs for Sim / touch */

    /* Isometric projection helpers */
    function proj(){
      return mode === 'overworld'
        ? {tw: OW_TW, th: OW_TH, ox: OW_OX, oy: OW_OY, n: OW_N}
        : {tw: TW_TW, th: TW_TH, ox: TW_OX, oy: TW_OY, n: TW_N};
    }
    function isoToScreen(gx, gy){
      var p = proj();
      return {x: p.ox + (gx - gy) * (p.tw * 0.5), y: p.oy + (gx + gy) * (p.th * 0.5)};
    }
    function screenToIso(mx, my){
      var p = proj();
      var dx = (mx - p.ox) / (p.tw * 0.5);
      var dy = (my - (p.oy + 12)) / (p.th * 0.5);
      return {gx: (dx + dy) * 0.5, gy: (dy - dx) * 0.5};
    }
    function drawSprite(key, gx, gy, dz, scale){
      if (!sharedReady) return;
      var r = ATLAS_RECTS[key]; if (!r) return;
      var pt = isoToScreen(gx, gy);
      var sc = scale || 1;
      var dw = r[2] * sc, dh = r[3] * sc;
      var baseBot = (mode === 'overworld') ? 50 : 48.5;
      ctx.drawImage(atlasImg, r[0], r[1], r[2], r[3],
        Math.round(pt.x - dw * 0.5), Math.round(pt.y + baseBot - dh - (dz || 0)), dw, dh);
    }
    function drawIsoDiamond(gx, gy, rx, ry, fill, stroke, lw){
      var pt = isoToScreen(gx, gy), cy = pt.y + 16;
      ctx.beginPath();
      ctx.moveTo(pt.x, cy - ry); ctx.lineTo(pt.x + rx, cy);
      ctx.lineTo(pt.x, cy + ry); ctx.lineTo(pt.x - rx, cy); ctx.closePath();
      if (fill) { ctx.fillStyle = fill; ctx.fill(); }
      if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw || 2; ctx.stroke(); }
    }
    function drawStudioPawn(gx, gy, bob){
      var pt = isoToScreen(gx, gy);
      var cx = pt.x, baseY = pt.y + 19 - bob;
      ctx.save();
      /* Base rim */
      ctx.fillStyle = '#500000';
      ctx.strokeStyle = 'rgba(255,255,255,0.88)';
      ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.ellipse(cx, baseY, 11.5, 5.5, 0, 0, 6.28); ctx.fill(); ctx.stroke();
      /* Tapered architectural cone body */
      var grd = ctx.createLinearGradient(cx - 10, baseY - 30, cx + 10, baseY);
      grd.addColorStop(0, '#961c1c');
      grd.addColorStop(0.55, '#660b0b');
      grd.addColorStop(1, '#3d0404');
      ctx.fillStyle = grd;
      ctx.beginPath();
      ctx.moveTo(cx - 9.5, baseY - 1);
      ctx.lineTo(cx - 3.5, baseY - 26);
      ctx.lineTo(cx + 3.5, baseY - 26);
      ctx.lineTo(cx + 9.5, baseY - 1);
      ctx.closePath();
      ctx.fill();
      /* Gold collar ring */
      ctx.fillStyle = '#ffa826';
      ctx.beginPath(); ctx.ellipse(cx, baseY - 25, 6.5, 2.8, 0, 0, 6.28); ctx.fill();
      /* Glossy porcelain orb head */
      var hGrd = ctx.createRadialGradient(cx - 3, baseY - 37, 1.5, cx, baseY - 34, 9.5);
      hGrd.addColorStop(0, '#ffffff');
      hGrd.addColorStop(0.75, '#eae5dc');
      hGrd.addColorStop(1, '#b8afa2');
      ctx.fillStyle = hGrd;
      ctx.beginPath(); ctx.arc(cx, baseY - 34, 8.8, 0, 6.28); ctx.fill();
      ctx.strokeStyle = 'rgba(80,0,0,0.5)'; ctx.lineWidth = 1.1; ctx.stroke();
      ctx.restore();
    }

    function isSolid(gx, gy){
      if (mode === 'overworld') return owSolid(gx, gy);
      if (!currentTown) return false;
      var tm = TOWN_MAPS[currentTown.id];
      var ix = Math.round(gx), iy = Math.round(gy);
      if (ix < 0 || ix >= TW_N || iy < 0 || iy >= TW_N) return true;
      if (tm.bldgs[ix + ',' + iy]) return true;
      return tm.solid(ix, iy);
    }

    function updateCount(){
      var n = Object.keys(visited).length;
      if (countEl) countEl.textContent = n + '/4';
      warpBtns.forEach(function(b){ b.classList.toggle('is-visited', !!visited[b.dataset.warp]); });
    }

    function markDiscovered(tw){
      if (!tw || visited[tw.id]) return;
      visited[tw.id] = 1;
      updateCount();
      if (opts.onDiscover) {
        var rect = canvas.getBoundingClientRect();
        opts.onDiscover(tw.id, rect.left + rect.width * 0.5, rect.top + rect.height * 0.35);
      }
    }

    function setStation(stId, pulse){
      activeStation = stId;
      tabBtns.forEach(function(b){ b.setAttribute('aria-selected', String(b.dataset.st === stId)); });
      panes.forEach(function(p){ p.hidden = p.dataset.pane !== stId; });
      if (pulse && imode === 'rpg' && currentTown) {
        var st = STATIONS.find(function(s){ return s.id === stId; });
        if (st) {
          var pt = isoToScreen(st.gx, st.gy);
          rings.push({x: pt.x, y: pt.y + 16, r: 16, max: 74, col: currentTown.col, a: .95});
        }
      }
    }

    function renderTownDialogue(tw){
      var targetTw = tw || currentTown;
      if (!targetTw || !dlg) return;
      dlg.style.setProperty('--tc', targetTw.col);
      rootEl.querySelector('.rpg-dlg-kicker').textContent = targetTw.sub;
      rootEl.querySelector('.rpg-dlg-name').textContent = targetTw.name;
      rootEl.querySelector('.rpg-c-line').textContent = targetTw.line;
      rootEl.querySelector('.rpg-c-links').innerHTML = targetTw.links.map(function(l){
        return '<a class="rpg-link-pill" href="' + l.url + '" target="_blank" rel="noopener">' + l.text + '</a>';
      }).join('');
      var subj = '[' + (opts.prefix || 'TAMU Game Lab') + ' · ' + targetTw.tag + ' · ' + focus + ']';
      var body = targetTw.greet + '\n\nFocus: ' + focus + '\nLink / Portfolio / CV: [optional]\n\nBest,\n[Your Name]';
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
      var wpt = mode === 'overworld' ? isoToScreen(tw.gx, tw.gy) : {x: W / 2, y: H / 2};
      startWipe(wpt.x, wpt.y + 10, tw.btnCol || tw.col, function(){
        mode = 'town';
        currentTown = tw;
        rootEl.setAttribute('data-scene', tw.id);
        player.gx = 3.5; player.gy = 3.5; player.dir = 7; player.anim = 0;
        var cpt = isoToScreen(2.8, 2.8);
        rings = [{x: cpt.x, y: cpt.y + 16, r: 16, max: 110, col: tw.col, a: .9}];
        dust = [];
        if (exitBtn) exitBtn.hidden = false;
        if (warpsEl) warpsEl.hidden = true;
        if (locEl) locEl.textContent = tw.shortName.toUpperCase();
        if (dlg) dlg.hidden = false;
        renderTownDialogue(tw);
        setStation('info', false);
        markDiscovered(tw);
      });
    }

    function exitTown(){
      if (mode !== 'town' || (wipe && wipe.phase === 'close')) return;
      var from = currentTown;
      target = null; keys = {};
      var ept = isoToScreen(EXIT_TILE.gx, EXIT_TILE.gy);
      startWipe(ept.x, ept.y + 16, from ? (from.btnCol || from.col) : '#500000', function(){
        mode = 'overworld';
        currentTown = null;
        rootEl.setAttribute('data-scene', 'overworld');
        player.gx = from ? from.exitGx : 4.0;
        player.gy = from ? from.exitGy : 5.0;
        player.dir = 3; player.anim = 0;
        exitGraceUntil = performance.now() + 950;
        var spt = isoToScreen(player.gx, player.gy);
        rings = [{x: spt.x, y: spt.y + 16, r: 10, max: 54, col: '#ffa826', a: .8}];
        dust = [];
        if (exitBtn) exitBtn.hidden = true;
        if (warpsEl) warpsEl.hidden = false;
        if (locEl) locEl.textContent = 'MAP';
        if (dlg) dlg.hidden = true;
      });
    }

    /* ---------- Two-Hand Rhythm-Arcade Spatial AR Controls ---------- */
    function stopCamera(){
      if (arStream) {
        try { arStream.getTracks().forEach(function(tr){ tr.stop(); }); } catch (e) {}
        arStream = null;
      }
      if (arVideo) {
        try { arVideo.pause(); arVideo.srcObject = null; } catch (e) {}
        arVideo = null;
      }
      arLastVideoTime = -1;
      arLeftHand.ok = false; arRightHand.ok = false;
      arBothReady = false; arCalib = null;
    }

    function openARLaunchCard(){
      var tw = TOWNS[modIdx(arLeftTarget, TOWNS.length)];
      var fc = FOCUSES[modIdx(arRightTarget, FOCUSES.length)];
      arLaunched = true;
      arLockFreeze = true;
      arSimHolding = false;
      if (simClapBtn) simClapBtn.classList.remove('is-holding');
      if (simBar) simBar.hidden = true;
      rootEl.setAttribute('data-scene', tw.id);
      rings.push({x: W * 0.5, y: H * 0.48, r: 24, max: 240, col: tw.col, a: 1});
      rings.push({x: W * 0.5, y: H * 0.48, r: 12, max: 160, col: '#38bdf8', a: 0.9});
      markDiscovered(tw);
      if (!arLaunchEl) return;
      arLaunchEl.style.setProperty('--tc', tw.col);
      var titleEl = arLaunchEl.querySelector('.rpg-ar-launch-title');
      if (titleEl) titleEl.textContent = tw.shortName + '  ×  ' + fc.name;
      var lineEl = arLaunchEl.querySelector('.rpg-ar-launch-line');
      if (lineEl) lineEl.textContent = tw.line;
      arLaunchEl.querySelector('.rpg-ar-launch-links').innerHTML = tw.links.map(function(l, idx){
        return '<a class="' + (idx > 0 ? 'sec' : '') + '" href="' + l.url + '" target="_blank" rel="noopener">' + l.text + '</a>';
      }).join('');
      var subj = '[' + (opts.prefix || 'TAMU Game Lab') + ' · ' + tw.tag + ' · ' + fc.name + ']';
      var body = tw.greet + '\n\nFocus: ' + fc.name + '\nLink / Portfolio / CV: [optional]\n\nBest,\n[Your Name]';
      var subjEl = arLaunchEl.querySelector('.rpg-ar-launch-subj');
      if (subjEl) subjEl.textContent = subj;
      arLaunchEl.querySelector('.rpg-ar-launch-mail').href = 'mailto:bryankim@tamu.edu?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
      var cp = arLaunchEl.querySelector('.rpg-ar-launch-copy');
      if (cp) cp.dataset.tpl = 'To: bryankim@tamu.edu\nSubject: ' + subj + '\n\n' + body;
      arLaunchEl.hidden = false;
      if (locEl) locEl.textContent = 'LOCKED';
    }

    function resetARLaunch(){
      arLaunched = false;
      arLockFreeze = false;
      arCountdown = 0;
      arSpreadTimer = 0;
      arCalib = null;
      if (arLaunchEl) arLaunchEl.hidden = true;
      rootEl.setAttribute('data-scene', 'overworld');
      if (simBar) simBar.hidden = (arState !== 'sim');
      if (locEl) locEl.textContent = arState === 'cam' ? 'LIVE AR' : 'SIM';
    }

    function setInteractionMode(nextMode, autoCam){
      if (nextMode !== 'rpg' && nextMode !== 'ar') return;
      imode = nextMode;
      rootEl.setAttribute('data-mode', imode);
      modeBtns.forEach(function(b){ b.setAttribute('aria-pressed', String(b.dataset.imode === imode)); });
      if (imode === 'ar') {
        target = null; keys = {};
        if (charBtn) charBtn.hidden = true;
        if (exitBtn) exitBtn.hidden = true;
        if (warpsEl) warpsEl.hidden = true;
        if (dlg) dlg.hidden = true;
        if (arErrEl) { arErrEl.hidden = true; arErrEl.textContent = ''; }
        if (arState === 'gate') {
          if (arGate) arGate.hidden = false;
          if (simBar) simBar.hidden = true;
          if (arLaunchEl) arLaunchEl.hidden = true;
          if (camStopBtn) camStopBtn.hidden = true;
          if (locEl) locEl.textContent = 'SPATIAL AR';
          if (autoCam) startWebcamAR();
        }
      } else {
        stopCamera();
        arStarting = false;
        arState = 'gate'; arLaunched = false; arLockFreeze = false; arCountdown = 0; arSimHolding = false;
        if (arGate) arGate.hidden = true;
        if (simBar) simBar.hidden = true;
        if (arLaunchEl) arLaunchEl.hidden = true;
        if (camStopBtn) camStopBtn.hidden = true;
        if (charBtn) charBtn.hidden = false;
        if (mode === 'town' && currentTown) {
          rootEl.setAttribute('data-scene', currentTown.id);
          if (exitBtn) exitBtn.hidden = false;
          if (warpsEl) warpsEl.hidden = true;
          if (locEl) locEl.textContent = currentTown.shortName.toUpperCase();
          if (dlg) dlg.hidden = false;
          renderTownDialogue(currentTown);
        } else {
          rootEl.setAttribute('data-scene', 'overworld');
          if (exitBtn) exitBtn.hidden = true;
          if (warpsEl) warpsEl.hidden = false;
          if (locEl) locEl.textContent = 'MAP';
          if (dlg) dlg.hidden = true;
        }
      }
    }

    function startWebcamAR(){
      if (arStarting || arState === 'cam') return;
      if (arErrEl) { arErrEl.hidden = true; arErrEl.textContent = ''; }
      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        if (arErrEl) { arErrEl.textContent = 'Camera unavailable — use Sim'; arErrEl.hidden = false; }
        return;
      }
      arStarting = true;
      if (arStartBtn) { arStartBtn.disabled = true; arStartBtn.textContent = 'Camera…'; }
      navigator.mediaDevices.getUserMedia({
        video: {facingMode: 'user', width: {ideal: 960}, height: {ideal: 540}},
        audio: false
      }).then(function(stream){
        arStarting = false;
        if (arStartBtn) { arStartBtn.disabled = false; arStartBtn.textContent = 'Start Camera'; }
        if (imode !== 'ar') { stream.getTracks().forEach(function(tr){ tr.stop(); }); return; }
        arStream = stream;
        var v = document.createElement('video');
        v.playsInline = true; v.muted = true; v.autoplay = true;
        v.srcObject = stream;
        arVideo = v;
        v.play().catch(function(){});
        arState = 'cam'; arLaunched = false; arLockFreeze = false; arCountdown = 0; arCalib = null;
        if (arGate) arGate.hidden = true;
        if (simBar) simBar.hidden = true;
        if (arLaunchEl) arLaunchEl.hidden = true;
        if (camStopBtn) { camStopBtn.hidden = false; camStopBtn.textContent = 'Stop Camera'; }
        if (locEl) locEl.textContent = 'LIVE AR';
        arModelLoading = true;
        loadHandLandmarker().then(function(hl){
          arModelLoading = false;
          if (hl && arState === 'cam') {
            arLandmarker = hl;
            if (locEl) locEl.textContent = 'LIVE AR';
          } else if (arState === 'cam') {
            if (locEl) locEl.textContent = 'TAP WHEELS';
          }
        });
      }).catch(function(){
        arStarting = false;
        if (arStartBtn) { arStartBtn.disabled = false; arStartBtn.textContent = 'Start Camera'; }
        if (arGate) arGate.hidden = false;
        if (arErrEl) { arErrEl.textContent = 'Camera blocked — use Sim'; arErrEl.hidden = false; }
      });
    }

    function startSimAR(){
      stopCamera();
      arStarting = false;
      arState = 'sim';
      arLaunched = false; arLockFreeze = false; arCountdown = 0; arSimHolding = false;
      arSimWarmup = 0.01;
      if (arGate) arGate.hidden = true;
      if (arLaunchEl) arLaunchEl.hidden = true;
      if (simBar) simBar.hidden = false;
      if (camStopBtn) { camStopBtn.hidden = false; camStopBtn.textContent = 'Camera'; }
      if (locEl) locEl.textContent = 'SIM';
    }

    /* Wire UI buttons */
    modeBtns.forEach(function(b){ b.addEventListener('click', function(){ setInteractionMode(b.dataset.imode, b.dataset.imode === 'ar'); }); });
    if (charBtn) charBtn.addEventListener('click', function(){
      avatarIdx = (avatarIdx + 1) % AVATARS.length;
      charBtn.textContent = 'Avatar: ' + AVATARS[avatarIdx].label;
      var ppt = isoToScreen(player.gx, player.gy);
      rings.push({x: ppt.x, y: ppt.y + 16, r: 8, max: 44, col: '#ffa826', a: 0.9});
    });
    if (arStartBtn) arStartBtn.addEventListener('click', startWebcamAR);
    if (arSimBtn) arSimBtn.addEventListener('click', startSimAR);
    if (arResetBtn) arResetBtn.addEventListener('click', resetARLaunch);
    if (camStopBtn) camStopBtn.addEventListener('click', function(){
      if (arState === 'sim') {
        arState = 'gate';
        if (simBar) simBar.hidden = true;
        if (camStopBtn) camStopBtn.hidden = true;
        if (arGate) arGate.hidden = false;
        startWebcamAR();
        return;
      }
      stopCamera();
      arStarting = false;
      arState = 'gate'; arLaunched = false; arLockFreeze = false; arCountdown = 0; arSimHolding = false;
      rootEl.setAttribute('data-scene', 'overworld');
      if (arLaunchEl) arLaunchEl.hidden = true;
      if (simBar) simBar.hidden = true;
      if (arGate) arGate.hidden = false;
      if (camStopBtn) camStopBtn.hidden = true;
      if (locEl) locEl.textContent = 'SPATIAL AR';
    });
    simLeftBtns.forEach(function(b){
      b.addEventListener('click', function(){
        if (arLaunched || arLockFreeze) return;
        arLeftTarget += Number(b.dataset.simL);
      });
    });
    simRightBtns.forEach(function(b){
      b.addEventListener('click', function(){
        if (arLaunched || arLockFreeze) return;
        arRightTarget += Number(b.dataset.simR);
      });
    });
    if (simClapBtn) {
      var holdStart = function(e){
        if (e && e.cancelable) e.preventDefault();
        if (arState !== 'sim' || arLaunched) return;
        arSimHolding = true;
        simClapBtn.classList.add('is-holding');
      };
      var holdEnd = function(){
        arSimHolding = false;
        simClapBtn.classList.remove('is-holding');
      };
      simClapBtn.addEventListener('pointerdown', holdStart);
      window.addEventListener('pointerup', holdEnd);
      window.addEventListener('pointercancel', holdEnd);
    }
    var arCopyBtn = rootEl.querySelector('.rpg-ar-launch-copy');
    if (arCopyBtn) arCopyBtn.addEventListener('click', function(){
      var txt = arCopyBtn.dataset.tpl || '';
      var done = function(){ arCopyBtn.textContent = 'Copied!'; setTimeout(function(){ arCopyBtn.textContent = 'Copy'; }, 1800); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, done); else done();
    });
    window.addEventListener('pagehide', stopCamera);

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
        if (imode === 'rpg' && mode === 'town') {
          var st = STATIONS.find(function(s){ return s.id === stId; });
          if (st) {
            target = {gx: st.gx, gy: st.gy, station: stId};
            if (reduce) { player.gx = st.gx; player.gy = st.gy; target = null; }
          }
        }
      });
    });
    focusBtns.forEach(function(b){
      b.addEventListener('click', function(){
        focus = b.dataset.rfocus;
        focusBtns.forEach(function(x){ x.setAttribute('aria-pressed', String(x === b)); });
        renderTownDialogue();
        if (imode === 'rpg' && currentTown) {
          var fpt = isoToScreen(2.8, 2.8);
          rings.push({x: fpt.x, y: fpt.y + 16, r: 14, max: 100, col: currentTown.col, a: 1});
        }
      });
    });
    var cpBtn = rootEl.querySelector('.rpg-c-copy');
    if (cpBtn) cpBtn.addEventListener('click', function(){
      var txt = cpBtn.dataset.tpl || '';
      var done = function(){ cpBtn.textContent = 'Copied!'; setTimeout(function(){ cpBtn.textContent = 'Copy Template'; }, 1800); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, done); else done();
    });

    /* Canvas pointer / drag / wheel interaction */
    function canvasPoint(e){
      var r = canvas.getBoundingClientRect();
      return {x: (e.clientX - r.left) / r.width * W, y: (e.clientY - r.top) / r.height * H};
    }

    canvas.addEventListener('wheel', function(e){
      if (imode !== 'ar' || arState === 'gate' || arLaunched || arLockFreeze) return;
      e.preventDefault();
      var pt = canvasPoint(e);
      var step = e.deltaY > 0 ? 1 : -1;
      if (pt.x < W * 0.5) arLeftTarget += step;
      else arRightTarget += step;
    }, {passive: false});

    canvas.addEventListener('pointerdown', function(e){
      if (wipe) return;
      var pt = canvasPoint(e);
      var mx = pt.x, my = pt.y;
      canvas.focus({preventScroll: true});

      if (imode === 'ar') {
        if (arState === 'gate' || arLaunched) return;
        /* Direct click on any wheel slot item rotates smoothly to it */
        for (var hi = 0; hi < arWheelHits.length; hi++) {
          var h = arWheelHits[hi];
          if (Math.abs(mx - h.x) <= h.w * 0.5 && Math.abs(my - h.y) <= h.h * 0.5) {
            if (!arLockFreeze) {
              if (h.side === 'L') arLeftTarget += h.rel;
              else arRightTarget += h.rel;
            }
            return;
          }
        }
        /* Drag left/right half vertically in Sim mode */
        if (arState === 'sim' && !arLockFreeze) {
          arSimDrag = {side: mx < W * 0.5 ? 'L' : 'R', startY: my, baseVal: mx < W * 0.5 ? arLeftTarget : arRightTarget};
        }
        return;
      }

      hasMoved = true;
      if (mode === 'overworld') {
        var hit = TOWNS.find(function(tw){
          var p1 = isoToScreen(tw.gx, tw.gy);
          var p2 = isoToScreen(tw.labelGx, tw.labelGy);
          return Math.hypot(mx - p1.x, my - (p1.y + 16)) < 72 || Math.hypot(mx - p2.x, my - (p2.y - 4)) < 90;
        });
        if (hit) {
          target = {gx: hit.gx, gy: hit.gy, enter: hit};
          var hpt = isoToScreen(hit.gx, hit.gy);
          rings.push({x: hpt.x, y: hpt.y + 16, r: 10, max: 56, col: hit.col, a: .95});
          if (reduce) enterTown(hit);
          return;
        }
        var g = screenToIso(mx, my);
        var tgx = Math.max(0.4, Math.min(OW_N - 1.4, g.gx));
        var tgy = Math.max(0.4, Math.min(OW_N - 1.4, g.gy));
        target = {gx: tgx, gy: tgy};
        rings.push({x: mx, y: my, r: 6, max: 30, col: '#ffa826', a: .75});
        if (reduce && !isSolid(tgx, tgy)) { player.gx = tgx; player.gy = tgy; target = null; }
      } else {
        var ept = isoToScreen(EXIT_TILE.gx, EXIT_TILE.gy);
        if (Math.hypot(mx - ept.x, my - (ept.y + 16)) < 56) {
          target = {gx: EXIT_TILE.gx, gy: EXIT_TILE.gy, exit: true};
          rings.push({x: ept.x, y: ept.y + 16, r: 8, max: 44, col: currentTown.col, a: .9});
          if (reduce) exitTown();
          return;
        }
        var stHit = STATIONS.find(function(st){
          var spt = isoToScreen(st.gx, st.gy);
          return Math.hypot(mx - spt.x, my - (spt.y + 8)) < 68;
        });
        if (stHit) {
          setStation(stHit.id, true);
          target = {gx: stHit.gx, gy: stHit.gy, station: stHit.id};
          if (reduce) { player.gx = stHit.gx; player.gy = stHit.gy; target = null; }
          return;
        }
        var ig = screenToIso(mx, my);
        var cx = Math.max(1.1, Math.min(TW_N - 1.2, ig.gx));
        var cy = Math.max(1.1, Math.min(TW_N - 1.2, ig.gy));
        target = {gx: cx, gy: cy};
        rings.push({x: mx, y: my, r: 5, max: 26, col: currentTown.col, a: .75});
        if (reduce && !isSolid(cx, cy)) { player.gx = cx; player.gy = cy; target = null; }
      }
    });

    canvas.addEventListener('pointermove', function(e){
      if (!arSimDrag || imode !== 'ar' || arState !== 'sim' || arLockFreeze) return;
      var pt = canvasPoint(e);
      var delta = (pt.y - arSimDrag.startY) / 68;
      if (arSimDrag.side === 'L') arLeftTarget = Math.round(arSimDrag.baseVal + delta);
      else arRightTarget = Math.round(arSimDrag.baseVal + delta);
    });
    window.addEventListener('pointerup', function(){ arSimDrag = null; });

    /* Keyboard controls: RPG WASD/Arrows + Spatial AR Sim (W/S left wheel, Up/Down right wheel, Space close hands) */
    function isInView(){
      var r = canvas.getBoundingClientRect();
      return r.top < window.innerHeight && r.bottom > 0 && r.width > 0 && r.height > 0;
    }
    window.addEventListener('keydown', function(e){
      if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      if (e.key === 'Escape' && isInView()) {
        if (imode === 'ar' && arLaunched) { resetARLaunch(); return; }
        if (imode === 'rpg' && mode === 'town') { exitTown(); return; }
      }
      if (imode === 'ar' && arState === 'sim' && !arLaunched && isInView()) {
        var lk = e.key.toLowerCase();
        if (lk === 'w') { arLeftTarget -= 1; return; }
        if (lk === 's') { arLeftTarget += 1; return; }
        if (lk === 'arrowup' && rootEl.contains(document.activeElement)) { e.preventDefault(); arRightTarget -= 1; return; }
        if (lk === 'arrowdown' && rootEl.contains(document.activeElement)) { e.preventDefault(); arRightTarget += 1; return; }
        if (e.key === ' ' && rootEl.contains(document.activeElement)) {
          e.preventDefault();
          arSimHolding = true;
          if (simClapBtn) simClapBtn.classList.add('is-holding');
          return;
        }
      }
      if (imode !== 'rpg') return;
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
    window.addEventListener('keyup', function(e){
      keys[e.key.toLowerCase()] = false;
      if (e.key === ' ' && arSimHolding) {
        arSimHolding = false;
        if (simClapBtn) simClapBtn.classList.remove('is-holding');
      }
    });

    function drawPill(x, y, text, bg, fg, stroke){
      ctx.save();
      ctx.font = '700 12.5px "Oswald","Arial Narrow",sans-serif';
      var tw = ctx.measureText(text).width + 20;
      ctx.fillStyle = bg;
      rr(ctx, x - tw * 0.5, y - 12, tw, 24, 5); ctx.fill();
      if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 1.6; ctx.stroke(); }
      ctx.fillStyle = fg; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText(text, x, y + 0.5);
      ctx.restore();
    }

    /* ---------- Two-Hand MediaPipe Thumb / Index / Middle Tracker ---------- */
    function getCamRect(){
      var vw = (arVideo && arVideo.videoWidth) || 640;
      var vh = (arVideo && arVideo.videoHeight) || 360;
      var sc = Math.max(W / vw, H / vh);
      var dw = vw * sc, dh = vh * sc;
      return {ox: (W - dw) * 0.5, oy: (H - dh) * 0.5, dw: dw, dh: dh};
    }
    function mapLm(pt, cr){
      return {x: cr.ox + (1 - pt.x) * cr.dw, y: cr.oy + pt.y * cr.dh};
    }
    function extractTriad(lm){
      var cr = getCamRect();
      var tPt = mapLm(lm[4], cr);
      var iPt = mapLm(lm[8], cr);
      var mPt = mapLm(lm[12], cr);
      var cx = (tPt.x + iPt.x + mPt.x) / 3;
      var cy = (tPt.y + iPt.y + mPt.y) / 3;
      var angle = Math.atan2(mPt.y - tPt.y, mPt.x - tPt.x);
      return {ok: true, cx: cx, cy: cy, angle: angle, thumb: tPt, index: iPt, middle: mPt, lm: lm};
    }

    function updateTwoHandTracking(now, dt){
      if (arState === 'cam') {
        if (arLandmarker && arVideo && arVideo.readyState >= 2 && arVideo.currentTime !== arLastVideoTime) {
          arLastVideoTime = arVideo.currentTime;
          try {
            var ts = Math.max(arLastMpTs + 1, Math.round(now));
            arLastMpTs = ts;
            var res = arLandmarker.detectForVideo(arVideo, ts);
            var hands = (res && res.landmarks) ? res.landmarks.map(extractTriad) : [];
            arLeftHand.ok = false; arRightHand.ok = false;
            if (hands.length >= 2) {
              hands.sort(function(a, b){ return a.cx - b.cx; });
              arLeftHand = hands[0];
              arRightHand = hands[hands.length - 1];
            } else if (hands.length === 1) {
              if (hands[0].cx < W * 0.5) arLeftHand = hands[0];
              else arRightHand = hands[0];
            }
          } catch (e) {}
        }
        var nowBoth = arLeftHand.ok && arRightHand.ok;
        if (nowBoth && !arBothReady) {
          /* Fresh bimanual unlock -> capture comfortable neutral rotation baseline */
          arCalib = {
            lAng: arLeftHand.angle, lY: arLeftHand.cy, lBase: Math.round(arLeftTarget),
            rAng: arRightHand.angle, rY: arRightHand.cy, rBase: Math.round(arRightTarget)
          };
          rings.push({x: arLeftHand.cx, y: arLeftHand.cy, r: 10, max: 66, col: '#38bdf8', a: 0.9});
          rings.push({x: arRightHand.cx, y: arRightHand.cy, r: 10, max: 66, col: '#38bdf8', a: 0.9});
        }
        arBothReady = nowBoth;
        if (!arBothReady) {
          arLockFreeze = false;
          arCountdown = Math.max(0, arCountdown - dt * 3);
          return;
        }
        var dist = Math.hypot(arLeftHand.cx - arRightHand.cx, arLeftHand.cy - arRightHand.cy);
        if (arLaunched) {
          /* Spreading both hands wide apart resets smoothly for another combo */
          if (dist > 510) {
            arSpreadTimer += dt;
            if (arSpreadTimer > 0.85) resetARLaunch();
          } else {
            arSpreadTimer = 0;
          }
          return;
        }
        /* Bring both hands close together -> freeze wheel rotation & count 3-2-1! */
        if (dist < 240) {
          if (!arLockFreeze) {
            arLockFreeze = true;
            arLeftTarget = Math.round(arLeftTarget);
            arRightTarget = Math.round(arRightTarget);
          }
          arCountdown += dt;
          if (arCountdown >= 2.7) {
            openARLaunchCard();
          }
        } else {
          if (arLockFreeze) {
            /* Resuming wheel rotation: re-anchor baseline to current hand pose */
            arLockFreeze = false;
            arCalib = {
              lAng: arLeftHand.angle, lY: arLeftHand.cy, lBase: Math.round(arLeftTarget),
              rAng: arRightHand.angle, rY: arRightHand.cy, rBase: Math.round(arRightTarget)
            };
          }
          arCountdown = Math.max(0, arCountdown - dt * 3.2);
          if (arCalib) {
            var dL = wrapAngle(arLeftHand.angle - arCalib.lAng) * 1.65 + (arLeftHand.cy - arCalib.lY) / 92;
            var dR = -wrapAngle(arRightHand.angle - arCalib.rAng) * 1.65 + (arRightHand.cy - arCalib.rY) / 92;
            arLeftTarget = arCalib.lBase + dL;
            arRightTarget = arCalib.rBase + dR;
          }
        }
      } else if (arState === 'sim') {
        /* Interactive Sim: virtual Left & Right Thumb-Index-Middle triads animate cleanly */
        arSimWarmup = Math.min(1, arSimWarmup + dt * 2.2);
        arLeftHand.ok = arSimWarmup > 0.25;
        arRightHand.ok = arSimWarmup > 0.55;
        arBothReady = arLeftHand.ok && arRightHand.ok;

        var converge = (arSimHolding || arLaunched) ? 1 : 0;
        var tgtLX = converge ? 416 : 342;
        var tgtRX = converge ? 544 : 618;
        var tgtLY = 264 + Math.sin(t * 1.6) * (converge ? 2 : 6);
        var tgtRY = 264 + Math.cos(t * 1.5) * (converge ? 2 : 6);
        arLeftHand.cx += (tgtLX - arLeftHand.cx) * Math.min(1, dt * 11);
        arLeftHand.cy += (tgtLY - arLeftHand.cy) * Math.min(1, dt * 11);
        arRightHand.cx += (tgtRX - arRightHand.cx) * Math.min(1, dt * 11);
        arRightHand.cy += (tgtRY - arRightHand.cy) * Math.min(1, dt * 11);
        /* Virtual hand triad angle reflects current wheel rotation */
        arLeftHand.angle = -0.85 + arLeftPos * 0.55;
        arRightHand.angle = -2.29 - arRightPos * 0.55;

        var mkVirtualTriad = function(h, mirror){
          var a = h.angle;
          h.thumb  = {x: h.cx - Math.cos(a) * 28, y: h.cy - Math.sin(a) * 28};
          h.index  = {x: h.cx + Math.cos(a + (mirror ? 0.95 : -0.95)) * 32, y: h.cy + Math.sin(a + (mirror ? 0.95 : -0.95)) * 32};
          h.middle = {x: h.cx + Math.cos(a) * 32, y: h.cy + Math.sin(a) * 32};
          h.lm = null;
        };
        mkVirtualTriad(arLeftHand, false);
        mkVirtualTriad(arRightHand, true);

        if (!arLaunched && arBothReady) {
          if (arSimHolding) {
            if (!arLockFreeze) {
              arLockFreeze = true;
              arLeftTarget = Math.round(arLeftTarget);
              arRightTarget = Math.round(arRightTarget);
            }
            arCountdown += dt;
            if (arCountdown >= 2.7) openARLaunchCard();
          } else {
            arLockFreeze = false;
            arCountdown = Math.max(0, arCountdown - dt * 3.5);
          }
        }
      }
    }

    /* Draw finger-status header pill above Left & Right wheels */
    function drawFingerBadge(x, y, title, hand, accent){
      ctx.save();
      var bw = 228, bh = 44;
      ctx.fillStyle = hand.ok ? 'rgba(8, 18, 34, 0.86)' : 'rgba(8, 14, 26, 0.68)';
      rr(ctx, x - bw * 0.5, y - bh * 0.5, bw, bh, 7); ctx.fill();
      ctx.strokeStyle = hand.ok ? accent : 'rgba(148, 163, 184, 0.32)';
      ctx.lineWidth = hand.ok ? 1.8 : 1.1; ctx.stroke();

      /* Status dot + concise header */
      ctx.fillStyle = hand.ok ? '#34d399' : 'rgba(148, 163, 184, 0.45)';
      ctx.beginPath(); ctx.arc(x - 62, y - 9, 3.8, 0, 6.28); ctx.fill();
      ctx.fillStyle = hand.ok ? '#ffffff' : '#94a3b8';
      ctx.font = '700 11.5px "Oswald","Arial Narrow",sans-serif';
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText(title, x + 4, y - 9);

      var labels = ['THUMB', 'INDEX', 'MIDDLE'];
      for (var i = 0; i < 3; i++) {
        var bx = x + (i - 1) * 72, by = y + 10;
        ctx.fillStyle = hand.ok ? accent : 'rgba(148, 163, 184, 0.35)';
        ctx.beginPath(); ctx.arc(bx - 22, by, 3.8, 0, 6.28); ctx.fill();
        ctx.fillStyle = hand.ok ? '#e0f2fe' : '#64748b';
        ctx.font = '700 9.5px "Oswald","Arial Narrow",sans-serif';
        ctx.textAlign = 'left';
        ctx.fillText(labels[i], bx - 14, by + 0.5);
      }
      ctx.restore();
    }

    /* Draw glowing Thumb-Index-Middle triad directly over tracked hand */
    function drawHandTriad(h, sideLabel, col){
      if (!h.ok || !h.thumb || !h.index || !h.middle) return;
      ctx.save();
      /* Subtle full 21-joint hand skeleton if MediaPipe landmarks available */
      if (h.lm) {
        var cr = getCamRect();
        ctx.strokeStyle = 'rgba(186, 230, 253, 0.34)';
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        for (var e = 0; e < HAND_EDGES.length; e++) {
          var a = mapLm(h.lm[HAND_EDGES[e][0]], cr), b = mapLm(h.lm[HAND_EDGES[e][1]], cr);
          ctx.moveTo(a.x, a.y);
          ctx.lineTo(b.x, b.y);
        }
        ctx.stroke();
      }
      /* Rotating dial ring around the 3-finger triad */
      ctx.strokeStyle = col;
      ctx.lineWidth = 1.6;
      ctx.globalAlpha = 0.65;
      ctx.beginPath();
      ctx.arc(h.cx, h.cy, 40, h.angle - 1.1, h.angle + 1.1);
      ctx.stroke();
      ctx.globalAlpha = 1;

      /* Glowing Thumb-Index-Middle triad triangle */
      ctx.fillStyle = 'rgba(56, 189, 248, 0.14)';
      ctx.strokeStyle = col;
      ctx.lineWidth = 2.2;
      ctx.beginPath();
      ctx.moveTo(h.thumb.x, h.thumb.y);
      ctx.lineTo(h.index.x, h.index.y);
      ctx.lineTo(h.middle.x, h.middle.y);
      ctx.closePath();
      ctx.fill(); ctx.stroke();

      /* Labeled fingertip nodes: T, I, M */
      var pts = [
        {p: h.thumb,  ch: 'T', c: '#ffa826'},
        {p: h.index,  ch: 'I', c: '#38bdf8'},
        {p: h.middle, ch: 'M', c: '#34d399'}
      ];
      pts.forEach(function(item){
        ctx.fillStyle = '#08101e';
        ctx.strokeStyle = item.c;
        ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.arc(item.p.x, item.p.y, 10, 0, 6.28); ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#ffffff';
        ctx.font = '700 10px "Oswald","Arial Narrow",sans-serif';
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(item.ch, item.p.x, item.p.y + 0.5);
      });

      /* Small side tag under triad */
      ctx.fillStyle = 'rgba(8, 16, 30, 0.82)';
      rr(ctx, h.cx - 18, h.cy + 44, 36, 17, 4); ctx.fill();
      ctx.fillStyle = col;
      ctx.font = '700 10px "Oswald","Arial Narrow",sans-serif';
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText(sideLabel, h.cx, h.cy + 53);
      ctx.restore();
    }

    /* Draw curved Rhythm-Arcade Rotating Wheel (Left = Sectors, Right = Interests) */
    function drawRhythmWheel(side, items, curPos, unlocked, lockedFreeze){
      var isLeft = (side === 'L');
      var pivotX = isLeft ? -110 : W + 110;
      var pivotY = 266;
      var radius = 264;
      var n = items.length;
      var activeIdx = modIdx(curPos, n);
      var activeItem = items[activeIdx];
      var accent = isLeft ? activeItem.col : '#38bdf8';

      ctx.save();
      ctx.globalAlpha = unlocked ? 1 : 0.45;

      /* Curved holographic track arc hugging left/right edge */
      ctx.strokeStyle = lockedFreeze ? '#ffa826' : (unlocked ? 'rgba(56, 189, 248, 0.34)' : 'rgba(148, 163, 184, 0.2)');
      ctx.lineWidth = 2;
      ctx.beginPath();
      if (isLeft) ctx.arc(pivotX, pivotY, radius + 94, -0.58, 0.58);
      else ctx.arc(pivotX, pivotY, radius + 94, Math.PI - 0.58, Math.PI + 0.58);
      ctx.stroke();

      /* Glowing center rhythm-arcade selector notch (▶ / ◀) */
      var notchX = isLeft ? (pivotX + radius + 112) : (pivotX - radius - 112);
      ctx.fillStyle = lockedFreeze ? '#ffa826' : accent;
      ctx.beginPath();
      if (isLeft) {
        ctx.moveTo(notchX + 12, pivotY); ctx.lineTo(notchX - 2, pivotY - 10); ctx.lineTo(notchX - 2, pivotY + 10);
      } else {
        ctx.moveTo(notchX - 12, pivotY); ctx.lineTo(notchX + 2, pivotY - 10); ctx.lineTo(notchX + 2, pivotY + 10);
      }
      ctx.closePath(); ctx.fill();

      /* Render visible wheel slots (-2, -1, 0, +1, +2 around current continuous position) */
      var baseInt = Math.round(curPos);
      var frac = curPos - baseInt;
      for (var rel = -2; rel <= 2; rel++) {
        var idx = (((baseInt + rel) % n) + n) % n;
        var it = items[idx];
        var offset = rel - frac; /* 0 = dead center in selector notch */
        var theta = offset * 0.34;
        var cx = isLeft ? (pivotX + Math.cos(theta) * radius) : (pivotX - Math.cos(theta) * radius);
        var cy = pivotY + Math.sin(theta) * radius;
        var closeness = Math.max(0, 1 - Math.abs(offset) * 0.48);
        var isCenter = Math.abs(offset) < 0.42;
        var w = 186 + closeness * 38;
        var h = 50 + closeness * 20;
        var itemCol = isLeft ? it.col : '#38bdf8';

        arWheelHits.push({side: side, x: cx, y: cy, w: w, h: h, rel: rel});

        ctx.save();
        ctx.globalAlpha = (unlocked ? 1 : 0.45) * (0.28 + closeness * 0.72);
        ctx.fillStyle = isCenter ? 'rgba(10, 20, 38, 0.92)' : 'rgba(8, 14, 26, 0.72)';
        rr(ctx, cx - w * 0.5, cy - h * 0.5, w, h, 8); ctx.fill();

        ctx.strokeStyle = isCenter ? (lockedFreeze ? '#ffa826' : itemCol) : 'rgba(148, 163, 184, 0.28)';
        ctx.lineWidth = isCenter ? 2.4 : 1.1;
        ctx.stroke();

        /* Left/Right colored accent bar */
        ctx.fillStyle = isCenter ? (lockedFreeze ? '#ffa826' : itemCol) : 'rgba(148, 163, 184, 0.35)';
        if (isLeft) ctx.fillRect(cx - w * 0.5 + 2, cy - h * 0.5 + 7, 4, h - 14);
        else ctx.fillRect(cx + w * 0.5 - 6, cy - h * 0.5 + 7, 4, h - 14);

        ctx.textAlign = isLeft ? 'left' : 'right';
        ctx.textBaseline = 'middle';
        var tx = isLeft ? (cx - w * 0.5 + 16) : (cx + w * 0.5 - 16);

        ctx.fillStyle = isCenter ? '#ffffff' : '#cbd5e1';
        ctx.font = (isCenter ? '700 17px' : '600 13.5px') + ' "Oswald","Arial Narrow",sans-serif';
        var label = isLeft ? ((visited[it.id] ? '✓ ' : '') + it.code + ' · ' + it.shortName.toUpperCase()) : it.short;
        ctx.fillText(label, tx, cy - (isCenter ? 8 : 5));

        ctx.fillStyle = isCenter ? '#93c5fd' : '#64748b';
        ctx.font = (isCenter ? '600 11.5px' : '500 10px') + ' "Open Sans",sans-serif';
        ctx.fillText(it.sub, tx, cy + (isCenter ? 12 : 10));
        ctx.restore();
      }
      ctx.restore();
    }

    /* ---------- Two-Hand Rhythm-Arcade Spatial AR Frame Renderer ---------- */
    function drawSpatialAR(now, dt){
      updateTwoHandTracking(now, dt);
      arWheelHits = [];

      /* Smooth spring rotation of Left Sector wheel & Right Interest wheel */
      arLeftPos += (arLeftTarget - arLeftPos) * Math.min(1, dt * 11);
      arRightPos += (arRightTarget - arRightPos) * Math.min(1, dt * 11);

      /* 1. Mirrored Live Webcam Feed OR Stylized Center Mirror Stage */
      if (arState === 'cam' && arVideo && arVideo.readyState >= 2) {
        ctx.save();
        ctx.translate(W, 0);
        ctx.scale(-1, 1);
        var cr = getCamRect();
        /* Keep user clearly visible & natural in the center! */
        ctx.filter = 'contrast(1.04) brightness(0.95)';
        ctx.drawImage(arVideo, cr.ox, cr.oy, cr.dw, cr.dh);
        ctx.restore();
        /* Subtle side scrims ONLY under left/right wheels so user's face in center stays bright & clear */
        var lScrim = ctx.createLinearGradient(0, 0, 290, 0);
        lScrim.addColorStop(0, 'rgba(6, 12, 24, 0.72)');
        lScrim.addColorStop(1, 'rgba(6, 12, 24, 0)');
        ctx.fillStyle = lScrim; ctx.fillRect(0, 0, 290, H);
        var rScrim = ctx.createLinearGradient(W, 0, W - 290, 0);
        rScrim.addColorStop(0, 'rgba(6, 12, 24, 0.72)');
        rScrim.addColorStop(1, 'rgba(6, 12, 24, 0)');
        ctx.fillStyle = rScrim; ctx.fillRect(W - 290, 0, 290, H);
      } else {
        var bg = ctx.createLinearGradient(0, 0, 0, H);
        bg.addColorStop(0, '#070e1c');
        bg.addColorStop(0.55, '#0c1930');
        bg.addColorStop(1, '#070c16');
        ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
        /* Center user-mirror camera guide silhouette (shows where your live webcam appears!) */
        ctx.save();
        var glow = ctx.createRadialGradient(W * 0.5, 250, 20, W * 0.5, 250, 220);
        glow.addColorStop(0, 'rgba(56, 189, 248, 0.14)');
        glow.addColorStop(1, 'rgba(0, 0, 0, 0)');
        ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);
        /* Subtle mirror silhouette outline */
        ctx.strokeStyle = 'rgba(125, 211, 252, 0.22)';
        ctx.lineWidth = 1.6;
        ctx.setLineDash([5, 6]);
        ctx.beginPath(); ctx.arc(W * 0.5, 198, 42, 0, 6.28); ctx.stroke();
        ctx.beginPath(); ctx.arc(W * 0.5, 368, 108, Math.PI * 1.15, Math.PI * 1.85); ctx.stroke();
        ctx.setLineDash([]);
        ctx.restore();
      }

      /* 2. Curved Left (Sector) & Right (Interest) Rhythm-Arcade Wheels */
      drawRhythmWheel('L', TOWNS, arLeftPos, arBothReady, arLockFreeze);
      drawRhythmWheel('R', FOCUSES, arRightPos, arBothReady, arLockFreeze);

      /* 3. Top Finger-Tracking Indicator Headers above each UI */
      var curTw = TOWNS[modIdx(arLeftTarget, TOWNS.length)];
      var curFc = FOCUSES[modIdx(arRightTarget, FOCUSES.length)];
      drawFingerBadge(146, 38, 'LEFT · SECTOR', arLeftHand, curTw.col);
      drawFingerBadge(W - 146, 38, 'RIGHT · INTEREST', arRightHand, '#38bdf8');

      /* 4. Live Thumb-Index-Middle Triads drawn directly over both hands */
      drawHandTriad(arLeftHand, 'L', arLockFreeze ? '#ffa826' : curTw.col);
      drawHandTriad(arRightHand, 'R', arLockFreeze ? '#ffa826' : '#38bdf8');

      /* 5. Top-Center Concise Status Pill (only when camera or sim is active) */
      if (!arLaunched && arState !== 'gate') {
        var topMsg, topStroke = 'rgba(56, 189, 248, 0.45)', topFg = '#e0f2fe';
        if (arState === 'cam' && arModelLoading) {
          topMsg = 'TRACKER…';
        } else if (!arBothReady) {
          topMsg = arLeftHand.ok ? 'RAISE RIGHT HAND' : (arRightHand.ok ? 'RAISE LEFT HAND' : 'RAISE BOTH HANDS');
          topFg = '#fde68a'; topStroke = 'rgba(250, 204, 21, 0.5)';
        } else if (arLockFreeze) {
          topMsg = 'LOCKED';
          topFg = '#ffa826'; topStroke = '#ffa826';
        } else {
          topMsg = curTw.shortName.toUpperCase() + '  ×  ' + curFc.short;
        }
        drawPill(W * 0.5, 38, topMsg, 'rgba(8, 16, 30, 0.9)', topFg, topStroke);
      }

      /* 6. Hands-Close-Together Convergence Bridge + Bold 3-2-1 Countdown Ring */
      if (arBothReady && arCountdown > 0.04 && !arLaunched) {
        var frac = Math.min(1, arCountdown / 2.7);
        var num = Math.max(1, 3 - Math.floor(arCountdown / 0.9));
        var mx = (arLeftHand.cx + arRightHand.cx) * 0.5;
        var my = (arLeftHand.cy + arRightHand.cy) * 0.5;

        ctx.save();
        /* Energy bridge connecting both hands */
        ctx.strokeStyle = '#ffa826';
        ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(arLeftHand.cx, arLeftHand.cy); ctx.lineTo(arRightHand.cx, arRightHand.cy); ctx.stroke();

        /* Central countdown medallion */
        ctx.fillStyle = 'rgba(8, 16, 30, 0.92)';
        ctx.beginPath(); ctx.arc(mx, my, 52, 0, 6.28); ctx.fill();
        ctx.strokeStyle = 'rgba(255, 168, 38, 0.28)';
        ctx.lineWidth = 6;
        ctx.beginPath(); ctx.arc(mx, my, 52, 0, 6.28); ctx.stroke();

        ctx.strokeStyle = '#ffa826';
        ctx.lineWidth = 6;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.arc(mx, my, 52, -Math.PI * 0.5, -Math.PI * 0.5 + frac * Math.PI * 2);
        ctx.stroke();

        ctx.fillStyle = '#ffffff';
        ctx.font = '700 46px "Oswald","Arial Narrow",sans-serif';
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(String(num), mx, my + 2);

        drawPill(mx, my + 74, curTw.shortName.toUpperCase() + '  ×  ' + curFc.short, 'rgba(8,16,30,0.92)', '#ffa826', '#ffa826');
        ctx.restore();
      }

      /* 7. Celebratory shockwaves */
      for (var ri = rings.length - 1; ri >= 0; ri--) {
        var rg = rings[ri]; rg.r += 4.5; rg.a -= 0.032;
        if (rg.a <= 0) { rings.splice(ri, 1); continue; }
        ctx.save();
        ctx.strokeStyle = rg.col; ctx.globalAlpha = rg.a; ctx.lineWidth = 2.8;
        ctx.beginPath(); ctx.arc(rg.x, rg.y, rg.r, 0, 6.28); ctx.stroke();
        ctx.restore();
      }
    }

    /* ---------- Main Frame Loop ---------- */
    function drawScene(now){
      var dt = arLastFrameTs ? Math.min(0.05, (now - arLastFrameTs) / 1000) : 0.016;
      arLastFrameTs = now;
      t += 0.032;

      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W, H);

      if (imode === 'ar') {
        drawSpatialAR(now, dt);
        requestAnimationFrame(drawScene);
        return;
      }

      /* Circular iris transition */
      if (wipe) {
        wipe.p += 0.068;
        if (wipe.phase === 'close' && wipe.p >= 1) {
          wipe.p = 0; wipe.phase = 'open';
          if (wipe.onMid) wipe.onMid();
        } else if (wipe.phase === 'open' && wipe.p >= 1) {
          wipe = null;
        }
      }

      /* Movement in isometric grid coordinates */
      var dgx = 0, dgy = 0, moving = false;
      if (!wipe) {
        var sx = 0, sy = 0;
        if (keys['w'] || keys['arrowup']) sy -= 1;
        if (keys['s'] || keys['arrowdown']) sy += 1;
        if (keys['a'] || keys['arrowleft']) sx -= 1;
        if (keys['d'] || keys['arrowright']) sx += 1;

        var speed = 0.072;
        if (sx || sy) {
          var sl = Math.hypot(sx, sy);
          sx /= sl; sy /= sl;
          dgx = (sx + sy) * speed;
          dgy = (sy - sx) * speed;
          player.dir = vecToDir(sx, sy);
          moving = true;
        } else if (target) {
          var tx = target.gx - player.gx, ty = target.gy - player.gy;
          var dist = Math.hypot(tx, ty);
          if (dist > 0.14) {
            dgx = (tx / dist) * speed * 1.15;
            dgy = (ty / dist) * speed * 1.15;
            player.dir = vecToDir(dgx - dgy, (dgx + dgy) * 0.5);
            moving = true;
          } else {
            var hitTarget = target; target = null;
            if (hitTarget.enter) enterTown(hitTarget.enter);
            else if (hitTarget.exit) exitTown();
            else if (hitTarget.station) setStation(hitTarget.station, true);
          }
        }

        if (moving) {
          var nx = player.gx + dgx, ny = player.gy + dgy;
          var limMin = mode === 'overworld' ? 0.35 : 0.95;
          var limMax = (mode === 'overworld' ? OW_N : TW_N) - 1.15;
          nx = Math.max(limMin, Math.min(limMax, nx));
          ny = Math.max(limMin, Math.min(limMax, ny));
          if (!isSolid(nx, ny)) { player.gx = nx; player.gy = ny; }
          else if (!isSolid(nx, player.gy)) { player.gx = nx; }
          else if (!isSolid(player.gx, ny)) { player.gy = ny; }
          else { target = null; }
          player.anim += 0.24;
          if (Math.random() < 0.25) {
            var dpt = isoToScreen(player.gx, player.gy);
            dust.push({x: dpt.x, y: dpt.y + 18, r: 2.2, a: .55});
          }
        }

        if (mode === 'overworld' && now > exitGraceUntil) {
          var hitTw = TOWNS.find(function(tw){ return Math.hypot(player.gx - tw.gx, player.gy - tw.gy) < 0.68; });
          if (hitTw) enterTown(hitTw);
        } else if (mode === 'town' && currentTown) {
          if (Math.hypot(player.gx - EXIT_TILE.gx, player.gy - EXIT_TILE.gy) < 0.56) {
            exitTown();
          } else {
            STATIONS.forEach(function(st){
              if (Math.hypot(player.gx - st.gx, player.gy - st.gy) < 0.65 && activeStation !== st.id) {
                setStation(st.id, true);
              }
            });
          }
        }
      }

      /* Rich atmospheric backdrop */
      var bgGrad = ctx.createLinearGradient(0, 0, 0, H);
      if (mode === 'overworld') { bgGrad.addColorStop(0, '#121722'); bgGrad.addColorStop(1, '#1c2434'); }
      else { bgGrad.addColorStop(0, currentTown.skyTop); bgGrad.addColorStop(1, currentTown.skyBot); }
      ctx.fillStyle = bgGrad; ctx.fillRect(0, 0, W, H);

      var spot = ctx.createRadialGradient(W * 0.5, H * 0.45, 40, W * 0.5, H * 0.48, 460);
      var spotCol = mode === 'overworld' ? 'rgba(255,196,120,0.09)'
        : (currentTown.id === 'phd' ? 'rgba(56,189,248,0.14)'
        : (currentTown.id === 'collab' ? 'rgba(245,158,11,0.11)' : 'rgba(255,220,180,0.12)'));
      spot.addColorStop(0, spotCol); spot.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = spot; ctx.fillRect(0, 0, W, H);

      if (mode === 'town' && currentTown && currentTown.id === 'phd') {
        ctx.fillStyle = 'rgba(186,230,253,0.45)';
        for (var st = 0; st < 28; st++) {
          var sxp = ((st * 137) % 920) + 20, syp = ((st * 73) % 150) + 12;
          ctx.globalAlpha = 0.25 + 0.4 * Math.abs(Math.sin(t * 0.8 + st));
          ctx.fillRect(sxp, syp, 2, 2);
        }
        ctx.globalAlpha = 1;
      }

      var p = proj();
      var bmap = mode === 'overworld' ? OW_BLDGS : TOWN_MAPS[currentTown.id].bldgs;
      var gfn  = mode === 'overworld' ? owGround : TOWN_MAPS[currentTown.id].ground;
      var vehs = mode === 'overworld' ? OW_VEHICLES : TOWN_MAPS[currentTown.id].vehicles;

      for (var dsum = 0; dsum <= 2 * (p.n - 1); dsum++) {
        for (var gx = 0; gx < p.n; gx++) {
          var gy = dsum - gx;
          if (gy < 0 || gy >= p.n) continue;
          if (bmap[gx + ',' + gy]) continue;
          drawSprite(gfn(gx, gy), gx, gy, 0);
        }
      }

      var pulse = 0.65 + Math.sin(t * 4) * 0.28;
      if (mode === 'overworld') {
        TOWNS.forEach(function(tw){
          var near = Math.hypot(player.gx - tw.gx, player.gy - tw.gy) < 1.3;
          drawIsoDiamond(tw.gx, tw.gy, 38, 19, near ? tw.col : 'rgba(255,255,255,0.14)', tw.col, near ? 3 : 2);
          ctx.save(); ctx.globalAlpha = pulse;
          drawIsoDiamond(tw.gx, tw.gy, 26, 13, null, '#ffffff', 1.8);
          ctx.restore();
        });
      } else if (currentTown) {
        STATIONS.forEach(function(st){
          var on = activeStation === st.id;
          drawIsoDiamond(st.gx, st.gy, 38, 19, on ? currentTown.col : 'rgba(255,255,255,0.12)', currentTown.col, on ? 3 : 2);
          if (on) {
            ctx.save(); ctx.globalAlpha = pulse;
            drawIsoDiamond(st.gx, st.gy, 46, 23, null, '#ffffff', 1.6);
            ctx.restore();
          }
        });
        drawIsoDiamond(EXIT_TILE.gx, EXIT_TILE.gy, 36, 18, 'rgba(18,16,15,0.78)', currentTown.col, 2.2);
      }

      for (var j = dust.length - 1; j >= 0; j--) {
        var ds = dust[j]; ds.a -= 0.032; ds.r += 0.14;
        if (ds.a <= 0) { dust.splice(j, 1); continue; }
        ctx.fillStyle = 'rgba(255,255,255,' + (ds.a * 0.4) + ')';
        ctx.beginPath(); ctx.arc(ds.x, ds.y, ds.r, 0, 6.28); ctx.fill();
      }
      for (var i = rings.length - 1; i >= 0; i--) {
        var rg = rings[i]; rg.r += 3.2; rg.a -= 0.036;
        if (rg.a <= 0) { rings.splice(i, 1); continue; }
        ctx.save(); ctx.strokeStyle = rg.col; ctx.globalAlpha = rg.a; ctx.lineWidth = 2.6;
        ctx.beginPath(); ctx.ellipse(rg.x, rg.y, rg.r, rg.r * 0.5, 0, 0, 6.28); ctx.stroke();
        ctx.restore();
      }

      var drawables = [];
      Object.keys(bmap).forEach(function(key){
        var sp = key.split(','), bgx = +sp[0], bgy = +sp[1];
        drawables.push({depth: bgx + bgy, kind: 'bldg', gx: bgx, gy: bgy, spec: bmap[key]});
      });
      vehs.forEach(function(v){ drawables.push({depth: v.gx + v.gy + 0.12, kind: 'veh', v: v}); });
      drawables.push({depth: player.gx + player.gy + 0.18, kind: 'player'});
      drawables.sort(function(a, b){ return a.depth - b.depth; });

      drawables.forEach(function(item){
        if (item.kind === 'bldg') {
          var baseK = item.spec[0], stack = item.spec[1];
          drawSprite(baseK, item.gx, item.gy, 0);
          var dz = 46;
          for (var si = 0; si < stack.length; si++) {
            var sk = stack[si], isRoof = sk.indexOf('_rf') !== -1;
            drawSprite(sk, item.gx, item.gy, isRoof ? dz - 2 : dz);
            dz += 27;
          }
        } else if (item.kind === 'veh') {
          drawSprite(item.v.k, item.v.gx, item.v.gy, item.v.dz);
        } else {
          var ppt = isoToScreen(player.gx, player.gy);
          var avId = AVATARS[avatarIdx].id;
          ctx.fillStyle = 'rgba(0,0,0,0.34)';
          ctx.beginPath(); ctx.ellipse(ppt.x, ppt.y + 18, avId === 'cruiser' ? 15 : 12, 6, 0, 0, 6.28); ctx.fill();
          var bob = moving ? Math.abs(Math.sin(player.anim * 1.4)) * 2.2 : Math.sin(t * 2.5) * 0.7;
          if (avId === 'explorer') {
            var ef = moving ? (1 + (Math.floor(player.anim) % 4)) : 0;
            drawSprite('exp_' + player.dir + '_' + ef, player.gx, player.gy, 30 + bob);
          } else if (avId === 'minigamer') {
            var mf = moving ? (1 + (Math.floor(player.anim) % 2)) : 0;
            drawSprite('mini_' + player.dir + '_' + mf, player.gx, player.gy, 29 + bob);
          } else if (avId === 'cruiser') {
            drawSprite('drv_' + player.dir, player.gx, player.gy, 23 + (moving ? Math.sin(player.anim * 2.4) * 1.1 : 0));
          } else if (avId === 'citizen') {
            var uk = (player.dir === 7 || player.dir === 0 || player.dir === 6) ? 'urb_n'
              : (player.dir === 1 || player.dir === 2) ? 'urb_e'
              : (player.dir === 4 || player.dir === 5) ? 'urb_w' : 'urb_s';
            drawSprite(uk, player.gx, player.gy, 29 + bob);
          } else {
            drawStudioPawn(player.gx, player.gy, bob);
          }
        }
      });

      if (mode === 'overworld') {
        TOWNS.forEach(function(tw){
          var vis = !!visited[tw.id];
          var near = Math.hypot(player.gx - tw.gx, player.gy - tw.gy) < 1.3;
          var lpt = isoToScreen(tw.labelGx, tw.labelGy);
          var lx = Math.max(96, Math.min(W - 96, lpt.x));
          var ly = Math.max(24, Math.min(H - 22, lpt.y - 4));
          drawPill(lx, ly, (vis ? '✓ ' : '') + tw.shortName.toUpperCase(),
            near ? (tw.btnCol || tw.col) : 'rgba(15,18,26,0.9)', '#ffffff', tw.col);
        });
        if (!hasMoved) {
          var hpt = isoToScreen(player.gx, player.gy);
          drawPill(hpt.x, hpt.y - 54 + Math.sin(t * 3.2) * 3, 'WASD / TAP', '#14171f', '#ffa826', 'rgba(255,168,38,0.6)');
        }
      } else if (currentTown) {
        STATIONS.forEach(function(st, idx){
          var spt = isoToScreen(st.gx, st.gy);
          var on = activeStation === st.id;
          var bob = on ? Math.sin(t * 4) * 3 : 0;
          drawPill(spt.x, spt.y - 16 + bob, (idx + 1) + ' · ' + currentTown.stNames[idx].toUpperCase(),
            on ? currentTown.col : 'rgba(15,18,26,0.88)',
            (on && currentTown.dark) ? '#0b101b' : '#ffffff',
            currentTown.col);
        });
        var expt = isoToScreen(EXIT_TILE.gx, EXIT_TILE.gy);
        drawPill(expt.x, expt.y + 16, '▼ EXIT', 'rgba(15,18,26,0.92)', '#ffffff', currentTown.col);
      }

      if (wipe) {
        var maxR = Math.hypot(W, H) * 0.78;
        var rad = wipe.phase === 'close' ? maxR * (1 - wipe.p * wipe.p) : maxR * Math.sqrt(wipe.p);
        ctx.save();
        ctx.fillStyle = '#0e1015';
        ctx.beginPath(); ctx.rect(0, 0, W, H);
        ctx.arc(wipe.cx, wipe.cy, Math.max(0, rad), 0, 6.28, true);
        ctx.fill('evenodd');
        ctx.strokeStyle = wipe.col; ctx.lineWidth = 4;
        ctx.beginPath(); ctx.arc(wipe.cx, wipe.cy, Math.max(0, rad), 0, 6.28); ctx.stroke();
        ctx.restore();
      }

      requestAnimationFrame(drawScene);
    }

    updateCount();
    setInteractionMode(imode, rootEl.dataset.rpgAutostart === '1');
    requestAnimationFrame(drawScene);

    return {
      activate: function(){
        if (imode === 'ar' && arState === 'gate') startWebcamAR();
      },
      deactivate: function(){
        stopCamera();
        arStarting = false;
        if (arState === 'cam') {
          arState = 'gate';
          if (arGate) arGate.hidden = false;
          if (camStopBtn) camStopBtn.hidden = true;
          if (locEl) locEl.textContent = 'SPATIAL AR';
        }
      }
    };
  }

  window.initTamuRPG = initRPG;
  document.addEventListener('DOMContentLoaded', function(){
    document.querySelectorAll('[data-rpg]').forEach(function(el){
      if (el.dataset.rpgManual === '1') return;
      initRPG(el, {prefix: el.dataset.rpgPrefix || 'TAMU Game Lab'});
    });
  });
})();
