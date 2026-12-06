"""Full-screen 3D cartoon Welcome Experience for SAHU – Smart Services.

Built with Streamlit Custom Components v2 (`st.components.v2.component`) so
the animated fantasy service city, interactive SAHU robot mascot, clouds,
stars, glowing particles, and CTA buttons (`Get Started` & `Explore Services`)
communicate natively with Python navigation state.
"""

from __future__ import annotations

import streamlit as st

_WELCOME_HTML = """
<div class="sahu-welcome-stage">
  <div class="sahu-sky-glow"></div>
  <div class="sahu-stars" aria-hidden="true">
    <span class="star s1"></span><span class="star s2"></span><span class="star s3"></span>
    <span class="star s4"></span><span class="star s5"></span><span class="star s6"></span>
    <span class="star s7"></span><span class="star s8"></span><span class="star s9"></span>
    <span class="star s10"></span>
  </div>

  <!-- Drifting Pastel Cartoon Clouds -->
  <div class="sahu-cloud c1" aria-hidden="true"></div>
  <div class="sahu-cloud c2" aria-hidden="true"></div>
  <div class="sahu-cloud c3" aria-hidden="true"></div>

  <!-- Floating 3D Service Orbs -->
  <div class="sahu-orb orb-clean" title="Home Cleaning"><span>&#10024;</span> Cleaning</div>
  <div class="sahu-orb orb-plumb" title="Plumbing"><span>&#128295;</span> Plumbing</div>
  <div class="sahu-orb orb-elec" title="Electrician"><span>&#9889;</span> Electrician</div>
  <div class="sahu-orb orb-ac" title="AC Repair"><span>&#10052;&#65039;</span> AC Repair</div>
  <div class="sahu-orb orb-paint" title="Painting"><span>&#127912;</span> Painting</div>

  <!-- Fantasy Service City Skyline -->
  <svg class="sahu-city-svg" viewBox="0 0 1200 320" preserveAspectRatio="none" aria-hidden="true">
    <defs>
      <linearGradient id="ct1" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#A78BFA" stop-opacity="0.92"/>
        <stop offset="100%" stop-color="#5B21B6" stop-opacity="0.95"/>
      </linearGradient>
      <linearGradient id="ct2" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#67E8F9" stop-opacity="0.9"/>
        <stop offset="100%" stop-color="#0E7490" stop-opacity="0.95"/>
      </linearGradient>
      <linearGradient id="ct3" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#F9A8D4" stop-opacity="0.9"/>
        <stop offset="100%" stop-color="#BE185D" stop-opacity="0.95"/>
      </linearGradient>
      <linearGradient id="ct4" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#FDBA74" stop-opacity="0.9"/>
        <stop offset="100%" stop-color="#EA580C" stop-opacity="0.95"/>
      </linearGradient>
    </defs>
    <!-- Rainbow Service Bridge -->
    <path d="M 140 280 Q 600 90 1060 280" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="18" stroke-linecap="round"/>
    <!-- Left Towers -->
    <rect x="30" y="110" width="95" height="210" rx="22" fill="url(#ct1)"/>
    <rect x="140" y="65" width="115" height="255" rx="26" fill="url(#ct2)"/>
    <rect x="275" y="135" width="100" height="185" rx="22" fill="url(#ct3)"/>
    <rect x="390" y="165" width="85" height="155" rx="20" fill="url(#ct4)"/>
    <!-- Right Towers -->
    <rect x="725" y="160" width="85" height="160" rx="20" fill="url(#ct4)"/>
    <rect x="825" y="125" width="105" height="195" rx="22" fill="url(#ct3)"/>
    <rect x="945" y="60" width="120" height="260" rx="26" fill="url(#ct2)"/>
    <rect x="1080" y="115" width="95" height="205" rx="22" fill="url(#ct1)"/>
    <!-- Glowing Windows -->
    <g fill="#FEF08A" opacity="0.9">
      <rect x="54" y="140" width="18" height="18" rx="5"/><rect x="84" y="140" width="18" height="18" rx="5"/>
      <rect x="166" y="96" width="22" height="22" rx="6"/><rect x="205" y="96" width="22" height="22" rx="6"/>
      <rect x="166" y="136" width="22" height="22" rx="6"/><rect x="205" y="136" width="22" height="22" rx="6"/>
      <rect x="972" y="92" width="22" height="22" rx="6"/><rect x="1012" y="92" width="22" height="22" rx="6"/>
      <rect x="972" y="132" width="22" height="22" rx="6"/><rect x="1012" y="132" width="22" height="22" rx="6"/>
      <rect x="850" y="156" width="18" height="18" rx="5"/><rect x="884" y="156" width="18" height="18" rx="5"/>
    </g>
    <!-- Foreground Rolling Clouds / Hills -->
    <path d="M 0 280 Q 220 220 450 272 T 900 264 T 1200 275 L 1200 320 L 0 320 Z" fill="rgba(30, 27, 75, 0.55)"/>
  </svg>

  <!-- Main Foreground Content -->
  <div class="sahu-welcome-grid">
    <div class="sahu-copy-col">
      <div class="sahu-logo-badge">
        <span class="sahu-logo-dot"></span>
        <span>SAHU SMART CITY</span>
      </div>

      <h1 class="sahu-hero-title">Welcome to <span class="sahu-glow-word">SAHU</span></h1>
      <p class="sahu-hero-sub">Your Smart World of Everyday Services</p>
      <p class="sahu-hero-tagline">SAHU – Smart Services, Simplified!</p>

      <div class="sahu-feature-pills">
        <span>Home Cleaning</span>
        <span>Plumbing</span>
        <span>Electrician</span>
        <span>AC Repair</span>
        <span>Painting</span>
      </div>

      <div class="sahu-cta-row">
        <button id="btn-start" type="button" class="sahu-btn-primary">
          Get Started &rarr;
        </button>
        <button id="btn-explore" type="button" class="sahu-btn-secondary">
          Explore Services
        </button>
      </div>
    </div>

    <div class="sahu-mascot-col">
      <div id="mascot-speech" class="sahu-speech-bubble">
        Hi there! I'm SAHU. Ready to make your home shine?
      </div>
      <div id="mascot-box" class="sahu-mascot-box" role="button" tabindex="0" title="Click SAHU to animate!">
        <svg class="w-bot-svg" viewBox="0 0 240 260" width="230" height="248" aria-label="SAHU animated robot mascot">
          <defs>
            <radialGradient id="wHead" cx="35%" cy="25%" r="75%">
              <stop offset="0%" stop-color="#C4B5FD"/>
              <stop offset="55%" stop-color="#7C3AED"/>
              <stop offset="100%" stop-color="#4C1D95"/>
            </radialGradient>
            <radialGradient id="wBody" cx="35%" cy="20%" r="80%">
              <stop offset="0%" stop-color="#A5F3FC"/>
              <stop offset="55%" stop-color="#06B6D4"/>
              <stop offset="100%" stop-color="#0E7490"/>
            </radialGradient>
            <linearGradient id="wBadge" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#FEF08A"/>
              <stop offset="50%" stop-color="#22D3EE"/>
              <stop offset="100%" stop-color="#F472B6"/>
            </linearGradient>
          </defs>
          <ellipse cx="120" cy="245" rx="54" ry="10" fill="rgba(15, 23, 42, 0.35)"/>
          <g id="w-bot-body" class="w-float">
            <rect x="115" y="18" width="10" height="24" rx="5" fill="#C4B5FD"/>
            <circle cx="120" cy="14" r="10" fill="#22D3EE" class="w-antenna"/>
            <circle cx="117" cy="11" r="3.5" fill="#FFFFFF"/>

            <g id="w-arm-l" class="w-arm-l">
              <rect x="30" y="128" width="26" height="52" rx="13" fill="url(#wHead)"/>
              <circle cx="43" cy="180" r="11" fill="#22D3EE"/>
            </g>
            <g id="w-arm-r" class="w-arm-r">
              <rect x="184" y="120" width="26" height="52" rx="13" fill="url(#wHead)"/>
              <circle cx="197" cy="120" r="11" fill="#F472B6"/>
            </g>

            <rect x="82" y="198" width="26" height="32" rx="12" fill="url(#wHead)"/>
            <rect x="132" y="198" width="26" height="32" rx="12" fill="url(#wHead)"/>
            <rect x="78" y="220" width="34" height="14" rx="7" fill="#22D3EE"/>
            <rect x="128" y="220" width="34" height="14" rx="7" fill="#22D3EE"/>

            <rect x="64" y="122" width="112" height="86" rx="34" fill="url(#wBody)" stroke="#E0F2FE" stroke-width="3"/>
            <ellipse cx="95" cy="140" rx="22" ry="10" fill="#FFFFFF" opacity="0.3"/>

            <rect x="82" y="146" width="76" height="38" rx="16" fill="#1E1B4B" stroke="url(#wBadge)" stroke-width="3"/>
            <text x="120" y="171" text-anchor="middle" font-family="Fredoka, Nunito, sans-serif" font-weight="700" font-size="18" fill="#67E8F9" letter-spacing="1.5">SAHU</text>

            <rect x="52" y="38" width="136" height="94" rx="40" fill="url(#wHead)" stroke="#EDE9FE" stroke-width="3"/>
            <rect x="40" y="68" width="16" height="34" rx="8" fill="#22D3EE"/>
            <rect x="184" y="68" width="16" height="34" rx="8" fill="#22D3EE"/>

            <rect x="68" y="54" width="104" height="62" rx="26" fill="#1E1B4B" stroke="#67E8F9" stroke-width="2.5"/>
            <g class="w-eye">
              <circle cx="96" cy="81" r="12" fill="#22D3EE"/>
              <circle cx="92" cy="77" r="4.5" fill="#FFFFFF"/>
            </g>
            <g class="w-eye">
              <circle cx="144" cy="81" r="12" fill="#22D3EE"/>
              <circle cx="140" cy="77" r="4.5" fill="#FFFFFF"/>
            </g>
            <ellipse cx="82" cy="97" rx="7" ry="4" fill="#F472B6" opacity="0.75"/>
            <ellipse cx="158" cy="97" rx="7" ry="4" fill="#F472B6" opacity="0.75"/>
            <path d="M 101 96 Q 120 115 139 96" fill="none" stroke="#FDE047" stroke-width="4.5" stroke-linecap="round"/>
          </g>
        </svg>
      </div>
      <div class="sahu-mood-bar">
        <button type="button" class="mood-btn active" data-mood="wave">Wave</button>
        <button type="button" class="mood-btn" data-mood="celebrate">Celebrate</button>
        <button type="button" class="mood-btn" data-mood="think">Think</button>
        <button type="button" class="mood-btn" data-mood="welcome">Welcome</button>
      </div>
    </div>
  </div>
</div>
"""

_WELCOME_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@500;700;800&display=swap');

.sahu-welcome-stage {
  position: relative;
  width: 100%;
  min-height: 600px;
  border-radius: 30px;
  overflow: hidden;
  padding: 2.2rem 2.4rem 4.5rem 2.4rem;
  box-sizing: border-box;
  font-family: 'Nunito', system-ui, sans-serif;
  color: #ffffff;
  background: linear-gradient(125deg, #2e1065 0%, #4f46e5 34%, #0891b2 68%, #db2777 100%);
  background-size: 240% 240%;
  animation: skyShift 14s ease infinite;
  box-shadow: 0 26px 60px rgba(49, 46, 129, 0.34);
  border: 2px solid rgba(255, 255, 255, 0.28);
}

@keyframes skyShift {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.sahu-sky-glow {
  position: absolute;
  inset: -40px;
  background:
    radial-gradient(circle at 22% 24%, rgba(253, 224, 71, 0.28), transparent 36%),
    radial-gradient(circle at 82% 22%, rgba(34, 211, 238, 0.34), transparent 38%),
    radial-gradient(circle at 60% 78%, rgba(244, 114, 182, 0.28), transparent 40%);
  pointer-events: none;
}

.sahu-stars .star {
  position: absolute;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #fef08a;
  box-shadow: 0 0 12px #fef08a;
  animation: twinkle 2.8s ease-in-out infinite;
}
.s1 { top: 10%; left: 8%; animation-delay: 0s; }
.s2 { top: 16%; left: 32%; animation-delay: 0.4s; }
.s3 { top: 8%; left: 56%; animation-delay: 0.9s; }
.s4 { top: 14%; left: 84%; animation-delay: 1.3s; }
.s5 { top: 28%; left: 18%; animation-delay: 0.7s; }
.s6 { top: 34%; left: 48%; animation-delay: 1.6s; }
.s7 { top: 24%; left: 72%; animation-delay: 0.3s; }
.s8 { top: 44%; left: 90%; animation-delay: 1.1s; }
.s9 { top: 48%; left: 6%; animation-delay: 1.9s; }
.s10 { top: 19%; left: 64%; animation-delay: 0.5s; }

@keyframes twinkle {
  0%, 100% { opacity: 0.45; transform: scale(0.8); }
  50% { opacity: 1; transform: scale(1.35); }
}

.sahu-cloud {
  position: absolute;
  background: rgba(255, 255, 255, 0.2);
  backdrop-filter: blur(6px);
  border-radius: 999px;
  pointer-events: none;
  animation: cloudDrift 18s ease-in-out infinite;
}
.sahu-cloud::before, .sahu-cloud::after {
  content: "";
  position: absolute;
  background: inherit;
  border-radius: 50%;
}
.c1 { width: 130px; height: 42px; top: 11%; left: 12%; }
.c1::before { width: 54px; height: 54px; top: -22px; left: 22px; }
.c1::after { width: 42px; height: 42px; top: -15px; right: 20px; }
.c2 { width: 150px; height: 46px; top: 18%; right: 14%; animation-delay: -6s; }
.c2::before { width: 60px; height: 60px; top: -26px; left: 28px; }
.c2::after { width: 46px; height: 46px; top: -16px; right: 24px; }
.c3 { width: 110px; height: 36px; top: 38%; left: 45%; opacity: 0.55; animation-delay: -11s; }

@keyframes cloudDrift {
  0%, 100% { transform: translateX(0px) translateY(0px); }
  50% { transform: translateX(26px) translateY(-8px); }
}

.sahu-orb {
  position: absolute;
  z-index: 2;
  background: rgba(49, 46, 129, 0.34);
  backdrop-filter: blur(10px);
  border: 1.5px solid rgba(165, 243, 252, 0.55);
  border-radius: 999px;
  padding: 0.36rem 0.85rem;
  font-size: 0.78rem;
  font-weight: 800;
  color: #ffffff;
  box-shadow: 0 10px 22px rgba(30, 27, 75, 0.24);
  animation: orbFloat 5s ease-in-out infinite;
  pointer-events: none;
}
.orb-clean { top: 5%; left: 32%; animation-delay: 0s; }
.orb-plumb { top: 5%; right: 4%; animation-delay: 0.8s; }
.orb-elec { bottom: 9%; left: 3%; animation-delay: 1.5s; }
.orb-ac { bottom: 11%; right: 3%; animation-delay: 2.1s; }
.orb-paint { bottom: 7%; left: 46%; animation-delay: 1.1s; }

@keyframes orbFloat {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-10px); }
}

.sahu-city-svg {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  width: 100%;
  height: 210px;
  z-index: 1;
  pointer-events: none;
}

.sahu-welcome-grid {
  position: relative;
  z-index: 3;
  display: grid;
  grid-template-columns: 1.25fr 0.95fr;
  align-items: center;
  gap: 1.8rem;
  animation: heroIn 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
}

@keyframes heroIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

.sahu-logo-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  background: rgba(255, 255, 255, 0.18);
  border: 1.5px solid rgba(255, 255, 255, 0.45);
  border-radius: 999px;
  padding: 0.4rem 1rem;
  font-size: 0.84rem;
  font-weight: 800;
  letter-spacing: 0.08em;
  margin-bottom: 0.9rem;
  box-shadow: 0 8px 20px rgba(15, 23, 42, 0.16);
}

.sahu-logo-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #fde047;
  box-shadow: 0 0 12px #fde047;
}

.sahu-hero-title {
  font-family: 'Fredoka', sans-serif;
  font-size: clamp(2.3rem, 4.6vw, 3.6rem);
  font-weight: 700;
  line-height: 1.06;
  margin: 0 0 0.65rem 0;
  text-shadow: 0 5px 0 rgba(30, 27, 75, 0.32);
}

.sahu-glow-word {
  background: linear-gradient(90deg, #fef08a 0%, #67e8f9 55%, #f9a8d4 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 0 18px rgba(103, 232, 249, 0.55));
}

.sahu-hero-sub {
  font-size: clamp(1.12rem, 2.1vw, 1.42rem);
  font-weight: 800;
  margin: 0 0 0.45rem 0;
  color: #e0f2fe;
}

.sahu-hero-tagline {
  font-size: 1.04rem;
  font-weight: 700;
  color: #fef08a;
  margin: 0 0 1.2rem 0;
}

.sahu-feature-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 0.48rem;
  margin-bottom: 1.5rem;
}

.sahu-feature-pills span {
  background: rgba(15, 23, 42, 0.28);
  border: 1px solid rgba(255, 255, 255, 0.34);
  border-radius: 999px;
  padding: 0.32rem 0.78rem;
  font-size: 0.82rem;
  font-weight: 700;
}

.sahu-cta-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.85rem;
}

.sahu-btn-primary {
  border: none;
  cursor: pointer;
  padding: 0.92rem 1.8rem;
  border-radius: 999px;
  font-family: 'Fredoka', sans-serif;
  font-size: 1.08rem;
  font-weight: 700;
  color: #1e1b4b;
  background: linear-gradient(135deg, #fde047 0%, #fb923c 100%);
  box-shadow: 0 12px 26px rgba(251, 146, 60, 0.42), 0 5px 0 #c2410c;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.2s ease;
}

.sahu-btn-primary:hover {
  transform: translateY(-3px) scale(1.04);
  box-shadow: 0 16px 32px rgba(253, 224, 71, 0.5), 0 6px 0 #c2410c;
}

.sahu-btn-secondary {
  cursor: pointer;
  padding: 0.9rem 1.6rem;
  border-radius: 999px;
  font-family: 'Fredoka', sans-serif;
  font-size: 1.02rem;
  font-weight: 600;
  color: #ffffff;
  background: rgba(255, 255, 255, 0.16);
  backdrop-filter: blur(10px);
  border: 2px solid rgba(255, 255, 255, 0.65);
  box-shadow: 0 10px 22px rgba(15, 23, 42, 0.22);
  transition: transform 0.2s ease, background 0.2s ease;
}

.sahu-btn-secondary:hover {
  transform: translateY(-3px);
  background: rgba(255, 255, 255, 0.28);
}

.sahu-mascot-col {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.sahu-speech-bubble {
  background: rgba(255, 255, 255, 0.94);
  color: #1e1b4b;
  border-radius: 20px;
  padding: 0.65rem 1rem;
  font-size: 0.9rem;
  font-weight: 800;
  text-align: center;
  max-width: 270px;
  margin-bottom: 0.45rem;
  box-shadow: 0 12px 24px rgba(15, 23, 42, 0.22);
  border: 2px solid #a5f3fc;
}

.sahu-mascot-box {
  cursor: pointer;
  transition: transform 0.2s ease;
}
.sahu-mascot-box:hover {
  transform: scale(1.03);
}

.w-float { animation: wFloat 3.3s ease-in-out infinite; transform-origin: 120px 140px; }
.w-celebrate { animation: wCelebrate 1.2s ease-in-out infinite; transform-origin: 120px 140px; }
.w-think { animation: wThink 3s ease-in-out infinite; transform-origin: 120px 140px; }

@keyframes wFloat {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-12px); }
}
@keyframes wCelebrate {
  0%, 100% { transform: translateY(0px) rotate(0deg); }
  35% { transform: translateY(-18px) rotate(-3deg) scale(1.04); }
  70% { transform: translateY(-6px) rotate(3deg) scale(1.02); }
}
@keyframes wThink {
  0%, 100% { transform: translateY(0px) rotate(-3deg); }
  50% { transform: translateY(-7px) rotate(3deg); }
}

.w-eye {
  animation: wBlink 4.5s ease-in-out infinite;
  transform-box: fill-box;
  transform-origin: center;
}
@keyframes wBlink {
  0%, 45%, 49%, 93%, 97%, 100% { transform: scaleY(1); }
  47%, 95% { transform: scaleY(0.1); }
}

.w-arm-r { animation: wWaveR 1s ease-in-out infinite; transform-origin: 184px 132px; }
.w-arm-l { animation: wWaveL 3s ease-in-out infinite; transform-origin: 56px 132px; }
.w-arm-up-r { animation: wUpR 0.7s ease-in-out infinite; transform-origin: 184px 132px; }
.w-arm-up-l { animation: wUpL 0.7s ease-in-out infinite; transform-origin: 56px 132px; }

@keyframes wWaveR {
  0%, 100% { transform: rotate(22deg); }
  50% { transform: rotate(52deg); }
}
@keyframes wWaveL {
  0%, 100% { transform: rotate(-16deg); }
  50% { transform: rotate(-28deg); }
}
@keyframes wUpR {
  0%, 100% { transform: rotate(42deg); }
  50% { transform: rotate(62deg); }
}
@keyframes wUpL {
  0%, 100% { transform: rotate(-42deg); }
  50% { transform: rotate(-62deg); }
}

.sahu-mood-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  margin-top: 0.35rem;
}

.mood-btn {
  cursor: pointer;
  border: 1.5px solid rgba(255, 255, 255, 0.48);
  background: rgba(15, 23, 42, 0.35);
  color: #ffffff;
  border-radius: 999px;
  padding: 0.28rem 0.75rem;
  font-size: 0.76rem;
  font-weight: 800;
  transition: background 0.2s ease, transform 0.15s ease;
}

.mood-btn:hover,
.mood-btn.active {
  background: #fde047;
  color: #1e1b4b;
  border-color: #fef08a;
  transform: translateY(-2px);
}

@media (max-width: 820px) {
  .sahu-welcome-stage {
    padding: 1.5rem 1.2rem 4rem 1.2rem;
    min-height: 540px;
  }
  .sahu-welcome-grid {
    grid-template-columns: 1fr;
    text-align: center;
  }
  .sahu-feature-pills,
  .sahu-cta-row {
    justify-content: center;
  }
  .sahu-orb {
    display: none;
  }
}
"""

_WELCOME_JS = """
export default function (component) {
  const { parentElement, setTriggerValue } = component;

  const btnStart = parentElement.querySelector("#btn-start");
  const btnExplore = parentElement.querySelector("#btn-explore");
  const mascotBox = parentElement.querySelector("#mascot-box");
  const botBody = parentElement.querySelector("#w-bot-body");
  const armL = parentElement.querySelector("#w-arm-l");
  const armR = parentElement.querySelector("#w-arm-r");
  const speech = parentElement.querySelector("#mascot-speech");
  const moodButtons = parentElement.querySelectorAll(".mood-btn");

  const moodLines = {
    wave: "Hi there! I'm SAHU. Ready to make your home shine?",
    celebrate: "Woohoo! Instant smart bookings with clear pricing!",
    think: "Hmm... Need AC repair, cleaning, or a quick plumbing fix?",
    welcome: "Welcome to SAHU Smart City — simplified just for you!"
  };

  function applyMood(mood) {
    if (!botBody || !armL || !armR || !speech) return;
    botBody.setAttribute("class", mood === "celebrate" ? "w-celebrate" : mood === "think" ? "w-think" : "w-float");
    if (mood === "celebrate" || mood === "welcome") {
      armL.setAttribute("class", "w-arm-up-l");
      armR.setAttribute("class", "w-arm-up-r");
    } else {
      armL.setAttribute("class", "w-arm-l");
      armR.setAttribute("class", "w-arm-r");
    }
    speech.textContent = moodLines[mood] || moodLines.wave;
    moodButtons.forEach((b) => {
      b.classList.toggle("active", b.dataset.mood === mood);
    });
  }

  moodButtons.forEach((btn) => {
    btn.onclick = () => applyMood(btn.dataset.mood || "wave");
  });

  const moodOrder = ["wave", "celebrate", "think", "welcome"];
  let moodIdx = 0;
  if (mascotBox) {
    mascotBox.onclick = () => {
      moodIdx = (moodIdx + 1) % moodOrder.length;
      applyMood(moodOrder[moodIdx]);
    };
  }

  if (btnStart) {
    btnStart.onclick = () => setTriggerValue("action", "get_started");
  }
  if (btnExplore) {
    btnExplore.onclick = () => setTriggerValue("action", "explore_services");
  }
}
"""

_WELCOME_COMPONENT = st.components.v2.component(
    "sahu_welcome_scene",
    html=_WELCOME_HTML,
    css=_WELCOME_CSS,
    js=_WELCOME_JS,
)


def render_welcome_screen(on_navigate) -> None:
    """Render the full-screen 3D cartoon Welcome screen and handle CTA triggers.

    Parameters
    ----------
    on_navigate:
        Callback accepting a target page key (`"booking"` or `"home"`).
    """
    result = _WELCOME_COMPONENT(
        key="sahu_welcome_hero",
        on_action_change=lambda: None,
    )

    if getattr(result, "action", None) == "get_started":
        on_navigate("booking")
    elif getattr(result, "action", None) == "explore_services":
        on_navigate("home")

    st.space("small")

    # Accessible native fallback navigation strip (also enables headless AppTest)
    with st.container(horizontal=True, horizontal_alignment="center"):
        if st.button(
            "Get started — book a service",
            key="welcome_fallback_book",
            type="primary",
            icon=":material/rocket_launch:",
        ):
            on_navigate("booking")
        if st.button(
            "Explore all 5 services",
            key="welcome_fallback_explore",
            type="secondary",
            icon=":material/explore:",
        ):
            on_navigate("home")
