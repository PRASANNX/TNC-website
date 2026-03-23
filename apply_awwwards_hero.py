import re

filepath = '/Users/prasannxabhi/Desktop/Untitled folder/index.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

hero_html = """<!-- HERO -->
<section class="hero">
  <div class="hero-bg"></div>
  <div class="hero-overlay"></div>
  <div class="hero-content">
    <div class="hero-text-block">
      <div class="hero-kicker">The Neighbourhood Collective</div>
      <h1 class="hero-title-main">
        <span class="hl-line"><span class="hl-word offset">Redefining</span></span>
        <span class="hl-line"><span class="hl-word indent">luxury real estate</span></span>
        <span class="hl-line"><span class="hl-word italic">in Indore.</span></span>
      </h1>
      <div class="hero-sub">Curated properties. Serious buyers. No chaos.</div>
    </div>
    <div class="hero-bottom-lockup">
      <div class="hero-scroll">
        <div class="hero-scroll-line"></div>
        <span class="hero-scroll-text">Scroll to explore</span>
      </div>
    </div>
  </div>
</section>"""
content = re.sub(r'<!-- HERO -->(.*?)<!-- MANIFESTO STRIP -->', hero_html + '\n\n<!-- MANIFESTO STRIP -->', content, flags=re.DOTALL)

hero_css = """/* ========== HERO (AWWWARDS STYLE) ========== */
.hero {
  height: 100vh; min-height: 800px; width: 100vw;
  display: flex; flex-direction: column; justify-content: flex-end; align-items: flex-start;
  position: relative; overflow: hidden; background: #121212; padding: 0 100px 80px;
}
.hero-bg {
  position: absolute; top: -5%; left: -5%; width: 110%; height: 110%;
  background: url('https://images.unsplash.com/photo-1628170068307-2a4fe5a10ee9?q=80&w=2670&auto=format&fit=crop') center/cover no-repeat;
  z-index: 0; filter: brightness(0.6) contrast(1.1);
  animation: heroZoomIn 15s ease-out forwards;
}
.hero-overlay {
  position: absolute; top: 0; left: 0; right: 0; bottom: 0; z-index: 1;
  background: linear-gradient(to bottom, rgba(24,37,26,0.3) 0%, rgba(24,37,26,0.1) 40%, rgba(24,37,26,0.85) 100%);
}
.hero-content {
  position: relative; z-index: 2; width: 100%; display: flex; flex-direction: column; gap: 60px;
}
.hero-text-block { width: 100%; }

.hero-kicker {
  font-family: 'Montserrat', sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 6px;
  color: #9EB18B; text-transform: uppercase; margin-bottom: 40px;
  opacity: 0; transform: translateY(20px); animation: fadeUp 1s cubic-bezier(0.16, 1, 0.3, 1) 0.5s forwards;
}

.hero-title-main { margin: 0; padding: 0; display: flex; flex-direction: column; gap: 0; }
.hl-line { overflow: hidden; display: block; line-height: 0.95; }
.hl-word {
  display: inline-block; font-family: 'Instrument Serif', serif; font-size: 9vw;
  color: #FFF5CA; font-weight: 400; white-space: nowrap; letter-spacing: -2px;
  opacity: 0; transform: translateY(100%) rotate(3deg); transform-origin: top left;
  animation: revealWord 1.2s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}
.hl-line:nth-child(1) .hl-word { animation-delay: 0.6s; }
.hl-line:nth-child(2) .hl-word { animation-delay: 0.75s; color: rgba(255,245,202,0.85); }
.hl-line:nth-child(3) .hl-word { animation-delay: 0.9s; }

.hl-word.offset { margin-left: -5px; }
.hl-word.indent { margin-left: 12vw; }
.hl-word.italic { font-style: italic; color: #9EB18B; margin-left: 24vw; }

.hero-sub {
  font-family: 'Inter', sans-serif; font-size: 22px; font-weight: 300;
  color: #FFF5CA; opacity: 0; transform: translateY(20px);
  animation: fadeUp 1s cubic-bezier(0.16, 1, 0.3, 1) 1.2s forwards;
  max-width: 600px; margin-top: 40px; border-left: 1px solid rgba(255,245,202,0.3); padding-left: 24px;
}

.hero-bottom-lockup {
  display: flex; justify-content: flex-start; width: 100%;
  opacity: 0; transform: translateY(20px);
  animation: fadeUp 1s cubic-bezier(0.16, 1, 0.3, 1) 1.5s forwards;
}
.hero-scroll { display: flex; align-items: center; gap: 24px; }
.hero-scroll-text { font-family: 'Montserrat', sans-serif; font-size: 9px; letter-spacing: 4px; color: rgba(158,177,139,0.8); text-transform: uppercase; font-weight: 500; }
.hero-scroll-line { width: 80px; height: 1px; background: linear-gradient(to right, #9EB18B, transparent); animation: scrollPulse 2s ease-in-out infinite; }

@keyframes heroZoomIn {
  0% { transform: scale(1.1) translateY(-2%); }
  100% { transform: scale(1) translateY(0); }
}
@keyframes fadeUp {
  0% { opacity: 0; transform: translateY(20px); }
  100% { opacity: 1; transform: translateY(0); }
}
@keyframes revealWord {
  0% { opacity: 0; transform: translateY(100%) rotate(5deg); }
  100% { opacity: 1; transform: translateY(0) rotate(0); }
}"""
content = re.sub(r'/\* ========== HERO ==========\*/(.*?)/\* ========== IMAGE SIZING ==========\*/', hero_css + '\n\n/* ========== IMAGE SIZING ========== */', content, flags=re.DOTALL)
content = re.sub(r'/\* ========== HERO ========== \*/(.*?)/\* ========== IMAGE SIZING ========== \*/', hero_css + '\n\n/* ========== IMAGE SIZING ========== */', content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
