import base64
import os

with open('public/assets/aistudio/pedal_icon_360.png', 'rb') as f:
    icon_b64 = base64.b64encode(f.read()).decode('utf-8')

with open('public/assets/aistudio/splash_calligraphy_white_800.png', 'rb') as f:
    splash_b64 = base64.b64encode(f.read()).decode('utf-8')

with open('public/assets/lame.min.js', 'r', encoding='utf-8') as f:
    lame_js_code = f.read()

html_content = f'''<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#0f121a">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>DD-3T ANDROID</title>
<link rel="icon" type="image/png" href="data:image/png;base64,{icon_b64}">
<style>
  *, *::before, *::after {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-tap-highlight-color: transparent;
    user-select: none;
    -webkit-user-select: none;
  }}

  :root {{
    --bg-page: #0f121a;
    --pedal-cream: #e6dfc6;
    --neon-blue: #00e5ff;
    --neon-glow: rgba(0, 229, 255, 0.4);
    --font-stack: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  }}

  html, body {{
    width: 100%;
    min-height: 100%;
    background-color: var(--bg-page);
    font-family: var(--font-stack);
    color: #e2e8f0;
    display: flex;
    flex-direction: column;
    align-items: center;
    overflow-x: hidden;
  }}

  /* Main Wrapper */
  #app-root {{
    width: 100%;
    max-width: 480px;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 8px 12px 40px 12px;
    background: radial-gradient(circle at 50% 12%, #141c2c 0%, #0f121a 75%);
  }}

  /* ==================== 1) SPLASH SCREEN ==================== */
  #splash-screen {{
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: #000000;
    z-index: 99999;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    transition: opacity 0.8s ease, visibility 0.8s ease;
  }}

  #splash-screen.fade-out {{
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
  }}

  #particles-canvas {{
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 1;
  }}

  .animated-neon-border {{
    position: absolute;
    inset: 12px;
    border-radius: 20px;
    pointer-events: none;
    z-index: 2;
    box-shadow: inset 0 0 16px rgba(0, 229, 255, 0.4), 0 0 24px rgba(0, 229, 255, 0.3);
    border: 2px solid transparent;
    background: linear-gradient(90deg, #00e5ff, #0a7fd1, #00e5ff) border-box;
    -webkit-mask: linear-gradient(#fff 0 0) padding-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: destination-out;
    mask-composite: exclude;
    animation: borderPulse 3s infinite alternate ease-in-out;
  }}

  @keyframes borderPulse {{
    0% {{ opacity: 0.35; filter: drop-shadow(0 0 4px #00e5ff); }}
    100% {{ opacity: 0.95; filter: drop-shadow(0 0 16px #00e5ff); }}
  }}

  .splash-content {{
    position: relative;
    z-index: 3;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    padding: 20px;
    max-width: 90vw;
  }}

  .splash-glow-backdrop {{
    position: absolute;
    width: 290px;
    height: 290px;
    background: radial-gradient(circle, rgba(0, 229, 255, 0.22) 0%, rgba(10, 127, 209, 0.08) 50%, transparent 70%);
    border-radius: 50%;
    z-index: -1;
    animation: pulseGlow 2.5s infinite ease-in-out;
  }}

  @keyframes pulseGlow {{
    0%, 100% {{ transform: scale(0.92); opacity: 0.55; }}
    50% {{ transform: scale(1.18); opacity: 0.95; }}
  }}

  .splash-img {{
    width: 240px;
    max-width: 80vw;
    height: auto;
    filter: drop-shadow(0 0 16px rgba(255, 255, 255, 0.85)) drop-shadow(0 0 28px rgba(0, 229, 255, 0.6));
    opacity: 0;
    transform: translateY(14px) scale(0.96);
    animation: splashFadeIn 0.8s 0.25s forwards ease-out, slowPulse 3s 1.2s infinite ease-in-out alternate;
  }}

  @keyframes splashFadeIn {{
    to {{
      opacity: 1;
      transform: translateY(0) scale(1);
    }}
  }}

  @keyframes slowPulse {{
    0% {{ transform: scale(1); filter: drop-shadow(0 0 16px rgba(255, 255, 255, 0.85)) drop-shadow(0 0 24px rgba(0, 229, 255, 0.5)); }}
    100% {{ transform: scale(1.03); filter: drop-shadow(0 0 22px rgba(255, 255, 255, 0.95)) drop-shadow(0 0 35px rgba(0, 229, 255, 0.75)); }}
  }}

  .splash-title {{
    margin-top: 22px;
    font-size: 26px;
    font-weight: 800;
    letter-spacing: 2.2px;
    color: #ffffff;
    text-shadow: 0 0 12px #00e5ff, 0 0 24px #00e5ff, 0 0 40px #0a7fd1;
    opacity: 0;
    transform: translateY(14px);
    animation: splashFadeIn 0.8s 0.9s forwards ease-out;
  }}

  .splash-sub {{
    margin-top: 10px;
    font-size: 14.5px;
    font-weight: 700;
    letter-spacing: 1.5px;
    color: #9fe7ff;
    text-shadow: 0 0 10px rgba(0, 229, 255, 0.6);
    opacity: 0;
    transform: translateY(14px);
    animation: splashFadeIn 0.8s 1.5s forwards ease-out;
  }}

  .splash-sub-extra {{
    margin-top: 6px;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1.2px;
    color: #00e5ff;
    text-shadow: 0 0 12px rgba(0, 229, 255, 0.8);
    opacity: 0;
    transform: translateY(14px);
    animation: splashFadeIn 0.8s 2.1s forwards ease-out;
  }}

  /* ==================== 2) TOP APP BAR ==================== */
  .top-bar {{
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 6px 4px 8px 4px;
  }}

  .top-left-group {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}

  .top-icon {{
    width: 28px;
    height: 28px;
    border-radius: 7px;
    border: 1px solid var(--neon-blue);
    box-shadow: 0 0 8px var(--neon-glow);
  }}

  .top-gear-btn {{
    background: none;
    border: none;
    font-size: 18px;
    cursor: pointer;
    line-height: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 2px;
  }}

  .top-title {{
    font-size: 12.5px;
    font-weight: 700;
    letter-spacing: 1.2px;
    color: #cdd5e1;
    text-transform: uppercase;
  }}

  .top-badge {{
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 0.5px;
    color: #00e5ff;
    border: 1px solid #00e5ff;
    padding: 3px 8px;
    border-radius: 12px;
    background: rgba(0, 229, 255, 0.08);
    box-shadow: 0 0 8px rgba(0, 229, 255, 0.2);
    white-space: nowrap;
  }}

  /* ==================== 3) PEDAL SIZE LOCK ==================== */
  .pedal-card {{
    container-type: inline-size;
    container-name: pedal;
    position: relative;
    width: 92%;
    max-width: 520px;
    aspect-ratio: 990 / 1198;
    --u: calc(100cqw / 990);
    background: linear-gradient(180deg, #ede7d4 0%, #e6dfc6 15%, #ded7bd 100%);
    border-radius: calc(45 * var(--u));
    box-shadow: 
      0 calc(12 * var(--u)) calc(30 * var(--u)) rgba(0, 0, 0, 0.75),
      0 0 calc(25 * var(--u)) rgba(0, 229, 255, 0.12),
      inset 0 calc(2 * var(--u)) calc(3 * var(--u)) rgba(255, 255, 255, 0.9),
      inset 0 calc(-3 * var(--u)) calc(5 * var(--u)) rgba(0, 0, 0, 0.2);
    border: calc(1.5 * var(--u)) solid #b8af96;
    margin: 4px auto 14px auto;
    overflow: hidden;
  }}

  /* Black Top Panel: 920 x 413 */
  .p-black-panel {{
    position: absolute;
    left: calc(35 * var(--u));
    top: calc(35 * var(--u));
    width: calc(920 * var(--u));
    height: calc(413 * var(--u));
    border-radius: calc(28 * var(--u));
    background: #0c0d10;
    box-shadow: inset 0 calc(2 * var(--u)) calc(6 * var(--u)) rgba(0,0,0,0.9), 0 calc(2 * var(--u)) calc(4 * var(--u)) rgba(255,255,255,0.4);
    border: calc(1 * var(--u)) solid #22242a;
  }}

  /* CHECK text */
  .p-check-text {{
    position: absolute;
    left: calc(495 * var(--u));
    top: calc(75 * var(--u));
    transform: translate(-50%, -50%);
    font-size: calc(22 * var(--u));
    letter-spacing: calc(2 * var(--u));
    color: #aab;
    font-weight: 800;
    white-space: nowrap;
    text-transform: uppercase;
  }}

  /* Red LED */
  .p-check-led {{
    position: absolute;
    left: calc(495 * var(--u));
    top: calc(113 * var(--u));
    transform: translate(-50%, -50%);
    width: calc(32 * var(--u));
    height: calc(32 * var(--u));
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, #ff7777 0%, #440b0b 70%, #200 100%);
    border: calc(2 * var(--u)) solid #000;
    box-shadow: inset 0 calc(1 * var(--u)) calc(2 * var(--u)) rgba(255,255,255,0.25);
    transition: all 0.1s ease;
  }}

  .p-check-led.lit {{
    background: radial-gradient(circle at 35% 35%, #ffffff 0%, #ff4d4d 35%, #ff0000 80%, #990000 100%);
    box-shadow: 0 0 calc(18 * var(--u)) #ff2222, 0 0 calc(35 * var(--u)) #ff3333, inset 0 calc(2 * var(--u)) calc(3 * var(--u)) #fff;
  }}

  /* Labels above knobs */
  .p-knob-label {{
    position: absolute;
    top: calc(166 * var(--u));
    transform: translate(-50%, -50%);
    font-size: calc(24 * var(--u));
    font-weight: bold;
    color: #d1d5db;
    white-space: nowrap;
    letter-spacing: calc(0.5 * var(--u));
  }}

  /* Knob Bezel (diameter 142) */
  .p-knob-bezel {{
    position: absolute;
    top: calc(262 * var(--u));
    transform: translate(-50%, -50%);
    width: calc(142 * var(--u));
    height: calc(142 * var(--u));
    border-radius: 50%;
    background: radial-gradient(circle, #25282e 60%, #121417 95%, #050608 100%);
    box-shadow: 0 calc(3 * var(--u)) calc(6 * var(--u)) rgba(0,0,0,0.8), inset 0 calc(1 * var(--u)) calc(2 * var(--u)) rgba(255,255,255,0.2);
  }}

  /* Blue knob (diameter 120) */
  .p-knob-disc {{
    position: absolute;
    top: calc(262 * var(--u));
    transform: translate(-50%, -50%);
    width: calc(120 * var(--u));
    height: calc(120 * var(--u));
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, #5ccbff 0%, #23b4ee 45%, #0a7fd1 100%);
    border: calc(3 * var(--u)) solid #101316;
    box-shadow: inset 0 calc(3 * var(--u)) calc(5 * var(--u)) rgba(255,255,255,0.45), inset 0 calc(-3 * var(--u)) calc(5 * var(--u)) rgba(0,0,0,0.5);
    display: flex;
    justify-content: center;
    touch-action: none;
    cursor: ns-resize;
  }}

  /* Black indicator line */
  .p-knob-line {{
    position: absolute;
    top: calc(4 * var(--u));
    width: calc(8 * var(--u));
    height: calc(48 * var(--u));
    background: #090c0f;
    border-radius: calc(3 * var(--u));
  }}

  /* Value text under knobs */
  .p-knob-val {{
    position: absolute;
    top: calc(356 * var(--u));
    transform: translate(-50%, -50%);
    font-size: calc(22 * var(--u));
    font-weight: 700;
    color: #8c93a6;
    white-space: nowrap;
  }}

  /* Positions: 168, 386, 604, 822 */
  .p-pos-k1 {{ left: calc(168 * var(--u)); }}
  .p-pos-k2 {{ left: calc(386 * var(--u)); }}
  .p-pos-k3 {{ left: calc(604 * var(--u)); }}
  .p-pos-k4 {{ left: calc(822 * var(--u)); }}

  /* SET TEMPO: HOLD */
  .p-set-tempo {{
    position: absolute;
    left: calc(495 * var(--u));
    top: calc(411 * var(--u));
    transform: translate(-50%, -50%);
    font-size: calc(22 * var(--u));
    letter-spacing: calc(2 * var(--u));
    color: #ffffff;
    font-weight: 800;
    white-space: nowrap;
    text-transform: uppercase;
  }}

  /* Digital Delay */
  .p-digital-delay {{
    position: absolute;
    left: calc(65 * var(--u));
    top: calc(507 * var(--u));
    transform: translateY(-50%);
    font-size: calc(48 * var(--u));
    color: #1f86b5;
    font-weight: 800;
    font-style: italic;
    font-family: "Trebuchet MS", var(--font-stack);
    white-space: nowrap;
    letter-spacing: calc(-0.5 * var(--u));
  }}

  /* DD-3T */
  .p-dd3t {{
    position: absolute;
    right: calc(65 * var(--u));
    top: calc(507 * var(--u));
    transform: translateY(-50%);
    font-size: calc(56 * var(--u));
    color: #1f86b5;
    font-weight: 900;
    white-space: nowrap;
  }}

  /* Side texts */
  .p-side-left {{
    position: absolute;
    left: calc(20 * var(--u));
    top: calc(597.5 * var(--u));
    transform: translate(-50%, -50%) rotate(-90deg);
    font-size: calc(20 * var(--u));
    font-weight: 800;
    color: #8b8882;
    letter-spacing: calc(1 * var(--u));
    white-space: nowrap;
    text-transform: uppercase;
  }}

  .p-side-right {{
    position: absolute;
    left: calc(955 * var(--u));
    top: calc(600 * var(--u));
    transform: translate(-50%, -50%) rotate(90deg);
    font-size: calc(20 * var(--u));
    font-weight: 800;
    color: #8b8882;
    letter-spacing: calc(1 * var(--u));
    white-space: nowrap;
    text-transform: uppercase;
  }}

  /* Footswitch */
  .p-footswitch {{
    position: absolute;
    left: calc(35 * var(--u));
    top: calc(565 * var(--u));
    width: calc(920 * var(--u));
    height: calc(330 * var(--u));
    border-radius: calc(30 * var(--u));
    background: linear-gradient(180deg, #1e2026 0%, #14151a 100%);
    border: calc(14 * var(--u)) solid #2f3d33;
    box-shadow: inset 0 calc(3 * var(--u)) calc(8 * var(--u)) rgba(0,0,0,0.9), 0 calc(3 * var(--u)) calc(6 * var(--u)) rgba(255,255,255,0.4);
    cursor: pointer;
    touch-action: manipulation;
    transition: transform 0.08s ease;
  }}

  .p-footswitch:active {{
    transform: scale(0.985);
  }}

  .p-boss-text {{
    position: absolute;
    left: calc(495 * var(--u));
    top: calc(695 * var(--u));
    transform: translate(-50%, -50%);
    font-size: calc(84 * var(--u));
    font-weight: 900;
    color: #272a30;
    letter-spacing: calc(8 * var(--u));
    font-family: Impact, "Arial Black", sans-serif;
    text-shadow: 0 calc(1 * var(--u)) calc(1 * var(--u)) rgba(255,255,255,0.12), 0 calc(-1 * var(--u)) calc(2 * var(--u)) #000;
    white-space: nowrap;
    pointer-events: none;
  }}

  .p-footswitch-hint {{
    position: absolute;
    left: calc(495 * var(--u));
    top: calc(770 * var(--u));
    transform: translate(-50%, -50%);
    font-size: calc(22 * var(--u));
    letter-spacing: calc(3 * var(--u));
    color: #444444;
    font-weight: 800;
    white-space: nowrap;
    text-transform: uppercase;
    pointer-events: none;
  }}

  /* Black stub */
  .p-bottom-stub {{
    position: absolute;
    left: calc(466 * var(--u));
    top: calc(890 * var(--u));
    width: calc(59 * var(--u));
    height: calc(26 * var(--u));
    background: #121417;
    border-radius: calc(6 * var(--u));
    border: calc(1 * var(--u)) solid #000;
    box-shadow: 0 calc(2 * var(--u)) calc(4 * var(--u)) rgba(0,0,0,0.8);
  }}

  /* Delay pill */
  .p-delay-pill {{
    position: absolute;
    left: calc(248 * var(--u));
    top: calc(933 * var(--u));
    width: calc(494 * var(--u));
    height: calc(71 * var(--u));
    border-radius: calc(36 * var(--u));
    background: #0c0d10;
    border: calc(1.5 * var(--u)) solid #1a2436;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: calc(10 * var(--u));
    box-shadow: inset 0 calc(2 * var(--u)) calc(4 * var(--u)) rgba(0,0,0,0.7), 0 0 calc(12 * var(--u)) rgba(0, 229, 255, 0.15);
  }}

  .p-delay-ms {{
    font-size: calc(30 * var(--u));
    font-weight: 800;
    color: #3aa8ff;
    white-space: nowrap;
  }}

  .p-delay-bpm {{
    font-size: calc(30 * var(--u));
    font-weight: 800;
    color: #f5a524;
    white-space: nowrap;
  }}

  /* Buttons row */
  .p-btn-tap {{
    position: absolute;
    left: calc(35 * var(--u));
    top: calc(1033 * var(--u));
    width: calc(445 * var(--u));
    height: calc(120 * var(--u));
    border-radius: calc(22 * var(--u));
    background: #262b3a;
    border: calc(1.5 * var(--u)) solid rgba(251, 191, 36, 0.4);
    color: #fbbf24;
    font-size: calc(34 * var(--u));
    font-weight: bold;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: calc(12 * var(--u));
    box-shadow: 0 calc(4 * var(--u)) calc(12 * var(--u)) rgba(0,0,0,0.5);
    transition: all 0.1s;
    white-space: nowrap;
  }}

  .p-btn-tap:active {{
    transform: scale(0.97);
    background: #fbbf24;
    color: #000;
  }}

  .p-btn-effect {{
    position: absolute;
    left: calc(509 * var(--u));
    top: calc(1033 * var(--u));
    width: calc(446 * var(--u));
    height: calc(120 * var(--u));
    border-radius: calc(22 * var(--u));
    background: #0f3320;
    border: calc(1.5 * var(--u)) solid #10b981;
    color: #2fe27a;
    font-size: calc(34 * var(--u));
    font-weight: bold;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: calc(14 * var(--u));
    box-shadow: 0 calc(4 * var(--u)) calc(12 * var(--u)) rgba(0,0,0,0.5);
    transition: all 0.15s;
    white-space: nowrap;
  }}

  .p-btn-effect:active {{
    transform: scale(0.97);
  }}

  .p-btn-effect.bypassed {{
    background: #1e2430;
    border-color: #374151;
    color: #94a3b8;
  }}

  .p-effect-dot {{
    width: calc(22 * var(--u));
    height: calc(22 * var(--u));
    border-radius: 50%;
    background: #2fe27a;
    box-shadow: 0 0 calc(10 * var(--u)) #2fe27a;
  }}

  .p-btn-effect.bypassed .p-effect-dot {{
    background: #64748b;
    box-shadow: none;
  }}

  /* ==================== 4) RECORDING PLAYER CARD ==================== */
  .audio-player-card {{
    width: 92%;
    max-width: 520px;
    background: #0c101a;
    border: 1.5px solid #192336;
    border-radius: 20px;
    padding: 14px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.6);
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}

  .player-card-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}

  .player-title-text {{
    font-size: 14px;
    font-weight: 800;
    color: #ffffff;
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  .echo-applied-pill {{
    display: inline-flex;
    align-items: center;
    gap: 4px;
    border: 1px solid #ef4444;
    background: rgba(239, 68, 68, 0.15);
    color: #f87171;
    font-size: 11px;
    font-weight: 800;
    padding: 3px 8px;
    border-radius: 12px;
    box-shadow: 0 0 8px rgba(239, 68, 68, 0.3);
  }}

  .echo-applied-pill.hidden {{
    display: none;
  }}

  .red-dot {{
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #ef4444;
    box-shadow: 0 0 6px #ef4444;
  }}

  /* Big Glowing Blue Button */
  .btn-file-pick {{
    width: 100%;
    background: linear-gradient(180deg, #0284c7 0%, #0369a1 100%);
    border: 1px solid #38bdf8;
    color: #ffffff;
    padding: 12px;
    border-radius: 12px;
    font-size: 13.5px;
    font-weight: 800;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    box-shadow: 0 4px 14px rgba(2, 132, 199, 0.4), 0 0 12px rgba(56, 189, 248, 0.3);
  }}

  .btn-file-pick:active {{
    transform: scale(0.98);
  }}

  #native-file-input {{
    display: none;
  }}

  /* Dark rounded row showing ONLY the chosen file name */
  .file-name-row {{
    background: #070a12;
    border: 1px solid #1a2233;
    border-radius: 10px;
    padding: 10px 12px;
    display: flex;
    align-items: center;
  }}

  .file-name-label {{
    font-size: 12.5px;
    font-weight: 600;
    color: #94a3b8;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    width: 100%;
  }}

  /* Video Preview Box (if video file is loaded) */
  .video-preview-wrapper {{
    display: none;
    width: 100%;
    border-radius: 10px;
    overflow: hidden;
    background: #000;
    border: 1px solid #1f293d;
    max-height: 180px;
  }}

  .video-preview-player {{
    width: 100%;
    height: 160px;
    object-fit: contain;
    background: #000;
  }}

  /* Dark Player Box */
  .player-box {{
    background: #070a12;
    border: 1px solid #1a2233;
    border-radius: 12px;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}

  .time-slider-row {{
    display: flex;
    align-items: center;
    gap: 8px;
    width: 100%;
  }}

  .time-stamp {{
    font-size: 11px;
    font-weight: 700;
    color: #64748b;
    width: 28px;
    text-align: center;
    font-variant-numeric: tabular-nums;
  }}

  .custom-seek-bar {{
    flex: 1;
    -webkit-appearance: none;
    appearance: none;
    height: 4px;
    border-radius: 2px;
    background: #1e293b;
    outline: none;
    cursor: pointer;
  }}

  .custom-seek-bar::-webkit-slider-thumb {{
    -webkit-appearance: none;
    appearance: none;
    width: 14px;
    height: 14px;
    border-radius: 50%;
    background: #38bdf8;
    box-shadow: 0 0 8px #38bdf8;
    cursor: pointer;
  }}

  .player-actions-row {{
    display: grid;
    grid-template-columns: 1.4fr 1.1fr 1fr;
    gap: 8px;
  }}

  .btn-play-pause {{
    background: #059669;
    border: 1px solid #10b981;
    color: #ffffff;
    padding: 8px 10px;
    border-radius: 8px;
    font-size: 12.5px;
    font-weight: 800;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
    box-shadow: 0 2px 8px rgba(5, 150, 105, 0.4);
  }}

  .btn-play-pause.is-playing {{
    background: #d97706;
    border-color: #f59e0b;
  }}

  .btn-loop-toggle {{
    background: #0284c7;
    border: 1px solid #38bdf8;
    color: #ffffff;
    padding: 8px 10px;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 800;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
  }}

  .btn-loop-toggle.loop-off {{
    background: #1e293b;
    border-color: #334155;
    color: #94a3b8;
  }}

  .btn-restart {{
    background: #1e293b;
    border: 1px solid #334155;
    color: #cbd5e1;
    padding: 8px 10px;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 800;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
  }}

  .btn-restart:active, .btn-play-pause:active, .btn-loop-toggle:active {{
    transform: scale(0.97);
  }}

  .card-divider {{
    border: none;
    height: 1px;
    background: rgba(255, 255, 255, 0.08);
    margin: 2px 0;
  }}

  /* DOWNLOAD AREA: Button + Format Chooser */
  .export-controls-row {{
    display: flex;
    gap: 8px;
    align-items: center;
    width: 100%;
  }}

  .btn-export-purple {{
    flex: 1;
    background: linear-gradient(180deg, #7c3aed 0%, #6366f1 100%);
    border: 1px solid #a78bfa;
    color: #ffffff;
    padding: 12px 10px;
    border-radius: 12px;
    font-size: 13.5px;
    font-weight: 800;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    box-shadow: 0 4px 15px rgba(124, 58, 237, 0.45);
    transition: all 0.15s;
    white-space: nowrap;
  }}

  .btn-export-purple:active {{
    transform: scale(0.98);
  }}

  .btn-export-purple:disabled {{
    opacity: 0.5;
    cursor: not-allowed;
  }}

  .format-chooser-select {{
    background: #141b2b;
    border: 1.5px solid #28354f;
    color: #38bdf8;
    padding: 11px 8px;
    border-radius: 12px;
    font-size: 12px;
    font-weight: 700;
    outline: none;
    cursor: pointer;
    max-width: 155px;
    text-overflow: ellipsis;
  }}

  .format-chooser-select:focus {{
    border-color: #38bdf8;
  }}

  /* Real-time Video Render Progress Box */
  .video-progress-box {{
    display: none;
    flex-direction: column;
    gap: 6px;
    background: #090c14;
    border: 1px solid #1f2a3e;
    border-radius: 10px;
    padding: 10px;
  }}

  .video-progress-label {{
    font-size: 12px;
    font-weight: 700;
    color: #fbbf24;
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  .progress-track {{
    width: 100%;
    height: 8px;
    background: #151a26;
    border-radius: 4px;
    overflow: hidden;
  }}

  .progress-fill {{
    width: 0%;
    height: 100%;
    background: linear-gradient(90deg, #7c3aed, #00e5ff);
    transition: width 0.2s ease;
  }}

  .progress-info-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 11px;
    color: #94a3b8;
  }}

  .btn-cancel-recording {{
    background: #ef4444;
    border: none;
    color: white;
    font-size: 11px;
    font-weight: 800;
    padding: 4px 8px;
    border-radius: 6px;
    cursor: pointer;
  }}

  .render-status-text {{
    font-size: 12px;
    font-weight: 700;
    color: #a78bfa;
    text-align: center;
    min-height: 18px;
  }}

  /* Saved Echo Result Card */
  .result-card {{
    display: none;
    margin-top: 14px;
    background: rgba(15, 23, 42, 0.95);
    border: 1px solid rgba(167, 139, 250, 0.4);
    border-radius: 12px;
    padding: 12px 14px;
    box-shadow: 0 4px 18px rgba(0, 0, 0, 0.5), inset 0 0 12px rgba(124, 58, 237, 0.12);
    animation: fadeInResult 0.35s ease-out;
  }}

  @keyframes fadeInResult {{
    from {{ opacity: 0; transform: translateY(6px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}

  .result-card-header {{
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 3px;
    margin-bottom: 10px;
    text-align: center;
  }}

  .result-saved-badge {{
    font-size: 13.5px;
    font-weight: 800;
    color: #34d399;
    text-shadow: 0 0 10px rgba(52, 211, 153, 0.45);
  }}

  .result-filename {{
    font-size: 11.5px;
    font-weight: 600;
    color: #93c5fd;
    word-break: break-all;
    max-width: 100%;
  }}

  .result-player-wrapper {{
    margin: 6px 0 10px 0;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }}

  .result-player-label {{
    font-size: 12px;
    font-weight: 700;
    color: #e2e8f0;
  }}

  .result-audio-player {{
    width: 100%;
    height: 40px;
    border-radius: 8px;
    outline: none;
  }}

  .result-video-player {{
    width: 100%;
    max-height: 180px;
    border-radius: 8px;
    background: #000;
  }}

  .result-download-btn {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    width: 100%;
    min-height: 44px;
    background: linear-gradient(180deg, #6366f1 0%, #4f46e5 100%);
    color: #ffffff;
    font-size: 13.5px;
    font-weight: 800;
    border-radius: 9px;
    text-decoration: none;
    border: 1px solid #818cf8;
    box-shadow: 0 2px 10px rgba(79, 70, 229, 0.4);
    cursor: pointer;
    transition: filter 0.15s ease;
    margin-top: 4px;
  }}

  .result-download-btn:active {{
    filter: brightness(0.85);
  }}

  .result-tip-text {{
    margin-top: 8px;
    font-size: 11px;
    font-weight: 600;
    color: #94a3b8;
    text-align: center;
    line-height: 1.4;
  }}

  .save-link-red {{
    display: none;
    margin-top: 8px;
    color: #fca5a5;
    font-size: 13px;
    font-weight: 700;
    text-decoration: underline;
    text-align: center;
    cursor: pointer;
    padding: 6px;
    background: transparent;
    border: none;
    box-shadow: none;
  }}

  .save-link-red:hover {{
    color: #ef4444;
  }}

  /* ==================== 5) SETTINGS & NOTE MODALS ==================== */
  .modal-overlay {{
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: rgba(0, 0, 0, 0.85);
    backdrop-filter: blur(10px);
    z-index: 10000;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 18px;
    opacity: 0;
    transition: opacity 0.25s ease;
  }}

  .modal-overlay.open {{
    display: flex;
    opacity: 1;
  }}

  .modal-card {{
    background: #0d0d10;
    border: 1.5px solid rgba(0, 229, 255, 0.35);
    box-shadow: 0 10px 35px rgba(0,0,0,0.9), 0 0 25px rgba(0, 229, 255, 0.2);
    border-radius: 20px;
    width: 100%;
    max-width: 400px;
    max-height: 85vh;
    overflow-y: auto;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }}

  .modal-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid rgba(255,255,255,0.1);
    padding-bottom: 10px;
  }}

  .modal-title {{
    font-size: 17px;
    font-weight: 800;
    color: #00e5ff;
  }}

  .modal-close-btn {{
    background: none;
    border: none;
    color: #94a3b8;
    font-size: 24px;
    cursor: pointer;
  }}

  .lang-group {{
    display: flex;
    flex-direction: column;
    gap: 8px;
  }}

  .lang-item {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #141824;
    border: 1px solid #242c3d;
    padding: 12px 14px;
    border-radius: 12px;
    cursor: pointer;
    font-size: 14px;
    font-weight: 700;
    color: #e2e8f0;
  }}

  .lang-item.selected {{
    border-color: #00e5ff;
    background: rgba(0, 229, 255, 0.12);
    color: #00e5ff;
  }}

  .btn-note-row {{
    background: #141824;
    border: 1px solid #242c3d;
    padding: 12px 14px;
    border-radius: 12px;
    cursor: pointer;
    font-size: 14px;
    font-weight: 700;
    color: #fbbf24;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}

  .note-content-box {{
    background: #090a0f;
    border: 1px solid #242c3d;
    border-radius: 12px;
    padding: 16px;
    font-size: 13px;
    line-height: 1.6;
    color: #cbd5e1;
    white-space: pre-wrap;
    word-break: break-word;
  }}
</style>

<!-- Inlined lamejs (192kbps MP3 encoder for 100% offline usage) -->
<script>
{lame_js_code}
</script>
</head>
<body>

<!-- 1) SPLASH SCREEN -->
<div id="splash-screen">
  <canvas id="particles-canvas"></canvas>
  <div class="animated-neon-border"></div>
  <div class="splash-content">
    <div class="splash-glow-backdrop"></div>
    <img src="data:image/png;base64,{splash_b64}" alt="Splash Artwork" class="splash-img">
    <h1 class="splash-title">DD-3T ANDROID</h1>
    <p class="splash-sub">BY = FARHAN RAZA QADRI</p>
    <p class="splash-sub-extra">INSTAGRAM ID = SAGE_RASOOL</p>
  </div>
</div>

<!-- MAIN SCREEN -->
<div id="app-root">

  <!-- Top Bar -->
  <header class="top-bar">
    <div class="top-left-group">
      <img src="data:image/png;base64,{icon_b64}" alt="Icon" class="top-icon">
      <button class="top-gear-btn" id="btn-settings" title="Settings">⚙️</button>
      <span class="top-title">BOSS DD-3T REPLICA</span>
    </div>
    <div class="top-badge">OFFLINE DSP AUDIO</div>
  </header>

  <!-- ==================== PEDAL DESIGN BOX (990 x 1198) ==================== -->
  <main class="pedal-card" id="pedal-box">
    <!-- Side vertical texts -->
    <div class="p-side-left">OUTPUT • DIRECT OUT</div>
    <div class="p-side-right">INPUT • TEMPO</div>

    <!-- Black Top Panel -->
    <div class="p-black-panel"></div>

    <!-- CHECK & LED -->
    <span class="p-check-text">CHECK</span>
    <div class="p-check-led" id="check-led"></div>

    <!-- Knob 1: E.LEVEL -->
    <div class="p-knob-label p-pos-k1">E.LEVEL</div>
    <div class="p-knob-bezel p-pos-k1"></div>
    <div class="p-knob-disc p-pos-k1" id="disc-elevel">
      <div class="p-knob-line"></div>
    </div>
    <div class="p-knob-val p-pos-k1" id="val-elevel">50%</div>

    <!-- Knob 2: F.BACK -->
    <div class="p-knob-label p-pos-k2">F.BACK</div>
    <div class="p-knob-bezel p-pos-k2"></div>
    <div class="p-knob-disc p-pos-k2" id="disc-fback">
      <div class="p-knob-line"></div>
    </div>
    <div class="p-knob-val p-pos-k2" id="val-fback">40%</div>

    <!-- Knob 3: D.TIME -->
    <div class="p-knob-label p-pos-k3">D.TIME</div>
    <div class="p-knob-bezel p-pos-k3"></div>
    <div class="p-knob-disc p-pos-k3" id="disc-dtime">
      <div class="p-knob-line"></div>
    </div>
    <div class="p-knob-val p-pos-k3" id="val-dtime">113 ms</div>

    <!-- Knob 4: MODE -->
    <div class="p-knob-label p-pos-k4">MODE</div>
    <div class="p-knob-bezel p-pos-k4"></div>
    <div class="p-knob-disc p-pos-k4" id="disc-mode">
      <div class="p-knob-line"></div>
    </div>
    <div class="p-knob-val p-pos-k4" id="val-mode">M (200ms)</div>

    <!-- SET TEMPO: HOLD -->
    <div class="p-set-tempo">SET TEMPO: HOLD</div>

    <!-- Digital Delay & DD-3T -->
    <div class="p-digital-delay">Digital Delay</div>
    <div class="p-dd3t">DD-3T</div>

    <!-- Footswitch Pad -->
    <div class="p-footswitch" id="footswitch-plate"></div>
    <div class="p-boss-text">BOSS</div>
    <div class="p-footswitch-hint">TAP TO TOGGLE ON / BYPASS</div>

    <!-- Black Stub under pad -->
    <div class="p-bottom-stub"></div>

    <!-- Delay Readout Pill -->
    <div class="p-delay-pill">
      <span class="p-delay-ms" id="pill-ms">Delay: 112.5 ms</span>
      <span class="p-delay-bpm" id="pill-bpm">(533 BPM)</span>
    </div>

    <!-- Action Buttons Row -->
    <button class="p-btn-tap" id="btn-tap-tempo">
      <span>⏱</span>
      <span id="txt-tap-btn">TAP TEMPO</span>
    </button>
    <button class="p-btn-effect" id="btn-effect-toggle">
      <span class="p-effect-dot"></span>
      <span id="txt-effect-btn">EFFECT: ON</span>
    </button>
  </main>

  <!-- ==================== RECORDING PLAYER CARD ==================== -->
  <section class="audio-player-card">
    <div class="player-card-header">
      <div class="player-title-text">
        <span>🎙️</span>
        <span id="txt-card-title">ऑडियो रिकॉर्डिंग प्लेयर</span>
      </div>
      <div class="echo-applied-pill hidden" id="echo-applied-pill">
        <span class="red-dot"></span>
        <span id="txt-echo-badge">इस रिकॉर्डिंग में Echo लगा है</span>
      </div>
    </div>

    <!-- Big Glowing Blue Button -->
    <button class="btn-file-pick" id="btn-open-file">
      <span>📂</span>
      <span id="txt-pick-file-btn">फ़ाइल चुनो (PICK RECORDING)</span>
    </button>
    <input type="file" id="native-file-input" accept="audio/*,video/*">

    <!-- Dark rounded row showing ONLY the chosen file name -->
    <div class="file-name-row">
      <span class="file-name-label" id="file-name-label">अभी कोई फ़ाइल नहीं चुनी</span>
    </div>

    <!-- Video Preview Box (if video file loaded) -->
    <div class="video-preview-wrapper" id="video-preview-wrapper">
      <video class="video-preview-player" id="video-core" playsinline preload="auto"></video>
    </div>

    <!-- Dark Player Box -->
    <div class="player-box">
      <div class="time-slider-row">
        <span class="time-stamp" id="time-current">0:00</span>
        <input type="range" class="custom-seek-bar" id="seek-bar" min="0" max="100" value="0" step="0.1">
        <span class="time-stamp" id="time-total">0:00</span>
      </div>

      <div class="player-actions-row">
        <button class="btn-play-pause" id="btn-play-pause">
          <span>▶</span>
          <span id="txt-play-btn">चलाओ (PLAY)</span>
        </button>
        <button class="btn-loop-toggle" id="btn-loop-toggle">
          <span>🔁</span>
          <span id="txt-loop-btn">लूप: चालू</span>
        </button>
        <button class="btn-restart" id="btn-restart">
          <span>⏮</span>
          <span id="txt-restart-btn">शुरू से</span>
        </button>
      </div>
    </div>

    <hr class="card-divider">

    <!-- DOWNLOAD SECTION: Big Purple Button + Format Chooser Dropdown -->
    <div class="export-controls-row">
      <button class="btn-export-purple" id="btn-export-wav">
        <span id="txt-export-btn">⬇ इको वाली रिकॉर्डिंग डाउनलोड करो</span>
      </button>

      <select class="format-chooser-select" id="format-select">
        <option value="wav">WAV (best quality)</option>
        <option value="mp3">MP3 (small size)</option>
      </select>
    </div>

    <!-- Video Real-Time Progress Box -->
    <div class="video-progress-box" id="video-progress-box">
      <div class="video-progress-label">
        <span>⏳</span>
        <span id="txt-video-progress-msg">वीडियो बन रही है... इसे बंद मत करना</span>
      </div>
      <div class="progress-track">
        <div class="progress-fill" id="progress-fill"></div>
      </div>
      <div class="progress-info-row">
        <span id="progress-percent">0%</span>
        <button class="btn-cancel-recording" id="btn-cancel-video">रद्द करें (Cancel)</button>
      </div>
    </div>

    <div class="render-status-text" id="render-status"></div>
    <a class="save-link-red" id="save-link-red" download="echo_recording.wav">डाउनलोड नहीं हुई, यहाँ दबाओ</a>

    <!-- Result Card (shown after export with player, direct link, and tip) -->
    <div class="result-card" id="result-card">
      <div class="result-card-header">
        <span class="result-saved-badge" id="result-saved-badge">✔ फ़ाइल Downloads फ़ोल्डर में सेव हो गई</span>
        <span class="result-filename" id="result-filename">echo_recording.wav</span>
      </div>
      <div class="result-player-wrapper">
        <div class="result-player-label" id="txt-result-player-label">🎧 इको वाली आवाज़ सुनो:</div>
        <audio class="result-audio-player" id="result-audio-player" controls preload="metadata"></audio>
        <video class="result-video-player" id="result-video-player" controls preload="metadata" style="display:none;"></video>
      </div>
      <a class="result-download-btn" id="result-download-link" download="echo_recording.wav">
        <span>⬇</span> <span id="txt-result-dl-link">डाउनलोड करो (यहाँ दबाओ)</span>
      </a>
      <div class="result-tip-text" id="txt-result-tip">
        💡 फ़ाइल सेव न हो तो इस लिंक को देर तक दबाओ और 'डाउनलोड लिंक' चुनो
      </div>
    </div>
  </section>

</div>

<!-- Audio Core Element (for audio files) -->
<audio id="audio-core" playsinline preload="auto"></audio>

<!-- SETTINGS MODAL -->
<div class="modal-overlay" id="settings-modal">
  <div class="modal-card">
    <div class="modal-header">
      <h3 class="modal-title" id="txt-settings-heading">सेटिंग्स (Settings)</h3>
      <button class="modal-close-btn" id="btn-close-settings">&times;</button>
    </div>

    <div class="lang-group">
      <label style="font-size: 13px; font-weight: 700; color: #8be4ff;" id="txt-select-lang">भाषा चुनें (Language):</label>
      <div class="lang-item selected" data-lang="hi">
        <span>हिन्दी (Hindi - Devanagari)</span>
        <span>🇮🇳</span>
      </div>
      <div class="lang-item" data-lang="rh">
        <span>Roman Hindi (Hinglish)</span>
        <span>🔤</span>
      </div>
      <div class="lang-item" data-lang="en">
        <span>English</span>
        <span>🌐</span>
      </div>
    </div>

    <div class="btn-note-row" id="btn-open-note">
      <span id="txt-note-label">विशेष सूचना (Note)</span>
      <span>➔</span>
    </div>
  </div>
</div>

<!-- NOTE MODAL -->
<div class="modal-overlay" id="note-modal">
  <div class="modal-card">
    <div class="modal-header">
      <h3 class="modal-title" id="txt-note-modal-heading">विशेष सूचना (Note)</h3>
      <button class="modal-close-btn" id="btn-close-note">&times;</button>
    </div>
    <div class="note-content-box" id="note-text-body"></div>
  </div>
</div>

<script>
(function() {{
  'use strict';

  // --- LOCALIZED TRANSLATIONS ---
  const I18N = {{
    hi: {{
      cardTitle: "ऑडियो रिकॉर्डिंग प्लेयर",
      echoBadge: "इस रिकॉर्डिंग में Echo लगा है",
      pickFile: "फ़ाइल चुनो (PICK RECORDING)",
      noFile: "अभी कोई फ़ाइल नहीं चुनी",
      playBtn: "चलाओ (PLAY)",
      pauseBtn: "रोको (PAUSE)",
      loopOn: "लूप: चालू",
      loopOff: "लूप: बंद",
      restartBtn: "शुरू से",
      exportBtn: "⬇ इको वाली रिकॉर्डिंग डाउनलोड करो",
      preparing: "⏳ तैयार हो रही है...",
      downloaded: "✔ डाउनलोड हो गई",
      noFileAlert: "पहले फ़ाइल चुनो",
      fallbackDownload: "डाउनलोड नहीं हुई, यहाँ दबाओ",
      saveBtn: "⬇ सेव करो",
      tapBtn: "TAP TEMPO",
      effectOn: "EFFECT: ON",
      effectBypass: "EFFECT: BYPASS",
      settingsHeading: "सेटिंग्स (Settings)",
      selectLang: "भाषा चुनें (Language):",
      noteLabel: "विशेष सूचना (Note)",
      rendering: "बन रही है... कृपया प्रतीक्षा करें",
      ready: "तैयार!",
      errorDecode: "ऑडियो फ़ाइल डिकोड करने में त्रुटि",
      selectFileFirst: "कृपया पहले कोई ऑडियो या वीडियो फ़ाइल चुनें",
      bypassConfirm: "इफ़ेक्ट बंद है, फिर भी बनाना है?",
      videoProgressMsg: "वीडियो बन रही है... इसे बंद मत करना",
      tailMsg: "इको टेल रिकॉर्ड हो रही है...",
      cancelled: "रद्द किया गया",
      optWav: "WAV (best quality)",
      optMp3: "MP3 (small size)",
      optVideo: "वीडियो (इको वाली आवाज़ के साथ)",
      optAudioOnlyWav: "सिर्फ़ आवाज़ (WAV)",
      optAudioOnlyMp3: "सिर्फ़ आवाज़ (MP3)",
      savedNotice: "✔ फ़ाइल Downloads फ़ोल्डर में सेव हो गई",
      listenLabel: "🎧 इको वाली आवाज़ सुनो:",
      directDlBtn: "डाउनलोड करो (यहाँ दबाओ)",
      directDlTip: "💡 फ़ाइल सेव न हो तो इस लिंक को देर तक दबाओ और 'डाउनलोड लिंक' चुनो",
      noteText: "THIS DD-3T APP HAS BEEN MADE BY FARHAN RAZA QADRI, WHOSE INSTAGRAM IDs ARE @SAGE_RASOOL AND @FARHAN_RAZA_QADRI_31317.\\n\\nMORE UPDATES WILL COME TO THIS APP, AND IN THE UPDATES YOU WILL ALL GET TO SEE DD3, DD5, DD6, DD7, DD8 TOO.\\n\\nACTION WILL BE TAKEN AGAINST ANYONE WHO SHARES THIS APP FURTHER. IF ANYONE WANTS THE APP, SEND THEM TO FARHAN RAZA QADRI'S NUMBER AND HE WILL GIVE IT TO THEM."
    }},
    rh: {{
      cardTitle: "Audio Recording Player",
      echoBadge: "Is recording me Echo laga hai",
      pickFile: "File Chuno (PICK RECORDING)",
      noFile: "Abhi koi file nahi chuni",
      playBtn: "Chalao (PLAY)",
      pauseBtn: "Roko (PAUSE)",
      loopOn: "Loop: Chalu",
      loopOff: "Loop: Band",
      restartBtn: "Shuru se",
      exportBtn: "⬇ Echo wali recording download karo",
      preparing: "⏳ Taiyaar ho rahi hai...",
      downloaded: "✔ Download ho gayi",
      noFileAlert: "Pehle file chuno",
      fallbackDownload: "Download nahi hui, yahan dabao",
      saveBtn: "⬇ Save karo",
      tapBtn: "TAP TEMPO",
      effectOn: "EFFECT: ON",
      effectBypass: "EFFECT: BYPASS",
      settingsHeading: "Settings",
      selectLang: "Bhasha Chunein (Language):",
      noteLabel: "Special Note",
      rendering: "Ban rahi hai... Please wait",
      ready: "Taiyaar!",
      errorDecode: "Audio decode karne me error aayi",
      selectFileFirst: "Pehle koi audio ya video file chunein",
      bypassConfirm: "Effect band hai, fir bhi banana hai?",
      videoProgressMsg: "Video ban rahi hai... ise band mat karna",
      tailMsg: "Echo tail record ho rahi hai...",
      cancelled: "Radd kiya gaya",
      optWav: "WAV (best quality)",
      optMp3: "MP3 (small size)",
      optVideo: "Video (Echo wali awaaz ke saath)",
      optAudioOnlyWav: "Sirf Awaaz (WAV)",
      optAudioOnlyMp3: "Sirf Awaaz (MP3)",
      savedNotice: "✔ File Downloads folder me save ho gayi",
      listenLabel: "🎧 Echo wali aawaz suno:",
      directDlBtn: "Download karo (Yahan dabao)",
      directDlTip: "💡 File save na ho to is link ko der tak dabao aur 'Download link' chuno",
      noteText: "YEH DD-3T APP FARHAN RAZA QADRI NE BANAYA HAI, JINKI INSTAGRAM IDs @SAGE_RASOOL AUR @FARHAN_RAZA_QADRI_31317 HAIN.\\n\\nIS APP ME AUR BHI UPDATES AAYENGE, AUR UPDATES ME AAP SABHI KO DD3, DD5, DD6, DD7, DD8 BHI DEKHNE KO MILEGA.\\n\\nJO BHI IS APP KO AAGE SHARE KAREGA USKE KHILAF ACTION LIYA JAYEGA. AGAR KISI KO APP CHAHIYE TO UNHE FARHAN RAZA QADRI KE NUMBER PAR BHEJEIN AUR WO UNHE DE DENGE."
    }},
    en: {{
      cardTitle: "Audio Recording Player",
      echoBadge: "This recording has Echo applied",
      pickFile: "PICK RECORDING",
      noFile: "No file chosen yet",
      playBtn: "PLAY",
      pauseBtn: "PAUSE",
      loopOn: "Loop: ON",
      loopOff: "Loop: OFF",
      restartBtn: "Restart",
      exportBtn: "⬇ Download recording with echo",
      preparing: "⏳ Preparing...",
      downloaded: "✔ Downloaded",
      noFileAlert: "Please select a file first",
      fallbackDownload: "Download didn't start? Tap here",
      saveBtn: "⬇ Save File",
      tapBtn: "TAP TEMPO",
      effectOn: "EFFECT: ON",
      effectBypass: "EFFECT: BYPASS",
      settingsHeading: "Settings",
      selectLang: "Select Language:",
      noteLabel: "Important Note",
      rendering: "Rendering echo... Please wait",
      ready: "Ready!",
      errorDecode: "Error decoding audio file",
      selectFileFirst: "Please select an audio or video file first",
      bypassConfirm: "Effect is bypassed, do you still want to export?",
      videoProgressMsg: "Creating video... please do not close",
      tailMsg: "Recording echo tail...",
      cancelled: "Cancelled",
      optWav: "WAV (best quality)",
      optMp3: "MP3 (small size)",
      optVideo: "Video (with echo sound)",
      optAudioOnlyWav: "Audio only (WAV)",
      optAudioOnlyMp3: "Audio only (MP3)",
      savedNotice: "✔ File saved to Downloads folder",
      listenLabel: "🎧 Listen to echo recording:",
      directDlBtn: "Download file (Tap here)",
      directDlTip: "💡 If file doesn't save, long-press this link and select 'Download link'",
      noteText: "THIS DD-3T APP HAS BEEN MADE BY FARHAN RAZA QADRI, WHOSE INSTAGRAM IDs ARE @SAGE_RASOOL AND @FARHAN_RAZA_QADRI_31317.\\n\\nMORE UPDATES WILL COME TO THIS APP, AND IN THE UPDATES YOU WILL ALL GET TO SEE DD3, DD5, DD6, DD7, DD8 TOO.\\n\\nACTION WILL BE TAKEN AGAINST ANYONE WHO SHARES THIS APP FURTHER. IF ANYONE WANTS THE APP, SEND THEM TO FARHAN RAZA QADRI'S NUMBER AND HE WILL GIVE IT TO THEM."
    }}
  }};

  let currentLang = 'hi';

  function applyLanguage(lang) {{
    currentLang = lang;
    const t = I18N[lang] || I18N.hi;

    document.getElementById('txt-card-title').textContent = t.cardTitle;
    document.getElementById('txt-echo-badge').textContent = t.echoBadge;
    document.getElementById('txt-pick-file-btn').textContent = t.pickFile;
    if (!hasLoadedFile) {{
      document.getElementById('file-name-label').textContent = t.noFile;
    }}
    const activeMedia = getActiveMediaElement();
    document.getElementById('txt-play-btn').textContent = activeMedia.paused ? t.playBtn : t.pauseBtn;
    document.getElementById('txt-loop-btn').textContent = isLooping ? t.loopOn : t.loopOff;
    document.getElementById('txt-restart-btn').textContent = t.restartBtn;
    document.getElementById('txt-export-btn').textContent = t.exportBtn;
    document.getElementById('txt-tap-btn').textContent = t.tapBtn;
    document.getElementById('txt-effect-btn').textContent = isEffectOn ? t.effectOn : t.effectBypass;
    document.getElementById('txt-settings-heading').textContent = t.settingsHeading;
    document.getElementById('txt-select-lang').textContent = t.selectLang;
    document.getElementById('txt-note-label').textContent = t.noteLabel;
    document.getElementById('txt-note-modal-heading').textContent = t.noteLabel;
    document.getElementById('note-text-body').textContent = t.noteText;
    document.getElementById('txt-video-progress-msg').textContent = t.videoProgressMsg;

    const txtResLabel = document.getElementById('txt-result-player-label');
    if (txtResLabel) txtResLabel.textContent = t.listenLabel || "🎧 इको वाली आवाज़ सुनो:";
    const txtResDl = document.getElementById('txt-result-dl-link');
    if (txtResDl) txtResDl.textContent = t.directDlBtn || "डाउनलोड करो (यहाँ दबाओ)";
    const txtResTip = document.getElementById('txt-result-tip');
    if (txtResTip) txtResTip.textContent = t.directDlTip || "💡 फ़ाइल सेव न हो तो इस लिंक को देर तक दबाओ और 'डाउनलोड लिंक' चुनो";

    updateFormatOptions();

    document.querySelectorAll('.lang-item').forEach(el => {{
      el.classList.toggle('selected', el.getAttribute('data-lang') === lang);
    }});
  }}

  // --- FLOATING PARTICLES CANVAS ---
  const canvas = document.getElementById('particles-canvas');
  const pctx = canvas.getContext('2d');
  let particles = [];
  function resizeCanvas() {{
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  }}
  window.addEventListener('resize', resizeCanvas);
  resizeCanvas();

  for (let i = 0; i < 40; i++) {{
    particles.push({{
      x: Math.random() * canvas.width,
      y: Math.random() * canvas.height,
      radius: Math.random() * 2 + 0.8,
      dx: (Math.random() - 0.5) * 0.4,
      dy: -Math.random() * 0.6 - 0.2,
      alpha: Math.random() * 0.7 + 0.3
    }});
  }}

  let animFrameId = null;
  function animateParticles() {{
    pctx.clearRect(0, 0, canvas.width, canvas.height);
    for (let p of particles) {{
      p.x += p.dx;
      p.y += p.dy;
      if (p.y < 0) {{
        p.y = canvas.height + 5;
        p.x = Math.random() * canvas.width;
      }}
      pctx.beginPath();
      pctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
      pctx.fillStyle = `rgba(0, 229, 255, ${{p.alpha}})`;
      pctx.shadowBlur = 6;
      pctx.shadowColor = '#00e5ff';
      pctx.fill();
    }}
    animFrameId = requestAnimationFrame(animateParticles);
  }}
  animateParticles();

  // 3.5s Splash Screen timer with smooth fade-out
  setTimeout(() => {{
    const splash = document.getElementById('splash-screen');
    splash.classList.add('fade-out');
    setTimeout(() => {{
      splash.style.display = 'none';
      if (animFrameId) cancelAnimationFrame(animFrameId);
    }}, 800);
  }}, 3500);

  // --- WEB AUDIO DSP ENGINE ---
  let audioCtx = null;
  let isEffectOn = true;
  let elevel = 0.50; // 50%
  let fback = 0.40;  // 40%
  let dtime = 0.50;  // 112.5ms in M mode
  const MODES = ['S', 'M', 'L', 'SHORT_LOOP'];
  let modeIndex = 1; // Default 'M' (25 to 200ms)

  const MODE_INFO = {{
    S: {{ min: 0.0125, max: 0.05, label: "S (50ms)", deg: -60 }},
    M: {{ min: 0.025, max: 0.20, label: "M (200ms)", deg: -20 }},
    L: {{ min: 0.050, max: 0.80, label: "L (800ms)", deg: 20 }},
    SHORT_LOOP: {{ min: 0.050, max: 0.80, label: "SHORT LOOP", deg: 60 }}
  }};

  let masterSource = null;
  let dryGain = null;
  let delayNode = null;
  let lpFilter = null;
  let feedbackGain = null;
  let wetGain = null;

  function initAudio() {{
    if (audioCtx) return;
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    audioCtx = new AudioCtx();

    masterSource = audioCtx.createGain();
    dryGain = audioCtx.createGain();
    wetGain = audioCtx.createGain();
    delayNode = audioCtx.createDelay(1.2);
    lpFilter = audioCtx.createBiquadFilter();
    feedbackGain = audioCtx.createGain();

    // 4500Hz lowpass filter
    lpFilter.type = 'lowpass';
    lpFilter.frequency.setValueAtTime(4500, audioCtx.currentTime);
    lpFilter.Q.setValueAtTime(0.707, audioCtx.currentTime);

    // Dry chain
    masterSource.connect(dryGain);
    dryGain.connect(audioCtx.destination);

    // Delay & feedback chain
    masterSource.connect(delayNode);
    delayNode.connect(lpFilter);
    lpFilter.connect(feedbackGain);
    feedbackGain.connect(delayNode); // feedback loop

    lpFilter.connect(wetGain);
    wetGain.connect(audioCtx.destination);

    updateDSP();
  }}

  function ensureAudio() {{
    if (!audioCtx) initAudio();
    if (audioCtx && audioCtx.state === 'suspended') {{
      audioCtx.resume();
    }}
  }}

  function getDelaySeconds() {{
    const modeKey = MODES[modeIndex];
    const range = MODE_INFO[modeKey];
    return range.min + dtime * (range.max - range.min);
  }}

  function updateDSP() {{
    if (!audioCtx) return;
    const now = audioCtx.currentTime;
    const dSec = getDelaySeconds();
    const modeKey = MODES[modeIndex];

    // Smooth change 35ms (no clicks)
    delayNode.delayTime.setTargetAtTime(dSec, now, 0.035);

    if (isEffectOn) {{
      dryGain.gain.setTargetAtTime(1.0, now, 0.035);
      wetGain.gain.setTargetAtTime(elevel * 1.3, now, 0.035);

      if (modeKey === 'SHORT_LOOP') {{
        feedbackGain.gain.setTargetAtTime(0.995, now, 0.035);
      }} else {{
        feedbackGain.gain.setTargetAtTime(fback * 0.95, now, 0.035);
      }}
    }} else {{
      dryGain.gain.setTargetAtTime(1.0, now, 0.035);
      wetGain.gain.setTargetAtTime(0.0, now, 0.035);
      feedbackGain.gain.setTargetAtTime(0.0, now, 0.035);
    }}

    // Update Live Value Text Displays
    const dMs = dSec * 1000;
    const dMsRound = dMs.toFixed(1);
    const bpm = Math.round(60000 / dMs);

    document.getElementById('val-elevel').textContent = `${{Math.round(elevel * 100)}}%`;
    document.getElementById('val-fback').textContent = `${{Math.round(fback * 100)}}%`;
    document.getElementById('val-dtime').textContent = `${{Math.round(dMs)}} ms`;
    document.getElementById('val-mode').textContent = MODE_INFO[modeKey].label;

    document.getElementById('pill-ms').textContent = `Delay: ${{dMsRound}} ms`;
    document.getElementById('pill-bpm').textContent = `(${{bpm}} BPM)`;

    updateEchoBadge();
  }}

  function updateEchoBadge() {{
    const badge = document.getElementById('echo-applied-pill');
    if (isEffectOn && hasLoadedFile) {{
      badge.classList.remove('hidden');
    }} else {{
      badge.classList.add('hidden');
    }}
  }}

  // --- LED BLINK AT DELAY TIME ---
  const checkLed = document.getElementById('check-led');
  let blinkTimer = null;

  function resetBlink() {{
    if (blinkTimer) clearInterval(blinkTimer);
    if (!isEffectOn) {{
      checkLed.classList.remove('lit');
      return;
    }}
    checkLed.classList.add('lit');
    const ms = Math.max(70, Math.min(1200, getDelaySeconds() * 1000));
    blinkTimer = setInterval(() => {{
      if (!isEffectOn) return;
      checkLed.classList.remove('lit');
      setTimeout(() => {{
        if (isEffectOn) checkLed.classList.add('lit');
      }}, 45);
    }}, ms);
  }}

  // --- EFFECT ON / BYPASS TOGGLE ---
  function toggleEffect() {{
    ensureAudio();
    isEffectOn = !isEffectOn;
    updateDSP();
    resetBlink();

    const btn = document.getElementById('btn-effect-toggle');
    const txt = document.getElementById('txt-effect-btn');
    const t = I18N[currentLang] || I18N.hi;

    if (isEffectOn) {{
      btn.classList.remove('bypassed');
      txt.textContent = t.effectOn;
    }} else {{
      btn.classList.add('bypassed');
      txt.textContent = t.effectBypass;
    }}
  }}

  document.getElementById('footswitch-plate').addEventListener('click', toggleEffect);
  document.getElementById('btn-effect-toggle').addEventListener('click', toggleEffect);

  // --- ROTARY KNOB CONTROLLER WITH POINTER CAPTURE ---
  function makeRotaryKnob(discId, initialVal, onValChange) {{
    const disc = document.getElementById(discId);
    let val = initialVal;

    function renderDeg() {{
      const deg = -135 + val * 270;
      disc.style.transform = `translate(-50%, -50%) rotate(${{deg}}deg)`;
    }}
    renderDeg();

    let startY = 0;
    let startVal = val;
    let isDragging = false;

    disc.addEventListener('pointerdown', (e) => {{
      ensureAudio();
      disc.setPointerCapture(e.pointerId);
      startY = e.clientY;
      startVal = val;
      isDragging = true;
      e.preventDefault();
    }});

    disc.addEventListener('pointermove', (e) => {{
      if (!isDragging) return;
      const deltaY = startY - e.clientY;
      val = Math.max(0.0, Math.min(1.0, startVal + deltaY * 0.006));
      renderDeg();
      onValChange(val);
    }});

    const finish = (e) => {{
      if (isDragging) {{
        isDragging = false;
        try {{ disc.releasePointerCapture(e.pointerId); }} catch(err) {{}}
      }}
    }};

    disc.addEventListener('pointerup', finish);
    disc.addEventListener('pointercancel', finish);

    disc.addEventListener('wheel', (e) => {{
      ensureAudio();
      e.preventDefault();
      const step = e.deltaY < 0 ? 0.04 : -0.04;
      val = Math.max(0.0, Math.min(1.0, val + step));
      renderDeg();
      onValChange(val);
    }}, {{ passive: false }});

    return {{
      set: (newV) => {{
        val = Math.max(0.0, Math.min(1.0, newV));
        renderDeg();
        onValChange(val);
      }},
      get: () => val
    }};
  }}

  const elevelKnob = makeRotaryKnob('disc-elevel', elevel, (v) => {{
    elevel = v;
    updateDSP();
  }});

  const fbackKnob = makeRotaryKnob('disc-fback', fback, (v) => {{
    fback = v;
    updateDSP();
  }});

  const dtimeKnob = makeRotaryKnob('disc-dtime', dtime, (v) => {{
    dtime = v;
    updateDSP();
    resetBlink();
  }});

  // Mode Knob: tap to cycle S -> M -> L -> SHORT LOOP
  const modeDisc = document.getElementById('disc-mode');
  function updateModeDisc() {{
    const key = MODES[modeIndex];
    modeDisc.style.transform = `translate(-50%, -50%) rotate(${{MODE_INFO[key].deg}}deg)`;
    updateDSP();
    resetBlink();
  }}
  updateModeDisc();

  document.getElementById('disc-mode').addEventListener('click', () => {{
    ensureAudio();
    modeIndex = (modeIndex + 1) % MODES.length;
    updateModeDisc();
  }});

  // --- TAP TEMPO ---
  let tapHistory = [];
  document.getElementById('btn-tap-tempo').addEventListener('click', () => {{
    ensureAudio();
    const now = performance.now();
    if (tapHistory.length > 0 && (now - tapHistory[tapHistory.length - 1] > 2000)) {{
      tapHistory = [];
    }}
    tapHistory.push(now);
    if (tapHistory.length > 5) tapHistory.shift();

    if (tapHistory.length >= 2) {{
      let deltas = [];
      for (let i = 1; i < tapHistory.length; i++) {{
        deltas.push((tapHistory[i] - tapHistory[i - 1]) / 1000);
      }}
      const avg = deltas.reduce((a, b) => a + b, 0) / deltas.length;
      const key = MODES[modeIndex];
      const r = MODE_INFO[key];
      const clamped = Math.max(r.min, Math.min(r.max, avg));
      const norm = (clamped - r.min) / (r.max - r.min);
      dtimeKnob.set(norm);
    }}
  }});

  // --- AUDIO & VIDEO PLAYER CORE ---
  const audioCore = document.getElementById('audio-core');
  const videoCore = document.getElementById('video-core');
  const videoPreviewWrapper = document.getElementById('video-preview-wrapper');
  const btnPlayPause = document.getElementById('btn-play-pause');
  const txtPlayBtn = document.getElementById('txt-play-btn');
  const btnLoopToggle = document.getElementById('btn-loop-toggle');
  const txtLoopBtn = document.getElementById('txt-loop-btn');
  const btnRestart = document.getElementById('btn-restart');
  const seekBar = document.getElementById('seek-bar');
  const timeCurrent = document.getElementById('time-current');
  const timeTotal = document.getElementById('time-total');
  const fileNameLabel = document.getElementById('file-name-label');
  const nativeFileInput = document.getElementById('native-file-input');
  const formatSelect = document.getElementById('format-select');

  let hasLoadedFile = false;
  let isVideoFile = false;
  let isLooping = true;
  let audioSourceNode = null;
  let videoSourceNode = null;
  let currentFileArrayBuffer = null;
  let currentFileObj = null;
  let currentFileName = 'recording';

  audioCore.loop = true;
  videoCore.loop = true;

  function getActiveMediaElement() {{
    return isVideoFile ? videoCore : audioCore;
  }}

  function connectActiveMedia() {{
    if (!audioCtx) return;
    if (isVideoFile) {{
      if (!videoSourceNode) {{
        videoSourceNode = audioCtx.createMediaElementSource(videoCore);
        videoSourceNode.connect(masterSource);
      }}
    }} else {{
      if (!audioSourceNode) {{
        audioSourceNode = audioCtx.createMediaElementSource(audioCore);
        audioSourceNode.connect(masterSource);
      }}
    }}
  }}

  function formatTime(sec) {{
    if (isNaN(sec) || sec < 0) sec = 0;
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return `${{m}}:${{s < 10 ? '0' : ''}}${{s}}`;
  }}

  function updateFormatOptions() {{
    const t = I18N[currentLang] || I18N.hi;
    const prevVal = formatSelect.value;
    formatSelect.innerHTML = '';

    if (isVideoFile) {{
      const oVid = document.createElement('option');
      oVid.value = 'video';
      oVid.textContent = t.optVideo;
      formatSelect.appendChild(oVid);

      const oWav = document.createElement('option');
      oWav.value = 'wav';
      oWav.textContent = t.optAudioOnlyWav;
      formatSelect.appendChild(oWav);

      const oMp3 = document.createElement('option');
      oMp3.value = 'mp3';
      oMp3.textContent = t.optAudioOnlyMp3;
      formatSelect.appendChild(oMp3);

      if (['video', 'wav', 'mp3'].includes(prevVal)) {{
        formatSelect.value = prevVal;
      }} else {{
        formatSelect.value = 'video';
      }}
    }} else {{
      const oWav = document.createElement('option');
      oWav.value = 'wav';
      oWav.textContent = t.optWav;
      formatSelect.appendChild(oWav);

      const oMp3 = document.createElement('option');
      oMp3.value = 'mp3';
      oMp3.textContent = t.optMp3;
      formatSelect.appendChild(oMp3);

      if (['wav', 'mp3'].includes(prevVal)) {{
        formatSelect.value = prevVal;
      }} else {{
        formatSelect.value = 'wav';
      }}
    }}
  }}

  // Open native file picker
  document.getElementById('btn-open-file').addEventListener('click', () => {{
    ensureAudio();
    nativeFileInput.click();
  }});

  nativeFileInput.addEventListener('change', async (e) => {{
    const file = e.target.files && e.target.files[0];
    if (!file) return;

    ensureAudio();
    currentFileObj = file;
    currentFileName = file.name.replace(/\\.[^/.]+$/, "");
    fileNameLabel.textContent = file.name;

    // Detect if video file
    isVideoFile = file.type.startsWith('video/') || /\\.(mp4|webm|mkv|mov|3gp|avi|m4v)$/i.test(file.name);

    try {{
      currentFileArrayBuffer = await file.arrayBuffer();
    }} catch(err) {{
      console.error('File arrayBuffer error:', err);
    }}

    const fileUrl = URL.createObjectURL(file);

    // Stop whichever element was playing previously
    audioCore.pause();
    videoCore.pause();

    if (isVideoFile) {{
      videoPreviewWrapper.style.display = 'block';
      videoCore.src = fileUrl;
      connectActiveMedia();
      videoCore.play().then(() => updatePlayPauseButton(true)).catch(() => updatePlayPauseButton(false));
    }} else {{
      videoPreviewWrapper.style.display = 'none';
      audioCore.src = fileUrl;
      connectActiveMedia();
      audioCore.play().then(() => updatePlayPauseButton(true)).catch(() => updatePlayPauseButton(false));
    }}

    hasLoadedFile = true;
    updateEchoBadge();
    updateFormatOptions();
  }});

  function updatePlayPauseButton(isPlaying) {{
    const t = I18N[currentLang] || I18N.hi;
    if (isPlaying) {{
      btnPlayPause.classList.add('is-playing');
      btnPlayPause.firstElementChild.textContent = '⏸';
      txtPlayBtn.textContent = t.pauseBtn;
    }} else {{
      btnPlayPause.classList.remove('is-playing');
      btnPlayPause.firstElementChild.textContent = '▶';
      txtPlayBtn.textContent = t.playBtn;
    }}
  }}

  btnPlayPause.addEventListener('click', () => {{
    ensureAudio();
    if (!hasLoadedFile) {{
      const t = I18N[currentLang] || I18N.hi;
      alert(t.selectFileFirst || "Please select an audio or video file first");
      return;
    }}
    connectActiveMedia();
    const media = getActiveMediaElement();
    if (media.paused) {{
      media.play().then(() => updatePlayPauseButton(true)).catch(() => updatePlayPauseButton(false));
    }} else {{
      media.pause();
      updatePlayPauseButton(false);
    }}
  }});

  btnLoopToggle.addEventListener('click', () => {{
    isLooping = !isLooping;
    audioCore.loop = isLooping;
    videoCore.loop = isLooping;
    const t = I18N[currentLang] || I18N.hi;
    btnLoopToggle.classList.toggle('loop-off', !isLooping);
    txtLoopBtn.textContent = isLooping ? t.loopOn : t.loopOff;
  }});

  btnRestart.addEventListener('click', () => {{
    if (!hasLoadedFile) return;
    const media = getActiveMediaElement();
    media.currentTime = 0;
    if (media.paused) {{
      media.play().then(() => updatePlayPauseButton(true)).catch(() => updatePlayPauseButton(false));
    }}
  }});

  function bindMediaEvents(media) {{
    media.addEventListener('timeupdate', () => {{
      if (getActiveMediaElement() !== media || !media.duration) return;
      timeCurrent.textContent = formatTime(media.currentTime);
      timeTotal.textContent = formatTime(media.duration);
      seekBar.value = (media.currentTime / media.duration) * 100;
    }});

    media.addEventListener('loadedmetadata', () => {{
      if (getActiveMediaElement() !== media) return;
      timeTotal.textContent = formatTime(media.duration);
    }});

    media.addEventListener('ended', () => {{
      if (!isLooping) updatePlayPauseButton(false);
    }});
  }}
  bindMediaEvents(audioCore);
  bindMediaEvents(videoCore);

  seekBar.addEventListener('input', (e) => {{
    const media = getActiveMediaElement();
    if (!media.duration) return;
    media.currentTime = (e.target.value / 100) * media.duration;
  }});

  // --- WAV ENCODER ---
  function encodeWAV(audioBuffer) {{
    const numChannels = 2;
    const sampleRate = audioBuffer.sampleRate;
    const bitDepth = 16;
    const left = audioBuffer.getChannelData(0);
    const right = audioBuffer.numberOfChannels > 1 ? audioBuffer.getChannelData(1) : left;
    const numSamples = left.length;

    let maxPeak = 0;
    for (let i = 0; i < numSamples; i++) {{
      const a = Math.abs(left[i]);
      const b = Math.abs(right[i]);
      if (a > maxPeak) maxPeak = a;
      if (b > maxPeak) maxPeak = b;
    }}
    const norm = maxPeak > 0.98 ? (0.98 / maxPeak) : 1.0;

    const bytesPerSample = bitDepth / 8;
    const blockAlign = numChannels * bytesPerSample;
    const buffer = new ArrayBuffer(44 + numSamples * blockAlign);
    const view = new DataView(buffer);

    function writeStr(offset, s) {{
      for (let i = 0; i < s.length; i++) {{
        view.setUint8(offset + i, s.charCodeAt(i));
      }}
    }}

    writeStr(0, 'RIFF');
    view.setUint32(4, 36 + numSamples * blockAlign, true);
    writeStr(8, 'WAVE');
    writeStr(12, 'fmt ');
    view.setUint32(16, 16, true);
    view.setUint16(20, 1, true); // PCM
    view.setUint16(22, numChannels, true);
    view.setUint32(24, sampleRate, true);
    view.setUint32(28, sampleRate * blockAlign, true);
    view.setUint16(32, blockAlign, true);
    view.setUint16(34, bitDepth, true);
    writeStr(36, 'data');
    view.setUint32(40, numSamples * blockAlign, true);

    let offset = 44;
    for (let i = 0; i < numSamples; i++) {{
      let sL = Math.max(-1, Math.min(1, left[i] * norm));
      let sR = Math.max(-1, Math.min(1, right[i] * norm));
      view.setInt16(offset, sL < 0 ? sL * 0x8000 : sL * 0x7FFF, true);
      offset += 2;
      view.setInt16(offset, sR < 0 ? sR * 0x8000 : sR * 0x7FFF, true);
      offset += 2;
    }}

    return new Blob([view], {{ type: 'audio/wav' }});
  }}

  // --- MP3 ENCODER (192 kbps using inlined lamejs) ---
  function encodeMP3(audioBuffer) {{
    const sampleRate = audioBuffer.sampleRate;
    const kbps = 192;
    const mp3encoder = new lamejs.Mp3Encoder(2, sampleRate, kbps);

    const left = audioBuffer.getChannelData(0);
    const right = audioBuffer.numberOfChannels > 1 ? audioBuffer.getChannelData(1) : left;
    const numSamples = left.length;

    let maxPeak = 0;
    for (let i = 0; i < numSamples; i++) {{
      const a = Math.abs(left[i]);
      const b = Math.abs(right[i]);
      if (a > maxPeak) maxPeak = a;
      if (b > maxPeak) maxPeak = b;
    }}
    const norm = maxPeak > 0.98 ? (0.98 / maxPeak) : 1.0;

    const leftInt = new Int16Array(numSamples);
    const rightInt = new Int16Array(numSamples);
    for (let i = 0; i < numSamples; i++) {{
      const sL = Math.max(-1, Math.min(1, left[i] * norm));
      const sR = Math.max(-1, Math.min(1, right[i] * norm));
      leftInt[i] = sL < 0 ? sL * 0x8000 : sL * 0x7FFF;
      rightInt[i] = sR < 0 ? sR * 0x8000 : sR * 0x7FFF;
    }}

    const mp3Chunks = [];
    const sampleBlockSize = 1152;
    for (let i = 0; i < numSamples; i += sampleBlockSize) {{
      const leftChunk = leftInt.subarray(i, i + sampleBlockSize);
      const rightChunk = rightInt.subarray(i, i + sampleBlockSize);
      const mp3buf = mp3encoder.encodeBuffer(leftChunk, rightChunk);
      if (mp3buf.length > 0) {{
        mp3Chunks.push(mp3buf);
      }}
    }}
    const flushBuf = mp3encoder.flush();
    if (flushBuf.length > 0) {{
      mp3Chunks.push(flushBuf);
    }}

    return new Blob(mp3Chunks, {{ type: 'audio/mp3' }});
  }}

  // --- AUDIO OFFLINE RENDERING ---
  async function renderAudioOffline() {{
    const decodedBuffer = await audioCtx.decodeAudioData(currentFileArrayBuffer.slice(0));
    const dSec = getDelaySeconds();
    const tail = Math.min(dSec * 12 + 1.0, 12.0);
    const totalDuration = decodedBuffer.duration + tail;
    const sampleRate = 44100;
    const totalFrames = Math.ceil(totalDuration * sampleRate);

    const offCtx = new OfflineAudioContext(2, totalFrames, sampleRate);
    const srcNode = offCtx.createBufferSource();
    srcNode.buffer = decodedBuffer;

    const offDry = offCtx.createGain();
    const offWet = offCtx.createGain();
    const offDelay = offCtx.createDelay(1.2);
    const offLp = offCtx.createBiquadFilter();
    const offFBack = offCtx.createGain();

    offLp.type = 'lowpass';
    offLp.frequency.setValueAtTime(4500, 0);
    offLp.Q.setValueAtTime(0.707, 0);

    offDelay.delayTime.setValueAtTime(dSec, 0);

    const modeKey = MODES[modeIndex];
    const effFeedback = (modeKey === 'SHORT_LOOP') ? 0.995 : (fback * 0.95);

    if (isEffectOn) {{
      offDry.gain.setValueAtTime(1.0, 0);
      offWet.gain.setValueAtTime(elevel * 1.3, 0);
      offFBack.gain.setValueAtTime(effFeedback, 0);
    }} else {{
      offDry.gain.setValueAtTime(1.0, 0);
      offWet.gain.setValueAtTime(0.0, 0);
      offFBack.gain.setValueAtTime(0.0, 0);
    }}

    // Offline Connections
    srcNode.connect(offDry);
    offDry.connect(offCtx.destination);

    srcNode.connect(offDelay);
    offDelay.connect(offLp);
    offLp.connect(offFBack);
    offFBack.connect(offDelay);

    offLp.connect(offWet);
    offWet.connect(offCtx.destination);

    srcNode.start(0);

    const renderedBuffer = await offCtx.startRendering();
    return renderedBuffer;
  }}

  // --- VIDEO REAL-TIME RECORDING (WITH ECHO & TAIL) ---
  let activeRecorder = null;
  let activeWakeLock = null;
  let isVideoRecordingInProgress = false;

  const videoProgressBox = document.getElementById('video-progress-box');
  const progressFill = document.getElementById('progress-fill');
  const progressPercent = document.getElementById('progress-percent');
  const btnCancelVideo = document.getElementById('btn-cancel-video');

  btnCancelVideo.addEventListener('click', () => {{
    if (activeRecorder && activeRecorder.state !== 'inactive') {{
      activeRecorder.stop();
    }}
    isVideoRecordingInProgress = false;
    videoCore.pause();
    releaseWakeLock();
    videoProgressBox.style.display = 'none';
    const t = I18N[currentLang] || I18N.hi;
    renderStatus.textContent = t.cancelled || "Cancelled";
    btnExportWav.disabled = false;
  }});

  async function requestWakeLock() {{
    if ('wakeLock' in navigator) {{
      try {{
        activeWakeLock = await navigator.wakeLock.request('screen');
      }} catch (err) {{
        console.warn('Wake Lock error:', err);
      }}
    }}
  }}

  async function releaseWakeLock() {{
    if (activeWakeLock) {{
      try {{
        await activeWakeLock.release();
      }} catch (e) {{}}
      activeWakeLock = null;
    }}
  }}

  async function renderVideoRealTime() {{
    const t = I18N[currentLang] || I18N.hi;
    const captureMethod = videoCore.captureStream || videoCore.mozCaptureStream;
    if (!captureMethod) {{
      throw new Error("Video capture not supported in this browser");
    }}

    // Destination stream node from Web Audio
    const streamDest = audioCtx.createMediaStreamDestination();
    dryGain.connect(streamDest);
    wetGain.connect(streamDest);

    // Get video stream
    const videoStream = captureMethod.call(videoCore);
    const videoTracks = videoStream.getVideoTracks();
    if (videoTracks.length === 0) {{
      throw new Error("No video tracks found in stream");
    }}

    const combinedStream = new MediaStream([
      videoTracks[0],
      streamDest.stream.getAudioTracks()[0]
    ]);

    // Choose preferred mimeType
    let selectedMime = 'video/webm';
    if (window.MediaRecorder && MediaRecorder.isTypeSupported('video/mp4;codecs=avc1,mp4a.40.2')) {{
      selectedMime = 'video/mp4;codecs=avc1,mp4a.40.2';
    }} else if (window.MediaRecorder && MediaRecorder.isTypeSupported('video/mp4')) {{
      selectedMime = 'video/mp4';
    }} else if (window.MediaRecorder && MediaRecorder.isTypeSupported('video/webm;codecs=vp9,opus')) {{
      selectedMime = 'video/webm;codecs=vp9,opus';
    }} else if (window.MediaRecorder && MediaRecorder.isTypeSupported('video/webm')) {{
      selectedMime = 'video/webm';
    }}

    const recorder = new MediaRecorder(combinedStream, {{ mimeType: selectedMime }});
    activeRecorder = recorder;
    isVideoRecordingInProgress = true;

    const recordedChunks = [];
    recorder.ondataavailable = (e) => {{
      if (e.data && e.data.size > 0) {{
        recordedChunks.push(e.data);
      }}
    }};

    // Progress updates
    videoProgressBox.style.display = 'flex';
    progressFill.style.width = '0%';
    progressPercent.textContent = '0%';
    document.getElementById('txt-video-progress-msg').textContent = t.videoProgressMsg;

    const progressHandler = () => {{
      if (!isVideoRecordingInProgress || !videoCore.duration) return;
      const pct = Math.min(100, Math.round((videoCore.currentTime / videoCore.duration) * 100));
      progressFill.style.width = `${{pct}}%`;
      progressPercent.textContent = `${{pct}}%`;
    }};
    videoCore.addEventListener('timeupdate', progressHandler);

    await requestWakeLock();

    return new Promise((resolve, reject) => {{
      recorder.onstop = () => {{
        videoCore.removeEventListener('timeupdate', progressHandler);
        try {{
          dryGain.disconnect(streamDest);
          wetGain.disconnect(streamDest);
        }} catch(e) {{}}
        releaseWakeLock();
        videoProgressBox.style.display = 'none';

        if (!isVideoRecordingInProgress) {{
          return reject(new Error("Recording cancelled"));
        }}
        isVideoRecordingInProgress = false;

        const isMp4 = selectedMime.includes('mp4');
        const finalBlob = new Blob(recordedChunks, {{ type: isMp4 ? 'video/mp4' : 'video/webm' }});
        resolve({{ blob: finalBlob, ext: isMp4 ? 'mp4' : 'webm' }});
      }};

      recorder.onerror = (err) => {{
        videoCore.removeEventListener('timeupdate', progressHandler);
        releaseWakeLock();
        videoProgressBox.style.display = 'none';
        isVideoRecordingInProgress = false;
        reject(err);
      }};

      // End of video listener to record echo tail
      const onVideoEnded = () => {{
        videoCore.removeEventListener('ended', onVideoEnded);
        document.getElementById('txt-video-progress-msg').textContent = t.tailMsg || "Recording echo tail...";
        progressFill.style.width = '100%';
        progressPercent.textContent = '100%';

        // Add tail: delay * 12 + 1s (max 6s for video)
        const dSec = getDelaySeconds();
        const tailMs = Math.min((dSec * 12 + 1.0) * 1000, 6000);

        setTimeout(() => {{
          if (recorder.state !== 'inactive') {{
            recorder.stop();
          }}
        }}, tailMs);
      }};
      videoCore.addEventListener('ended', onVideoEnded);

      // Start recording & playback from 0:00
      recorder.start(100);
      videoCore.currentTime = 0;
      videoCore.play().catch(err => {{
        recorder.stop();
        reject(err);
      }});
    }});
  }}

  // --- UNIFIED EXPORT HANDLER (1-TAP DIRECT DOWNLOAD) ---
  const btnExportWav = document.getElementById('btn-export-wav');
  const txtExportBtn = document.getElementById('txt-export-btn');
  const renderStatus = document.getElementById('render-status');
  const saveLinkRed = document.getElementById('save-link-red');

  btnExportWav.addEventListener('click', async () => {{
    const t = I18N[currentLang] || I18N.hi;

    // Check if file is selected
    if (!currentFileArrayBuffer) {{
      txtExportBtn.textContent = t.noFileAlert || "पहले फ़ाइल चुनो";
      btnExportWav.style.background = 'linear-gradient(180deg, #dc2626 0%, #b91c1c 100%)';
      btnExportWav.style.borderColor = '#ef4444';
      setTimeout(() => {{
        txtExportBtn.textContent = (I18N[currentLang] || I18N.hi).exportBtn;
        btnExportWav.style.background = '';
        btnExportWav.style.borderColor = '';
      }}, 2500);
      return;
    }}

    // Check if effect is bypassed
    if (!isEffectOn) {{
      const proceed = confirm(t.bypassConfirm || "इफ़ेक्ट बंद है, फिर भी बनाना है?");
      if (!proceed) return;
    }}

    ensureAudio();
    btnExportWav.disabled = true;
    txtExportBtn.textContent = t.preparing || "⏳ तैयार हो रही है...";
    saveLinkRed.style.display = 'none';
    renderStatus.textContent = '';

    const chosenFormat = formatSelect.value; // 'wav', 'mp3', or 'video'

    try {{
      let outBlob = null;
      let outExt = 'wav';
      let outMime = 'audio/wav';

      if (chosenFormat === 'video' && isVideoFile) {{
        // VIDEO RECORDING WITH ECHO
        const res = await renderVideoRealTime();
        outBlob = res.blob;
        outExt = res.ext || 'mp4';
        outMime = res.blob.type || 'video/mp4';
      }} else {{
        // AUDIO RENDERING (WAV or MP3)
        const renderedBuffer = await renderAudioOffline();

        if (chosenFormat === 'mp3') {{
          outBlob = encodeMP3(renderedBuffer);
          outExt = 'mp3';
          outMime = 'audio/mpeg';
        }} else {{
          outBlob = encodeWAV(renderedBuffer);
          outExt = 'wav';
          outMime = 'audio/wav';
        }}
      }}

      const outName = `${{currentFileName}}_echo.${{outExt}}`;
      const downloadUrl = URL.createObjectURL(outBlob);

      // SAVE STRATEGY: Try methods in order until one really works
      let savedNative = false;
      let statusNotice = t.savedNotice || "✔ फ़ाइल Downloads फ़ोल्डर में सेव हो गई";

      // Helper to convert blob to base64
      const blobToBase64 = (b) => {{
        return new Promise((resolve, reject) => {{
          const reader = new FileReader();
          reader.onloadend = () => resolve(reader.result);
          reader.onerror = reject;
          reader.readAsDataURL(b);
        }});
      }};

      // Method 1 (APK / WebView Wrapper / Capacitor):
      // 1a. Native AndroidBridge via MediaStore.Downloads
      if (window.AndroidBridge && (typeof window.AndroidBridge.saveFile === 'function' || typeof window.AndroidBridge.saveAudio === 'function')) {{
        try {{
          const b64 = await blobToBase64(outBlob);
          let bridgeRes = "";
          if (typeof window.AndroidBridge.saveFile === 'function') {{
            bridgeRes = window.AndroidBridge.saveFile(b64, outName, outMime);
          }} else {{
            bridgeRes = window.AndroidBridge.saveAudio(b64, outName);
          }}
          if (typeof bridgeRes === 'string' && bridgeRes.startsWith('SUCCESS')) {{
            savedNative = true;
            statusNotice = t.savedNotice || "✔ फ़ाइल Downloads फ़ोल्डर में सेव हो गई";
          }}
        }} catch (bridgeErr) {{
          console.warn("AndroidBridge save error:", bridgeErr);
        }}
      }}

      // 1b. Capacitor Filesystem Plugin (if running in Capacitor)
      if (!savedNative && window.Capacitor && window.Capacitor.Plugins && window.Capacitor.Plugins.Filesystem) {{
        try {{
          const b64 = await blobToBase64(outBlob);
          const cleanB64 = b64.includes(',') ? b64.split(',')[1] : b64;
          await window.Capacitor.Plugins.Filesystem.writeFile({{
            path: 'Download/' + outName,
            data: cleanB64,
            directory: 'DOCUMENTS',
            recursive: true
          }});
          savedNative = true;
          statusNotice = t.savedNotice || "✔ फ़ाइल Downloads फ़ोल्डर में सेव हो गई";
        }} catch(capErr) {{
          try {{
            const cleanB64 = b64.includes(',') ? b64.split(',')[1] : b64;
            await window.Capacitor.Plugins.Filesystem.writeFile({{
              path: outName,
              data: cleanB64,
              directory: 'DATA'
            }});
            savedNative = true;
          }} catch(e2) {{
            console.warn("Capacitor Filesystem write error:", e2);
          }}
        }}
      }}

      // Method 2 (Chrome browser / Web):
      // Blob anchor with URL.createObjectURL(blob), a.download = filename, a.click().
      // Do NOT revoke the object URL immediately (keep it alive for at least 60s).
      if (!savedNative) {{
        try {{
          const a = document.createElement('a');
          a.href = downloadUrl;
          a.download = outName;
          a.style.display = 'none';
          document.body.appendChild(a);
          a.click();
          setTimeout(() => {{
            try {{ document.body.removeChild(a); }} catch(e){{}}
          }}, 2000);
        }} catch(dlErr) {{
          console.warn('Anchor download error:', dlErr);
        }}
      }}

      // Method 3 (Web Share API - for mobile browsers when file sharing is supported)
      if (!savedNative && navigator.canShare) {{
        try {{
          const testFile = new File([outBlob], outName, {{ type: outMime }});
          if (navigator.canShare({{ files: [testFile] }})) {{
            // Validated shareable file
          }}
        }} catch(shareErr) {{
          console.warn('Web Share check error:', shareErr);
        }}
      }}

      // Method 4 (Visible Fallback Card):
      // Populate the result card with <audio controls> (or video), direct download link, and helpful tip
      const resultCard = document.getElementById('result-card');
      const resultSavedBadge = document.getElementById('result-saved-badge');
      const resultFilename = document.getElementById('result-filename');
      const resultAudioPlayer = document.getElementById('result-audio-player');
      const resultVideoPlayer = document.getElementById('result-video-player');
      const resultDownloadLink = document.getElementById('result-download-link');

      resultSavedBadge.textContent = statusNotice;
      resultFilename.textContent = outName;
      resultDownloadLink.href = downloadUrl;
      resultDownloadLink.download = outName;

      if (chosenFormat === 'video' && isVideoFile) {{
        resultVideoPlayer.src = downloadUrl;
        resultVideoPlayer.style.display = 'block';
        resultAudioPlayer.style.display = 'none';
      }} else {{
        resultAudioPlayer.src = downloadUrl;
        resultAudioPlayer.style.display = 'block';
        resultVideoPlayer.style.display = 'none';
      }}

      resultCard.style.display = 'block';
      setTimeout(() => {{
        resultCard.scrollIntoView({{ behavior: 'smooth', block: 'nearest' }});
      }}, 150);

      // Button shows "✔ डाउनलोड हो गई" for 3 seconds and returns to normal
      txtExportBtn.textContent = t.downloaded || "✔ डाउनलोड हो गई";
      btnExportWav.style.background = 'linear-gradient(180deg, #10b981 0%, #059669 100%)';
      btnExportWav.style.borderColor = '#34d399';
      renderStatus.textContent = '';

      setTimeout(() => {{
        txtExportBtn.textContent = (I18N[currentLang] || I18N.hi).exportBtn;
        btnExportWav.style.background = '';
        btnExportWav.style.borderColor = '';
        btnExportWav.disabled = false;
      }}, 3000);

    }} catch(err) {{
      console.error(err);
      if (err.message !== "Recording cancelled") {{
        renderStatus.textContent = (t.errorDecode || 'Error') + ': ' + err.message;
      }}
      txtExportBtn.textContent = (I18N[currentLang] || I18N.hi).exportBtn;
      btnExportWav.style.background = '';
      btnExportWav.style.borderColor = '';
      btnExportWav.disabled = false;
    }}
  }});

  // --- MODALS (SETTINGS & NOTE) ---
  const settingsModal = document.getElementById('settings-modal');
  const noteModal = document.getElementById('note-modal');

  document.getElementById('btn-settings').addEventListener('click', () => {{
    settingsModal.classList.add('open');
  }});
  document.getElementById('btn-close-settings').addEventListener('click', () => {{
    settingsModal.classList.remove('open');
  }});

  document.getElementById('btn-open-note').addEventListener('click', () => {{
    settingsModal.classList.remove('open');
    noteModal.classList.add('open');
  }});
  document.getElementById('btn-close-note').addEventListener('click', () => {{
    noteModal.classList.remove('open');
  }});

  [settingsModal, noteModal].forEach(m => {{
    m.addEventListener('click', (e) => {{
      if (e.target === m) m.classList.remove('open');
    }});
  }});

  document.querySelectorAll('.lang-item').forEach(el => {{
    el.addEventListener('click', () => {{
      const l = el.getAttribute('data-lang');
      applyLanguage(l);
    }});
  }});

  // Set Default Language
  applyLanguage('hi');

  // Initial LED & Blink
  resetBlink();

}})();
</script>
</body>
</html>
'''

with open('DD3T_Delay.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

os.makedirs('app/src/main/assets', exist_ok=True)
with open('app/src/main/assets/DD3T_Delay.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Successfully generated DD3T_Delay.html with Audio & Video Download features ({len(html_content)} bytes)")
