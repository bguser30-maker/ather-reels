import io
p = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html'
s = io.open(p, encoding='utf-8').read()

# ---------- CSS: add camera wrapper + S1 red flood + S2 dark text ----------
s = s.replace(
    ".sc{z-index:2}",
    ".sc{z-index:2}\n.cam{position:absolute;inset:0;will-change:transform;transform-origin:50% 50%}\n"
    "#rf1{position:absolute;inset:0;background:#F34F50;z-index:1;clip-path:inset(0 0 0 100%)}\n"
    "#s1 .cam{z-index:2}"
)

# S1 row centred
s = s.replace("#s1 .row1{position:absolute;left:118px;top:292px;display:flex;gap:24px;align-items:baseline}",
              "#s1 .row1{position:absolute;left:0;right:0;top:470px;display:flex;gap:24px;align-items:baseline;justify-content:center}")
s = s.replace("#s1 .small{position:absolute;left:120px;top:640px;", "#s1 .small{position:absolute;left:0;right:0;text-align:center;top:640px;")

# S2 text dark (matches reference dark-on-red)
s = s.replace("#s2 .txt{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#FFF7F7}",
              "#s2 .txt{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#2A0B0B}")
s = s.replace("#s2 .spark{position:absolute;font-size:54px;opacity:0;color:#FFF}",
              "#s2 .spark{position:absolute;font-size:54px;opacity:0;color:#FFF8F8}")

# ---------- HTML: cam wrappers ----------
s = s.replace('  <div class="sc" id="s1">\n    <div class="row1" id="row1">',
              '  <div class="sc" id="s1">\n   <div class="cam" id="c1">\n    <div class="row1" id="row1">')
s = s.replace('    <div class="small" id="s1s">no camera, no crew \u2014 just the timeline</div>\n  </div>',
              '    <div class="small" id="s1s">no camera, no crew \u2014 just the timeline</div>\n   </div>\n   <div id="rf1"></div>\n  </div>')

s = s.replace('  <div class="sc" id="s2">\n    <div class="bloom" id="bloom"></div>',
              '  <div class="sc" id="s2">\n   <div class="cam" id="c2">\n    <div class="bloom" id="bloom"></div>')
s = s.replace('    <div class="spark" id="sp2" style="left:880px;top:770px;font-size:34px">\u2726</div>\n  </div>',
              '    <div class="spark" id="sp2" style="left:880px;top:770px;font-size:34px">\u2726</div>\n   </div>\n  </div>')

s = s.replace('  <div class="sc" id="s3">\n    <div class="ring" id="ring"></div>',
              '  <div class="sc" id="s3">\n   <div class="cam" id="c3">\n    <div class="ring" id="ring"></div>\n    <div id="orbit3">')
s = s.replace('    <div class="ic" id="ic4"><svg viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="#111114"/><circle cx="60" cy="46" r="16" fill="#fff"/><path d="M28 100c4-18 18-26 32-26s28 8 32 26z" fill="#fff"/></svg></div>\n  </div>',
              '    <div class="ic" id="ic4"><svg viewBox="0 0 120 120"><rect width="120" height="120" rx="28" fill="#111114"/><circle cx="60" cy="46" r="16" fill="#fff"/><path d="M28 100c4-18 18-26 32-26s28 8 32 26z" fill="#fff"/></svg></div>\n    </div>\n   </div>\n  </div>')

s = s.replace('  <div class="sc" id="s4">\n    <div class="card" id="card4">',
              '  <div class="sc" id="s4">\n   <div class="cam" id="c4">\n    <div id="bloom4"></div>\n    <div class="card" id="card4">')
s = s.replace('        <div class="ends"><span>Day 1</span><span>Day 30</span></div></div>\n    </div>\n  </div>',
              '        <div class="ends"><span>Day 1</span><span>Day 30</span></div></div>\n    </div>\n   </div>\n  </div>')

s = s.replace('  <div class="sc" id="s5">\n    <div class="vign"></div>\n    <div class="line"><span id="type5"></span><span class="caret" id="car5"></span></div>\n  </div>',
              '  <div class="sc" id="s5">\n   <div class="cam" id="c5">\n    <div class="vign"></div>\n    <div class="line"><span id="type5"></span><span class="caret" id="car5"></span></div>\n   </div>\n  </div>')

s = s.replace('  <div class="sc" id="s6">\n    <div class="bgd"></div>',
              '  <div class="sc" id="s6">\n   <div class="cam" id="c6">\n    <div class="bgd"></div>')
s = s.replace('    <div class="chip" id="ch2" style="left:300px;top:1010px;font-size:46px">behind me</div>\n  </div>',
              '    <div class="chip" id="ch2" style="left:300px;top:1010px;font-size:46px">behind me</div>\n   </div>\n  </div>')

# S8/S9 cameras
s = s.replace('  <div class="sc" id="s8">\n    <div class="bgd"></div>',
              '  <div class="sc" id="s8">\n   <div class="cam" id="c8">\n    <div class="bgd"></div>')
s = s.replace('    <div class="tail" id="t8">all of it, in public.</div>\n  </div>',
              '    <div class="tail" id="t8">all of it, in public.</div>\n   </div>\n  </div>')
s = s.replace('  <div class="sc" id="s9">\n    <div class="bgd" id="bg9"></div>',
              '  <div class="sc" id="s9">\n   <div class="cam" id="c9">\n    <div class="bgd" id="bg9"></div>')
s = s.replace('      <div class="chip" id="c9c" style="left:322px;top:1006px">Ather Code</div>\n    </div>\n  </div>',
              '      <div class="chip" id="c9c" style="left:322px;top:1006px">Ather Code</div>\n    </div>\n   </div>\n  </div>')

io.open(p, 'w', encoding='utf-8').write(s)
print('html/css patched')
