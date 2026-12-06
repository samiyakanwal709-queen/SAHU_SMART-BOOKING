"""Original animated SAHU robot mascot component (CCv2).

Renders SAHU using `st.components.v2.component` so the animated SVG robot,
expressive blinking eyes, mood animations (idle, wave, celebrate, think,
welcome), and speech bubble render cleanly without DOMPurify SVG stripping.
"""

from __future__ import annotations

import streamlit as st

VALID_MOODS = ("idle", "wave", "celebrate", "think", "welcome")

_MASCOT_HTML = """
<div class="m-wrap">
  <div id="m-speech" class="m-speech" style="display:none;"></div>
  <div id="m-stage" class="m-stage" role="img" aria-label="SAHU cartoon robot mascot">
    <svg id="m-svg" class="m-svg" viewBox="0 0 240 260" width="175" height="190">
      <defs>
        <radialGradient id="mHead" cx="35%" cy="25%" r="75%">
          <stop offset="0%" stop-color="#C4B5FD"/>
          <stop offset="55%" stop-color="#7C3AED"/>
          <stop offset="100%" stop-color="#4C1D95"/>
        </radialGradient>
        <radialGradient id="mBody" cx="35%" cy="20%" r="80%">
          <stop offset="0%" stop-color="#A5F3FC"/>
          <stop offset="55%" stop-color="#06B6D4"/>
          <stop offset="100%" stop-color="#0E7490"/>
        </radialGradient>
        <linearGradient id="mBadge" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#FEF08A"/>
          <stop offset="50%" stop-color="#22D3EE"/>
          <stop offset="100%" stop-color="#F472B6"/>
        </linearGradient>
      </defs>

      <ellipse cx="120" cy="245" rx="52" ry="10" fill="rgba(76, 29, 149, 0.22)"/>

      <g id="m-bot-group" class="bot-float">
        <g id="m-sparkles" style="display:none;">
          <circle cx="34" cy="48" r="6" fill="#FDE047"/>
          <circle cx="206" cy="54" r="6" fill="#F472B6"/>
          <circle cx="48" cy="24" r="4" fill="#67E8F9"/>
          <circle cx="192" cy="28" r="5" fill="#A78BFA"/>
        </g>

        <g id="m-think-dots" style="display:none;">
          <circle cx="178" cy="42" r="5" fill="#C4B5FD"/>
          <circle cx="192" cy="30" r="7" fill="#A5F3FC"/>
          <circle cx="208" cy="18" r="10" fill="#7C3AED"/>
        </g>

        <rect x="115" y="18" width="10" height="24" rx="5" fill="#7C3AED"/>
        <circle class="m-antenna" cx="120" cy="14" r="10" fill="#22D3EE"/>
        <circle cx="117" cy="11" r="3.5" fill="#FFFFFF" opacity="0.9"/>

        <g id="m-arm-l" class="arm-idle-l">
          <rect x="30" y="128" width="26" height="52" rx="13" fill="url(#mHead)"/>
          <circle cx="43" cy="180" r="11" fill="#22D3EE"/>
        </g>

        <g id="m-arm-r" class="arm-idle-r">
          <rect x="184" y="124" width="26" height="52" rx="13" fill="url(#mHead)"/>
          <circle cx="197" cy="124" r="11" fill="#F472B6"/>
        </g>

        <rect x="82" y="198" width="26" height="32" rx="12" fill="url(#mHead)"/>
        <rect x="132" y="198" width="26" height="32" rx="12" fill="url(#mHead)"/>
        <rect x="78" y="220" width="34" height="14" rx="7" fill="#22D3EE"/>
        <rect x="128" y="220" width="34" height="14" rx="7" fill="#22D3EE"/>

        <rect x="64" y="122" width="112" height="86" rx="34" fill="url(#mBody)" stroke="#E0F2FE" stroke-width="3"/>
        <ellipse cx="95" cy="140" rx="22" ry="10" fill="#FFFFFF" opacity="0.28"/>

        <rect x="82" y="146" width="76" height="38" rx="16" fill="#1E1B4B" stroke="url(#mBadge)" stroke-width="3"/>
        <text x="120" y="171" text-anchor="middle" font-family="Fredoka, Nunito, sans-serif" font-weight="700" font-size="18" fill="#67E8F9" letter-spacing="1.5">SAHU</text>

        <rect x="52" y="38" width="136" height="94" rx="40" fill="url(#mHead)" stroke="#DDD6FE" stroke-width="3"/>
        <rect x="40" y="68" width="16" height="34" rx="8" fill="#22D3EE"/>
        <rect x="184" y="68" width="16" height="34" rx="8" fill="#22D3EE"/>

        <rect x="68" y="54" width="104" height="62" rx="26" fill="#1E1B4B" stroke="#67E8F9" stroke-width="2.5"/>

        <g class="m-eye">
          <circle id="m-eye-l" cx="96" cy="81" r="12" fill="#22D3EE"/>
          <circle cx="92" cy="77" r="4.5" fill="#FFFFFF"/>
        </g>
        <g class="m-eye">
          <circle id="m-eye-r" cx="144" cy="81" r="12" fill="#22D3EE"/>
          <circle cx="140" cy="77" r="4.5" fill="#FFFFFF"/>
        </g>

        <ellipse cx="82" cy="97" rx="7" ry="4" fill="#F472B6" opacity="0.75"/>
        <ellipse cx="158" cy="97" rx="7" ry="4" fill="#F472B6" opacity="0.75"/>
        <path id="m-smile" d="M 103 97 Q 120 112 137 97" fill="none" stroke="#FDE047" stroke-width="4.5" stroke-linecap="round"/>
      </g>
    </svg>
  </div>
</div>
"""

_MASCOT_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@600;700&family=Nunito:wght@700;800&display=swap');
.m-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-family: 'Nunito', sans-serif;
  padding: 0.25rem 0;
  user-select: none;
}
.m-speech {
  background: rgba(255, 255, 255, 0.94);
  color: #1e1b4b;
  border: 2px solid #a78bfa;
  border-radius: 18px;
  padding: 0.5rem 0.9rem;
  margin-bottom: 0.45rem;
  font-weight: 800;
  font-size: 0.88rem;
  text-align: center;
  max-width: 260px;
  box-shadow: 0 8px 18px rgba(124, 58, 237, 0.14);
}
.m-stage { cursor: pointer; }
.m-svg {
  overflow: visible;
  filter: drop-shadow(0 12px 18px rgba(76, 29, 149, 0.22));
}
.bot-float { animation: mFloat 3.3s ease-in-out infinite; transform-origin: 120px 140px; }
.bot-celebrate { animation: mCelebrate 1.3s ease-in-out infinite; transform-origin: 120px 140px; }
.bot-think { animation: mThink 3.4s ease-in-out infinite; transform-origin: 120px 140px; }
.m-eye { animation: mBlink 4.6s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
.m-antenna { animation: mAntenna 2.1s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }

.arm-idle-l { animation: aIdleL 3.2s ease-in-out infinite; transform-origin: 56px 132px; }
.arm-idle-r { animation: aIdleR 3.2s ease-in-out infinite; transform-origin: 184px 132px; }
.arm-wave { animation: aWave 0.9s ease-in-out infinite; transform-origin: 184px 132px; }
.arm-up-l { animation: aUpL 0.8s ease-in-out infinite; transform-origin: 56px 132px; }
.arm-up-r { animation: aUpR 0.8s ease-in-out infinite; transform-origin: 184px 132px; }

@keyframes mFloat { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-10px); } }
@keyframes mCelebrate { 0%, 100% { transform: translateY(0) scale(1); } 45% { transform: translateY(-15px) scale(1.04); } }
@keyframes mThink { 0%, 100% { transform: translateY(0) rotate(-2deg); } 50% { transform: translateY(-6px) rotate(2deg); } }
@keyframes mBlink { 0%, 44%, 48%, 92%, 96%, 100% { transform: scaleY(1); } 46%, 94% { transform: scaleY(0.1); } }
@keyframes mAntenna { 0%, 100% { opacity: 0.85; transform: scale(1); } 50% { opacity: 1; transform: scale(1.18); } }
@keyframes aIdleL { 0%, 100% { transform: rotate(-14deg); } 50% { transform: rotate(-22deg); } }
@keyframes aIdleR { 0%, 100% { transform: rotate(14deg); } 50% { transform: rotate(22deg); } }
@keyframes aWave { 0%, 100% { transform: rotate(22deg); } 50% { transform: rotate(54deg); } }
@keyframes aUpL { 0%, 100% { transform: rotate(-42deg); } 50% { transform: rotate(-64deg); } }
@keyframes aUpR { 0%, 100% { transform: rotate(42deg); } 50% { transform: rotate(64deg); } }
"""

_MASCOT_JS = """
export default function (component) {
  const { data, parentElement } = component;
  const mood = (data && data.mood) || "idle";
  const speech = (data && data.speech) || "";
  const width = (data && data.width) || 175;

  const speechEl = parentElement.querySelector("#m-speech");
  const svgEl = parentElement.querySelector("#m-svg");
  const botGroup = parentElement.querySelector("#m-bot-group");
  const armL = parentElement.querySelector("#m-arm-l");
  const armR = parentElement.querySelector("#m-arm-r");
  const sparkles = parentElement.querySelector("#m-sparkles");
  const thinkDots = parentElement.querySelector("#m-think-dots");
  const eyeL = parentElement.querySelector("#m-eye-l");
  const eyeR = parentElement.querySelector("#m-eye-r");
  const smile = parentElement.querySelector("#m-smile");
  const stage = parentElement.querySelector("#m-stage");

  if (svgEl) {
    svgEl.setAttribute("width", String(width));
    svgEl.setAttribute("height", String(Math.round(width * 1.08)));
  }

  if (speechEl) {
    if (speech) {
      speechEl.textContent = speech;
      speechEl.style.display = "block";
    } else {
      speechEl.style.display = "none";
    }
  }

  function applyMood(activeMood) {
    if (!botGroup || !armL || !armR) return;
    if (sparkles) sparkles.style.display = activeMood === "celebrate" ? "block" : "none";
    if (thinkDots) thinkDots.style.display = activeMood === "think" ? "block" : "none";

    const eyeFill = activeMood === "celebrate" ? "#FDE047" : "#22D3EE";
    if (eyeL) eyeL.setAttribute("fill", eyeFill);
    if (eyeR) eyeR.setAttribute("fill", eyeFill);

    if (smile) {
      const d = activeMood === "celebrate"
        ? "M 100 94 Q 120 118 140 94"
        : activeMood === "think"
        ? "M 107 101 Q 120 103 133 98"
        : "M 102 96 Q 120 114 138 96";
      smile.setAttribute("d", d);
    }

    if (activeMood === "celebrate") {
      botGroup.setAttribute("class", "bot-celebrate");
      armL.setAttribute("class", "arm-up-l");
      armR.setAttribute("class", "arm-up-r");
    } else if (activeMood === "think") {
      botGroup.setAttribute("class", "bot-think");
      armL.setAttribute("class", "arm-idle-l");
      armR.setAttribute("class", "arm-idle-r");
    } else if (activeMood === "wave" || activeMood === "welcome") {
      botGroup.setAttribute("class", "bot-float");
      armL.setAttribute("class", activeMood === "welcome" ? "arm-up-l" : "arm-idle-l");
      armR.setAttribute("class", "arm-wave");
    } else {
      botGroup.setAttribute("class", "bot-float");
      armL.setAttribute("class", "arm-idle-l");
      armR.setAttribute("class", "arm-idle-r");
    }
  }

  applyMood(mood);

  if (stage) {
    const cycle = ["wave", "celebrate", "think", "welcome"];
    let idx = Math.max(0, cycle.indexOf(mood));
    stage.onclick = () => {
      idx = (idx + 1) % cycle.length;
      applyMood(cycle[idx]);
    };
  }
}
"""

_MASCOT_COMPONENT = st.components.v2.component(
    "sahu_mascot_widget",
    html=_MASCOT_HTML,
    css=_MASCOT_CSS,
    js=_MASCOT_JS,
)


def render_sahu_mascot(
    mood: str = "idle",
    speech: str = "",
    width: int = 175,
    key: str = "sahu_mascot",
) -> None:
    """Render the interactive animated SAHU mascot with an optional speech bubble."""
    safe_mood = mood if mood in VALID_MOODS else "idle"
    _MASCOT_COMPONENT(
        key=key,
        data={"mood": safe_mood, "speech": speech, "width": width},
    )
