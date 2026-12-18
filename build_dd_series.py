import base64
import os
import shutil

# Load embedded base64 assets
with open('public/assets/aistudio/splash_calligraphy_white_800.png', 'rb') as f:
    splash_b64 = base64.b64encode(f.read()).decode('utf-8')

with open('public/assets/aistudio/pedal_icon_360.png', 'rb') as f:
    icon_b64 = base64.b64encode(f.read()).decode('utf-8')

html_doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<meta name="theme-color" content="#0f121a">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>BOSS DD Series Delay</title>
<link rel="icon" type="image/png" href="data:image/png;base64,{icon_b64}">
<link rel="apple-touch-icon" href="data:image/png;base64,{icon_b64}">
<style>
:root {{
  --bg: #0f121a;
  --surface: #151a26;
  --surface2: #1c2233;
  --border: rgba(255,255,255,0.09);
  --text: #e8eaf0;
  --muted: #8b95ad;
  --cream1: #e8e2d0;
  --cream2: #d9d2bc;
  --panel: #111216;
  --accent-blue: #38bdf8;
  --green: #22c55e;
  --red: #ef4444;
  --orange: #f97316;
  --purple: #a855f7;
  --teal: #14b8a6;
  --pink: #ec4899;
  --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --safe-t: env(safe-area-inset-top, 0px);
  --safe-b: env(safe-area-inset-bottom, 0px);
  --safe-l: env(safe-area-inset-left, 0px);
  --safe-r: env(safe-area-inset-right, 0px);
}}

* {{
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  -webkit-user-select: none;
  user-select: none;
  -webkit-tap-highlight-color: transparent;
}}

html, body {{
  width: 100%;
  min-height: 100%;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font);
  overflow-x: hidden;
  -webkit-font-smoothing: antialiased;
}}

button, input, select {{
  font-family: var(--font);
  color: inherit;
}}

input[type="text"], input[type="search"] {{
  -webkit-user-select: text;
  user-select: text;
}}

.hidden {{ display: none !important; }}

/* ==================== SPLASH SCREEN ==================== */
#splash {{
  position: fixed;
  inset: 0;
  z-index: 99999;
  background: #000000;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  cursor: pointer;
  transition: opacity 0.65s ease, visibility 0.65s ease;
}}
#splash.out {{
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
}}
#splash-canvas {{
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 1;
}}
.splash-border {{
  position: absolute;
  inset: calc(10px + var(--safe-t)) calc(10px + var(--safe-r)) calc(10px + var(--safe-b)) calc(10px + var(--safe-l));
  border-radius: 22px;
  border: 1.5px solid rgba(0, 195, 255, 0.72);
  box-shadow: 0 0 18px rgba(0, 195, 255, 0.45), inset 0 0 22px rgba(0, 195, 255, 0.25);
  pointer-events: none;
  z-index: 2;
  animation: spBorder 2.4s ease-in-out infinite alternate;
}}
@keyframes spBorder {{
  0% {{ opacity: 0.45; box-shadow: 0 0 10px rgba(0,195,255,0.28), inset 0 0 12px rgba(0,195,255,0.16); }}
  100% {{ opacity: 1; box-shadow: 0 0 28px rgba(0,220,255,0.72), inset 0 0 30px rgba(0,195,255,0.42); }}
}}
.splash-glow {{
  position: absolute;
  width: 300px;
  height: 300px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(0,175,255,0.34) 0%, rgba(0,100,255,0.14) 45%, rgba(0,0,0,0) 72%);
  filter: blur(18px);
  z-index: 1;
  pointer-events: none;
  animation: spGlow 2.8s ease-in-out infinite alternate;
}}
@keyframes spGlow {{
  0% {{ transform: scale(0.86); opacity: 0.65; }}
  100% {{ transform: scale(1.22); opacity: 1; }}
}}
.splash-inner {{
  position: relative;
  z-index: 3;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 24px;
}}
.splash-img {{
  width: min(74vw, 290px);
  height: auto;
  mix-blend-mode: screen;
  filter: drop-shadow(0 0 14px rgba(0, 210, 255, 0.85)) drop-shadow(0 0 32px rgba(0, 140, 255, 0.55));
  opacity: 0;
  transform: translateY(14px) scale(0.95);
  animation: spFadeUp 0.9s ease 0.15s forwards, spImgPulse 2.6s ease-in-out 1.05s infinite alternate;
}}
@keyframes spImgPulse {{
  0% {{ transform: translateY(0) scale(1); filter: drop-shadow(0 0 12px rgba(0,210,255,0.72)) drop-shadow(0 0 24px rgba(0,140,255,0.4)); }}
  100% {{ transform: translateY(-2px) scale(1.03); filter: drop-shadow(0 0 20px rgba(80,235,255,1)) drop-shadow(0 0 42px rgba(0,165,255,0.7)); }}
}}
.sp-title {{
  margin-top: 22px;
  font-size: 26px;
  font-weight: 900;
  letter-spacing: 2.5px;
  color: #ffffff;
  text-shadow: 0 0 18px rgba(0,212,255,0.9), 0 0 36px rgba(0,130,255,0.6);
  opacity: 0;
  transform: translateY(12px);
  animation: spFadeUp 0.7s ease 0.55s forwards;
}}
.sp-by {{
  margin-top: 12px;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 1.8px;
  color: #9be7ff;
  text-shadow: 0 0 10px rgba(0,195,255,0.6);
  opacity: 0;
  transform: translateY(10px);
  animation: spFadeUp 0.7s ease 0.95s forwards;
}}
.sp-ig {{
  margin-top: 7px;
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 1.5px;
  color: #60a5fa;
  opacity: 0;
  transform: translateY(10px);
  animation: spFadeUp 0.7s ease 1.3s forwards;
}}
.sp-skip {{
  position: absolute;
  bottom: calc(28px + var(--safe-b));
  z-index: 3;
  font-size: 11px;
  letter-spacing: 1.2px;
  text-transform: uppercase;
  color: rgba(180,220,255,0.52);
  opacity: 0;
  animation: spFadeUp 0.7s ease 1.6s forwards;
}}
@keyframes spFadeUp {{
  to {{ opacity: 1; transform: translateY(0) scale(1); }}
}}

/* ==================== APP SHELL ==================== */
#app {{
  width: 100%;
  max-width: 440px;
  min-height: 100vh;
  margin: 0 auto;
  padding-top: var(--safe-t);
  padding-bottom: calc(24px + var(--safe-b));
  padding-left: var(--safe-l);
  padding-right: var(--safe-r);
  position: relative;
}}

/* Top bar (HOME and INFO only) */
.topbar {{
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 14px 8px;
  position: sticky;
  top: 0;
  z-index: 50;
  background: linear-gradient(180deg, rgba(15,18,26,0.96) 72%, rgba(15,18,26,0));
  backdrop-filter: blur(8px);
}}
.hamb-btn {{
  width: 42px;
  height: 42px;
  min-width: 42px;
  border-radius: 12px;
  border: 1px solid var(--border);
  background: #171d2c;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: var(--text);
  box-shadow: 0 4px 12px rgba(0,0,0,0.28);
}}
.hamb-btn:active {{ transform: scale(0.94); }}
.topbar-title {{
  font-size: 18px;
  font-weight: 800;
  letter-spacing: 0.2px;
  color: #f1f5f9;
}}

/* Left Drawer */
#drawer-wrap {{
  position: fixed;
  inset: 0;
  z-index: 500;
  pointer-events: none;
  visibility: hidden;
}}
#drawer-wrap.open {{
  pointer-events: auto;
  visibility: visible;
}}
.drawer-bg {{
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,0.62);
  opacity: 0;
  transition: opacity 0.24s ease;
}}
#drawer-wrap.open .drawer-bg {{ opacity: 1; }}
.drawer-panel {{
  position: absolute;
  top: 0;
  bottom: 0;
  left: 0;
  width: 250px;
  background: linear-gradient(180deg, #131824 0%, #0d111a 100%);
  border-right: 1px solid var(--border);
  padding: calc(20px + var(--safe-t)) 14px calc(20px + var(--safe-b));
  transform: translateX(-100%);
  transition: transform 0.26s cubic-bezier(0.22,1,0.36,1);
  display: flex;
  flex-direction: column;
  gap: 8px;
  box-shadow: 8px 0 32px rgba(0,0,0,0.55);
}}
#drawer-wrap.open .drawer-panel {{ transform: translateX(0); }}
.drawer-head {{
  padding: 6px 8px 14px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 6px;
  display: flex;
  align-items: center;
  gap: 10px;
}}
.drawer-head img {{
  width: 36px;
  height: 36px;
  border-radius: 10px;
}}
.drawer-brand {{
  font-size: 14px;
  font-weight: 800;
  color: #f8fafc;
}}
.drawer-sub {{
  font-size: 11px;
  color: var(--muted);
}}
.drawer-item {{
  display: flex;
  align-items: center;
  gap: 12px;
  min-height: 46px;
  padding: 0 14px;
  border-radius: 12px;
  border: 1px solid transparent;
  background: transparent;
  font-size: 15px;
  font-weight: 700;
  color: #cbd5e1;
  cursor: pointer;
  text-align: left;
  width: 100%;
}}
.drawer-item.active {{
  background: linear-gradient(90deg, rgba(56,189,248,0.18), rgba(56,189,248,0.06));
  border-color: rgba(56,189,248,0.35);
  color: #7dd3fc;
}}
.drawer-item:active {{ transform: scale(0.98); }}

/* ==================== HOME PAGE ==================== */
.home-view {{ padding: 4px 12px 18px; }}
.home-sub {{
  font-size: 13px;
  color: var(--muted);
  padding: 0 4px 14px;
}}
.pedal-grid {{
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}}
.pcard {{
  border-radius: 18px;
  overflow: hidden;
  border: 1px solid rgba(255,255,255,0.12);
  box-shadow: 0 10px 26px rgba(0,0,0,0.38);
  cursor: pointer;
  display: flex;
  flex-direction: column;
  transition: transform 0.14s ease, box-shadow 0.14s ease;
  text-align: left;
  background: #182032;
}}
.pcard:active {{ transform: scale(0.97); }}
.pcard-art {{
  background: linear-gradient(180deg, #f3efe4 0%, #e4decb 100%);
  padding: 12px 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-bottom: 1px solid rgba(0,0,0,0.1);
}}
.mini-pedal {{
  width: 96px;
  background: linear-gradient(180deg, #ebe6d5, #d5cdb5);
  border-radius: 10px;
  padding: 5px;
  box-shadow: 0 6px 12px rgba(0,0,0,0.24), inset 0 1px 0 rgba(255,255,255,0.7);
  border: 1px solid rgba(0,0,0,0.16);
}}
.mini-panel {{
  background: #111216;
  border-radius: 6px;
  padding: 5px 4px 6px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}}
.mini-led {{
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #ef4444;
  box-shadow: 0 0 6px #ef4444;
}}
.mini-knobs {{
  display: flex;
  gap: 4px;
  justify-content: center;
  width: 100%;
}}
.mini-knob {{
  width: 15px;
  height: 15px;
  border-radius: 50%;
  background: radial-gradient(circle at 35% 30%, #67d3ff, #0a7fd1 70%, #075996);
  border: 2px solid #050608;
  position: relative;
}}
.mini-knob::after {{
  content: "";
  position: absolute;
  width: 2px;
  height: 5px;
  background: #000;
  left: 50%;
  top: 1px;
  transform: translateX(-50%);
  border-radius: 1px;
}}
.mini-mid {{
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  padding: 4px 2px 3px;
}}
.mini-dd {{
  align-self: flex-start;
  font-size: 7px;
  font-weight: 800;
  font-style: italic;
  color: #0369a1;
  line-height: 1;
}}
.mini-model {{
  font-size: 11px;
  font-weight: 900;
  color: #0284c7;
  line-height: 1.1;
  letter-spacing: -0.2px;
}}
.mini-switch {{
  background: linear-gradient(180deg, #27272a, #121215);
  border: 1px solid #52525b;
  border-radius: 4px;
  height: 22px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 7px;
  font-weight: 900;
  letter-spacing: 1px;
  color: #71717a;
}}
.pcard-body {{
  padding: 11px 11px 12px;
  color: #fff;
  display: flex;
  flex-direction: column;
  flex: 1;
  gap: 3px;
}}
.pcard-name {{
  font-size: 22px;
  font-weight: 900;
  font-style: italic;
  letter-spacing: -0.3px;
  line-height: 1.05;
  text-shadow: 0 2px 6px rgba(0,0,0,0.28);
}}
.pcard-type {{
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.7px;
  text-transform: uppercase;
  opacity: 0.88;
}}
.pcard-desc {{
  font-size: 11px;
  line-height: 1.35;
  opacity: 0.92;
  margin-top: 3px;
  flex: 1;
}}
.pcard-chips {{
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
  margin-top: 8px;
}}
.pchip {{
  font-size: 9.5px;
  font-weight: 700;
  padding: 3px 7px;
  border-radius: 999px;
  background: rgba(0,0,0,0.28);
  border: 1px solid rgba(255,255,255,0.22);
  color: #fff;
  white-space: nowrap;
}}

/* ==================== INFO PAGE ==================== */
.info-view {{ padding: 6px 14px 20px; }}
.info-card {{
  background: linear-gradient(160deg, #171e2e 0%, #121723 100%);
  border: 1px solid var(--border);
  border-left: 4px solid var(--accent-blue);
  border-radius: 18px;
  padding: 20px 18px;
  box-shadow: 0 12px 30px rgba(0,0,0,0.4);
}}
.info-text {{
  font-size: 14px;
  line-height: 1.65;
  font-weight: 600;
  color: #e2e8f0;
  letter-spacing: 0.25px;
}}
.info-badge-row {{
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin-top: 16px;
}}
.info-badge {{
  font-size: 11px;
  font-weight: 700;
  padding: 6px 10px;
  border-radius: 999px;
  background: rgba(56,189,248,0.12);
  border: 1px solid rgba(56,189,248,0.28);
  color: #7dd3fc;
}}

/* ==================== PEDAL VIEW ==================== */
.pedal-view {{
  padding: 8px 10px 18px;
  display: flex;
  flex-direction: column;
  gap: 11px;
}}

/* 5-button toolbar */
.toolbar {{
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 6px;
  background: rgba(21,26,38,0.92);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 7px 6px;
  box-shadow: 0 6px 18px rgba(0,0,0,0.32);
}}
.tbtn {{
  background: transparent;
  border: none;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 4px;
  padding: 3px 1px;
  min-height: 52px;
  cursor: pointer;
  border-radius: 10px;
}}
.tbtn:active {{ transform: scale(0.92); }}
.ticon {{
  width: 34px;
  height: 34px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 10px rgba(0,0,0,0.35);
  border: 1px solid rgba(255,255,255,0.22);
}}
.tlabel {{
  font-size: 9.5px;
  font-weight: 700;
  color: #cbd5e1;
  white-space: nowrap;
  letter-spacing: 0.1px;
}}

/* Main BOSS Pedal */
.pedal-body {{
  background: linear-gradient(180deg, #ede7d6 0%, #e4decb 42%, #d6ceb6 100%);
  border-radius: 18px;
  padding: 12px 12px 14px;
  box-shadow:
    0 18px 40px rgba(0,0,0,0.55),
    inset 0 2px 0 rgba(255,255,255,0.85),
    inset 0 -3px 6px rgba(0,0,0,0.18);
  border: 2px solid #c5bca2;
  position: relative;
}}
.pedal-panel {{
  background: linear-gradient(180deg, #16181e 0%, #0e0f13 100%);
  border-radius: 11px;
  padding: 10px 8px 10px;
  box-shadow: inset 0 2px 6px rgba(0,0,0,0.8), 0 1px 0 rgba(255,255,255,0.5);
  border: 1.5px solid #2b2f3a;
}}
.check-row {{
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 10px;
}}
.check-label {{
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 2.2px;
  color: #9ca3af;
  margin-bottom: 5px;
}}
.led {{
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: radial-gradient(circle at 35% 32%, #4c1d1d, #1c0b0b 75%);
  border: 1.5px solid #3f3f46;
  transition: background 0.06s ease, box-shadow 0.06s ease;
}}
.led.on {{
  background: radial-gradient(circle at 35% 32%, #ff9b9b, #ef4444 55%, #b91c1c);
  box-shadow: 0 0 10px #ef4444, 0 0 22px rgba(239,68,68,0.85);
  border-color: #fca5a5;
}}
.led.dim {{
  background: radial-gradient(circle at 35% 32%, #7f1d1d, #2a0a0a 75%);
  box-shadow: 0 0 4px rgba(239,68,68,0.35);
}}

/* Knobs Row */
.knobs-row {{
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 4px;
  align-items: start;
  justify-items: center;
}}
.knob-col {{
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100%;
}}
.knob-title {{
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 0.4px;
  color: #f3f4f6;
  margin-bottom: 7px;
  white-space: nowrap;
}}
.knob-wrap {{
  width: 66px;
  height: 66px;
  display: flex;
  align-items: center;
  justify-content: center;
  touch-action: none;
  cursor: grab;
}}
.knob-wrap:active {{ cursor: grabbing; }}
.knob {{
  width: 62px;
  height: 62px;
  border-radius: 50%;
  background: radial-gradient(circle at 35% 28%, #6ed4ff 0%, #2ab2f5 42%, #0a7fd1 78%, #075996 100%);
  border: 5px solid #050608;
  box-shadow:
    0 5px 10px rgba(0,0,0,0.65),
    inset 0 2px 3px rgba(255,255,255,0.48),
    inset 0 -3px 6px rgba(0,0,0,0.38);
  position: relative;
  transform: rotate(0deg);
  will-change: transform;
}}
.knob::after {{
  content: "";
  position: absolute;
  top: 4px;
  left: 50%;
  transform: translateX(-50%);
  width: 4px;
  height: 20px;
  border-radius: 2px;
  background: #050608;
  box-shadow: 0 0 1px rgba(255,255,255,0.3);
}}
.knob-val {{
  margin-top: 6px;
  font-size: 10.5px;
  font-weight: 700;
  color: #9ca3af;
  text-align: center;
  min-height: 15px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 100%;
}}
.panel-foot {{
  margin-top: 9px;
  text-align: center;
  font-size: 9.5px;
  font-weight: 800;
  letter-spacing: 1.5px;
  color: #7d8594;
}}

/* Branding middle area */
.pedal-brand {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  padding: 12px 6px 10px;
}}
.brand-dd {{
  font-size: 21px;
  font-weight: 900;
  font-style: italic;
  color: #0369a1;
  letter-spacing: -0.4px;
}}
.brand-model {{
  font-size: 28px;
  font-weight: 900;
  color: #0284c7;
  letter-spacing: -0.8px;
}}

/* Footswitch */
.footswitch {{
  width: 100%;
  height: 76px;
  border-radius: 11px;
  background: linear-gradient(180deg, #2b2d31 0%, #1a1b1f 48%, #131417 100%);
  border: 3px solid #6b7268;
  box-shadow:
    inset 0 2px 3px rgba(255,255,255,0.14),
    inset 0 -4px 10px rgba(0,0,0,0.72),
    0 5px 12px rgba(0,0,0,0.38);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: transform 0.08s ease;
}}
.footswitch:active {{
  transform: translateY(2px) scale(0.992);
}}
.boss-logo {{
  font-size: 31px;
  font-weight: 900;
  letter-spacing: 4px;
  color: #14161a;
  text-shadow: 0 1px 0 rgba(255,255,255,0.18), 0 -1px 0 rgba(0,0,0,0.85);
  font-style: normal;
}}
.footswitch.active {{
  border-color: #4ade80;
  box-shadow:
    inset 0 2px 3px rgba(255,255,255,0.14),
    inset 0 -4px 10px rgba(0,0,0,0.72),
    0 0 14px rgba(34,197,94,0.28),
    0 5px 12px rgba(0,0,0,0.38);
}}

/* Readout & Pedal Control Row */
.readout-pill {{
  background: #141a27;
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 9px 14px;
  text-align: center;
  font-size: 13px;
  font-weight: 700;
  color: #cbd5e1;
  box-shadow: 0 4px 12px rgba(0,0,0,0.28);
}}
.ro-ms {{ color: #38bdf8; font-weight: 800; }}
.ro-bpm {{ color: #fb923c; font-weight: 800; }}

.pctrl-row {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
}}
.pbtn {{
  min-height: 44px;
  border-radius: 12px;
  border: 1px solid var(--border);
  font-size: 12.5px;
  font-weight: 800;
  letter-spacing: 0.4px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 0 10px;
  transition: transform 0.1s ease, filter 0.15s ease;
}}
.pbtn:active {{ transform: scale(0.96); }}
.pbtn-tap {{
  background: linear-gradient(180deg, #1d4ed8, #1e40af);
  border-color: rgba(96,165,250,0.4);
  color: #fff;
}}
.pbtn-tap:disabled {{
  background: #272c38;
  border-color: rgba(255,255,255,0.08);
  color: #64748b;
  cursor: not-allowed;
}}
.pbtn-fx.on {{
  background: linear-gradient(180deg, #22c55e, #15803d);
  border-color: rgba(134,239,172,0.45);
  color: #fff;
  box-shadow: 0 0 16px rgba(34,197,94,0.3);
}}
.pbtn-fx.off {{
  background: #2d3340;
  border-color: rgba(255,255,255,0.1);
  color: #94a3b8;
}}
.pbtn-pp {{
  width: 100%;
  background: #1a2030;
  border-color: rgba(255,255,255,0.12);
  color: #cbd5e1;
}}
.pbtn-pp.on {{
  background: linear-gradient(90deg, #a855f7, #ec4899);
  border-color: rgba(244,114,182,0.55);
  color: #fff;
  box-shadow: 0 0 20px rgba(236,72,153,0.42);
}}
.pbtn-hold {{
  width: 100%;
  background: linear-gradient(90deg, #0ea5e9, #2563eb);
  border-color: rgba(125,211,252,0.45);
  color: #fff;
}}
.pbtn-hold.active {{
  background: linear-gradient(90deg, #ef4444, #dc2626);
  border-color: rgba(252,165,165,0.55);
  box-shadow: 0 0 18px rgba(239,68,68,0.45);
}}

/* ==================== RECORDING STUDIO ==================== */
.studio-card {{
  background: linear-gradient(180deg, #171d2c 0%, #121723 100%);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 13px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  box-shadow: 0 10px 28px rgba(0,0,0,0.36);
}}
.studio-row2 {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
}}
.sbtn {{
  min-height: 44px;
  border-radius: 12px;
  border: none;
  font-size: 13px;
  font-weight: 800;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  color: #fff;
  padding: 0 10px;
  box-shadow: 0 5px 14px rgba(0,0,0,0.28);
}}
.sbtn:active {{ transform: scale(0.96); }}
.sbtn-file {{ background: linear-gradient(135deg, #2563eb, #06b6d4); }}
.sbtn-rec {{ background: linear-gradient(135deg, #ef4444, #f97316); }}
.sbtn-rec.recording {{
  background: linear-gradient(135deg, #dc2626, #b91c1c);
  animation: recPulse 1s infinite alternate;
}}
@keyframes recPulse {{
  0% {{ box-shadow: 0 0 6px rgba(239,68,68,0.4); }}
  100% {{ box-shadow: 0 0 22px rgba(239,68,68,0.95); }}
}}
.sbtn-live {{
  width: 100%;
  min-height: 46px;
  background: linear-gradient(135deg, #16a34a, #22c55e);
  flex-direction: column;
  gap: 1px;
  padding: 6px 12px;
}}
.sbtn-live.on {{
  background: linear-gradient(135deg, #dc2626, #ef4444);
  box-shadow: 0 0 18px rgba(239,68,68,0.45);
}}
.live-sub {{
  font-size: 10.5px;
  font-weight: 600;
  opacity: 0.92;
}}
.live-hint {{
  font-size: 10.5px;
  color: var(--muted);
  text-align: center;
  line-height: 1.35;
  margin-top: -3px;
}}
.file-bar {{
  background: #0d121d;
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 10px;
  padding: 8px 11px;
  font-size: 12px;
  font-weight: 600;
  color: #cbd5e1;
  display: flex;
  align-items: center;
  gap: 8px;
  overflow: hidden;
}}
.file-bar span {{
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}
.play-dl-row {{
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 8px;
  align-items: stretch;
}}
.player-box {{
  background: #0d111a;
  border: 1px solid rgba(255,255,255,0.09);
  border-radius: 12px;
  padding: 7px 8px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
  min-width: 0;
}}
.player-lbl {{
  font-size: 10px;
  font-weight: 700;
  color: var(--muted);
  letter-spacing: 0.4px;
  text-transform: uppercase;
}}
.player-box audio {{
  width: 100%;
  height: 36px;
  display: block;
}}
.sbtn-dl {{
  background: linear-gradient(135deg, #9333ea, #ec4899);
  flex-direction: column;
  text-align: center;
  line-height: 1.25;
  font-size: 12px;
  padding: 8px;
}}
.sbtn-dl:disabled {{ opacity: 0.6; cursor: wait; }}
.echo-badge {{
  align-self: flex-start;
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 10.5px;
  font-weight: 800;
  color: #fecaca;
  background: rgba(239,68,68,0.2);
  border: 1px solid rgba(239,68,68,0.45);
  border-radius: 999px;
  padding: 3px 10px;
}}
.studio-status {{
  font-size: 11.5px;
  line-height: 1.4;
  color: #93c5fd;
  min-height: 16px;
  word-break: break-word;
}}
.studio-status.err {{ color: #fca5a5; }}
.studio-status.ok {{ color: #86efac; }}
.dl-fallback {{
  display: inline-block;
  margin-top: 4px;
  color: #f472b6;
  font-weight: 800;
  font-size: 12px;
  text-decoration: underline;
  cursor: pointer;
}}

/* ==================== MODALS ==================== */
.mod {{
  position: fixed;
  inset: 0;
  z-index: 800;
  background: rgba(5,8,15,0.78);
  backdrop-filter: blur(5px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: calc(14px + var(--safe-t)) 12px calc(14px + var(--safe-b));
}}
.mbox {{
  width: 100%;
  max-width: 360px;
  max-height: 90vh;
  background: linear-gradient(180deg, #161c2b 0%, #101521 100%);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 18px;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  box-shadow: 0 22px 60px rgba(0,0,0,0.68);
}}
.mhead {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 13px 15px;
  border-bottom: 1px solid var(--border);
  background: rgba(255,255,255,0.02);
}}
.mtitle {{
  display: flex;
  align-items: center;
  gap: 9px;
  font-size: 16px;
  font-weight: 800;
  color: #f8fafc;
}}
.mclose {{
  width: 36px;
  height: 36px;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: #1d2436;
  color: #cbd5e1;
  font-size: 18px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}}
.mbody {{
  padding: 13px;
  overflow-y: auto;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.mfoot {{
  padding: 11px 13px;
  border-top: 1px solid var(--border);
  display: flex;
  gap: 8px;
  background: rgba(0,0,0,0.22);
}}
.mbtn {{
  flex: 1;
  min-height: 42px;
  border-radius: 11px;
  border: 1px solid var(--border);
  background: #1e2536;
  font-size: 13px;
  font-weight: 800;
  cursor: pointer;
  color: #e2e8f0;
  padding: 0 10px;
}}
.mbtn-pri {{
  background: linear-gradient(135deg, #2563eb, #0ea5e9);
  border-color: rgba(125,211,252,0.4);
  color: #fff;
}}
.mbtn-danger {{
  background: rgba(239,68,68,0.16);
  border-color: rgba(239,68,68,0.36);
  color: #fca5a5;
}}

/* Toggle Switch */
.tgl {{
  position: relative;
  width: 54px;
  height: 30px;
  min-width: 54px;
  border-radius: 999px;
  background: #334155;
  border: none;
  cursor: pointer;
  transition: background 0.18s ease, box-shadow 0.18s ease;
  padding: 0;
}}
.tgl::after {{
  content: "";
  position: absolute;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: #fff;
  top: 3px;
  left: 3px;
  transition: transform 0.18s ease;
  box-shadow: 0 2px 5px rgba(0,0,0,0.35);
}}
.tgl.on {{
  background: #22c55e;
  box-shadow: 0 0 12px rgba(34,197,94,0.45);
}}
.tgl.on::after {{ transform: translateX(24px); }}
.tgl.preset.on {{
  background: linear-gradient(90deg, #f97316, #ef4444);
  box-shadow: 0 0 12px rgba(249,115,22,0.55);
}}

/* Effect tiles */
.fx-tile {{
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 10px 11px;
  border-radius: 14px;
  border: 1px solid rgba(255,255,255,0.09);
  border-left: 4px solid #38bdf8;
  cursor: pointer;
  text-align: left;
  width: 100%;
  color: #fff;
}}
.fx-tile:active {{ transform: scale(0.985); }}
.fx-logo {{
  width: 52px;
  height: 52px;
  min-width: 52px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(255,255,255,0.2);
  box-shadow: 0 4px 12px rgba(0,0,0,0.35);
}}
.fx-info {{ flex: 1; min-width: 0; }}
.fx-name {{ font-size: 13.5px; font-weight: 800; color: #f8fafc; }}
.fx-desc {{ font-size: 11px; color: #94a3b8; margin-top: 2px; line-height: 1.3; }}
.fx-badge {{
  font-size: 10px;
  font-weight: 800;
  padding: 4px 8px;
  border-radius: 999px;
  background: #273043;
  color: #94a3b8;
  min-width: 38px;
  text-align: center;
}}
.fx-badge.on {{
  background: rgba(34,197,94,0.22);
  color: #4ade80;
  border: 1px solid rgba(34,197,94,0.45);
}}

/* Sliders inside modals */
.ctrl-row {{
  display: flex;
  flex-direction: column;
  gap: 5px;
  padding: 6px 0;
}}
.ctrl-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}}
.ctrl-lbl {{
  font-size: 12.5px;
  font-weight: 700;
  color: #e2e8f0;
  display: flex;
  align-items: center;
  gap: 8px;
}}
.ctrl-val {{
  font-size: 12px;
  font-weight: 800;
  color: #38bdf8;
  background: #0a0e17;
  border: 1px solid rgba(255,255,255,0.1);
  padding: 2px 8px;
  border-radius: 6px;
  min-width: 58px;
  text-align: center;
}}
input[type="range"] {{
  -webkit-appearance: none;
  appearance: none;
  width: 100%;
  height: 6px;
  border-radius: 999px;
  background: #2a3347;
  outline: none;
}}
input[type="range"]::-webkit-slider-thumb {{
  -webkit-appearance: none;
  width: 22px;
  height: 22px;
  border-radius: 50%;
  background: linear-gradient(180deg, #7dd3fc, #0284c7);
  border: 2px solid #fff;
  box-shadow: 0 2px 6px rgba(0,0,0,0.45);
  cursor: pointer;
}}

/* Vertical Graphic EQ */
.geq-wrap {{
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 4px;
  background: #0b101b;
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 10px 6px;
}}
.geq-col {{
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
}}
.geq-v {{
  font-size: 9.5px;
  font-weight: 800;
  color: #f472b6;
  min-height: 14px;
}}
.geq-slider-box {{
  height: 128px;
  display: flex;
  align-items: center;
  justify-content: center;
}}
.geq-slider-box input[type="range"] {{
  width: 118px;
  transform: rotate(-90deg);
}}
.geq-f {{
  font-size: 9.5px;
  font-weight: 700;
  color: #94a3b8;
}}

/* Segmented pills / small toggle buttons */
.seg-row {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
}}
.seg-row3 {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 6px;
}}
.seg-btn {{
  min-height: 38px;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: #1a2234;
  color: #94a3b8;
  font-size: 11.5px;
  font-weight: 800;
  cursor: pointer;
  padding: 4px 6px;
}}
.seg-btn.on {{
  background: linear-gradient(135deg, #0284c7, #2563eb);
  border-color: rgba(125,211,252,0.5);
  color: #fff;
}}
.mini-mode-btn {{
  font-size: 10.5px;
  font-weight: 800;
  padding: 3px 9px;
  border-radius: 6px;
  border: 1px solid rgba(56,189,248,0.45);
  background: #0ea5e9;
  color: #fff;
  cursor: pointer;
}}

/* Preset Search & List */
.search-box {{
  position: relative;
  display: flex;
  align-items: center;
}}
.search-box input {{
  width: 100%;
  height: 40px;
  border-radius: 11px;
  border: 1px solid var(--border);
  background: #0c111c;
  padding: 0 36px 0 12px;
  font-size: 13px;
  outline: none;
}}
.search-clear {{
  position: absolute;
  right: 4px;
  width: 32px;
  height: 32px;
  border: none;
  background: transparent;
  color: #94a3b8;
  font-size: 16px;
  cursor: pointer;
}}
.preset-row {{
  display: flex;
  align-items: center;
  gap: 9px;
  padding: 8px 10px;
  border-radius: 12px;
  background: #141a29;
  border: 1px solid rgba(255,255,255,0.08);
  border-left: 4px solid #a855f7;
  cursor: pointer;
}}
.preset-num {{
  font-size: 11px;
  font-weight: 900;
  color: #c084fc;
  background: rgba(168,85,247,0.16);
  border-radius: 7px;
  padding: 4px 6px;
}}
.preset-meta {{ flex: 1; min-width: 0; }}
.preset-name {{
  font-size: 12.5px;
  font-weight: 800;
  color: #f8fafc;
  line-height: 1.25;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}}
.preset-vals {{
  font-size: 10px;
  color: #94a3b8;
  margin-top: 2px;
}}
.empty-msg {{
  text-align: center;
  padding: 26px 12px;
  font-size: 13px;
  color: var(--muted);
  background: #0d121d;
  border-radius: 12px;
  border: 1px dashed rgba(255,255,255,0.12);
}}

/* Auto Echo Card */
.ae-grid {{
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 7px;
}}
.ae-stat {{
  background: #0b101b;
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 8px 10px;
  text-align: center;
}}
.ae-stat-k {{ font-size: 10px; color: var(--muted); font-weight: 700; }}
.ae-stat-v {{ font-size: 15px; color: #38bdf8; font-weight: 900; margin-top: 2px; }}
.ae-bullets {{
  font-size: 12px;
  color: #cbd5e1;
  line-height: 1.5;
  padding-left: 18px;
}}

/* Settings cards */
.set-card {{
  background: #121725;
  border: 1px solid var(--border);
  border-left: 4px solid #22c55e;
  border-radius: 14px;
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.set-card.gold {{ border-left-color: #eab308; }}
.set-title {{
  font-size: 12px;
  font-weight: 900;
  letter-spacing: 0.8px;
  color: #f8fafc;
}}
.lat-top {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
}}
.lat-num {{
  font-size: 28px;
  font-weight: 900;
  color: #fff;
}}
.lat-tag {{
  font-size: 11px;
  font-weight: 800;
  padding: 4px 9px;
  border-radius: 999px;
  background: #273043;
  color: #cbd5e1;
}}
.lat-bar {{
  position: relative;
  height: 10px;
  border-radius: 999px;
  background: linear-gradient(90deg, #22c55e 0%, #eab308 50%, #ef4444 100%);
  overflow: visible;
}}
.lat-marker {{
  position: absolute;
  top: -3px;
  width: 4px;
  height: 16px;
  border-radius: 2px;
  background: #fff;
  box-shadow: 0 0 6px #000;
  transform: translateX(-50%);
  left: 0%;
  transition: left 0.3s ease;
}}
.lat-ticks {{
  display: flex;
  justify-content: space-between;
  font-size: 9.5px;
  color: var(--muted);
  margin-top: -5px;
}}
.mode-card {{
  border-radius: 11px;
  border: 1px solid var(--border);
  background: #1a2133;
  padding: 9px 10px;
  cursor: pointer;
  text-align: left;
  display: flex;
  flex-direction: column;
  gap: 2px;
}}
.mode-card.on {{
  border-color: #22c55e;
  background: rgba(34,197,94,0.14);
}}
.mode-card b {{ font-size: 12px; color: #f8fafc; }}
.mode-card span {{ font-size: 10px; color: #94a3b8; }}
.sw-row {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  padding: 5px 0;
  border-top: 1px solid rgba(255,255,255,0.06);
}}
.sw-txt b {{ font-size: 12px; color: #e2e8f0; display: block; }}
.sw-txt span {{ font-size: 10px; color: #94a3b8; display: block; line-height: 1.3; }}

.spin {{
  animation: spRotate 0.9s linear infinite;
}}
@keyframes spRotate {{
  from {{ transform: rotate(0deg); }}
  to {{ transform: rotate(360deg); }}
}}

/* Toast */
#toast {{
  position: fixed;
  bottom: calc(20px + var(--safe-b));
  left: 50%;
  transform: translateX(-50%) translateY(20px);
  background: linear-gradient(135deg, #16a34a, #22c55e);
  color: #fff;
  font-size: 12.5px;
  font-weight: 800;
  padding: 9px 18px;
  border-radius: 999px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.45);
  z-index: 9999;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.22s ease, transform 0.22s ease;
  white-space: nowrap;
  max-width: 90vw;
  overflow: hidden;
  text-overflow: ellipsis;
}}
#toast.show {{
  opacity: 1;
  transform: translateX(-50%) translateY(0);
}}

.fx-head-switch {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 11px;
  background: #0d121d;
  border: 1px solid var(--border);
  border-radius: 12px;
}}
.fx-head-switch b {{ font-size: 13px; color: #f8fafc; }}
</style>
</head>
<body>

<!-- ==================== 1) SPLASH SCREEN ==================== -->
<div id="splash" onclick="skipSplash()">
  <canvas id="splash-canvas"></canvas>
  <div class="splash-glow"></div>
  <div class="splash-border"></div>
  <div class="splash-inner">
    <img class="splash-img" src="data:image/png;base64,{splash_b64}" alt="Arabic Calligraphy">
    <div class="sp-title">DD-3T ANDROID</div>
    <div class="sp-by">BY = FARHAN RAZA QADRI</div>
    <div class="sp-ig">INSTAGRAM ID = SAGE_RASOOL</div>
  </div>
  <div class="sp-skip">Tap anywhere to skip</div>
</div>

<!-- ==================== LEFT DRAWER ==================== -->
<div id="drawer-wrap">
  <div class="drawer-bg" onclick="toggleDrawer(false)"></div>
  <aside class="drawer-panel">
    <div class="drawer-head">
      <img src="data:image/png;base64,{icon_b64}" alt="App Icon">
      <div>
        <div class="drawer-brand">BOSS DD Series</div>
        <div class="drawer-sub">Digital Delay Studio</div>
      </div>
    </div>
    <button class="drawer-item active" id="nav-home" onclick="goView('home');toggleDrawer(false)">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 10v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V10"/></svg>
      Home
    </button>
    <button class="drawer-item" id="nav-info" onclick="goView('info');toggleDrawer(false)">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
      Info
    </button>
  </aside>
</div>

<!-- ==================== MAIN APP ==================== -->
<div id="app">
  <!-- Top bar (shown on HOME and INFO only) -->
  <header class="topbar" id="topbar">
    <button class="hamb-btn" onclick="toggleDrawer(true)" aria-label="Open menu">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16"/><path d="M4 12h16"/><path d="M4 17h16"/></svg>
    </button>
    <div class="topbar-title" id="topbar-title">BOSS Digital Delay</div>
  </header>

  <!-- HOME VIEW -->
  <section id="view-home" class="home-view">
    <p class="home-sub">Choose a pedal and tap to play</p>
    <div class="pedal-grid" id="pedal-grid"></div>
  </section>

  <!-- INFO VIEW -->
  <section id="view-info" class="info-view hidden">
    <div class="info-card">
      <p class="info-text">THIS DD-3T APP HAS BEEN MADE BY FARHAN RAZA QADRI, WHOSE INSTAGRAM IDs ARE @SAGE_RASOOL AND @FARHAN_RAZA_QADRI_31317. MORE UPDATES WILL COME TO THIS APP, AND IN THE UPDATES YOU WILL GET TO SEE MORE DD PEDALS. ACTION WILL BE TAKEN AGAINST ANYONE WHO SHARES THIS APP FURTHER. IF ANYONE WANTS THE APP, SEND THEM TO FARHAN RAZA QADRI'S NUMBER AND HE WILL GIVE IT TO THEM.</p>
      <div class="info-badge-row">
        <span class="info-badge">@SAGE_RASOOL</span>
        <span class="info-badge">@FARHAN_RAZA_QADRI_31317</span>
      </div>
    </div>
  </section>

  <!-- PEDAL VIEW -->
  <section id="view-pedal" class="pedal-view hidden">
    <!-- 5-button toolbar -->
    <nav class="toolbar" aria-label="Pedal toolbar">
      <button class="tbtn" onclick="goHomeFromPedal()">
        <div class="ticon" style="background:linear-gradient(135deg,#2563eb,#0ea5e9)">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 10v10h14V10"/></svg>
        </div>
        <span class="tlabel">Home</span>
      </button>
      <button class="tbtn" onclick="openSettings()">
        <div class="ticon" style="background:linear-gradient(135deg,#0d9488,#14b8a6)">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.604.852.997 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
        </div>
        <span class="tlabel">Settings</span>
      </button>
      <button class="tbtn" onclick="openEffects()">
        <div class="ticon" style="background:linear-gradient(135deg,#f97316,#ef4444)">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M4 21v-7"/><path d="M4 10V3"/><path d="M12 21v-9"/><path d="M12 8V3"/><path d="M20 21v-5"/><path d="M20 12V3"/><path d="M1 14h6"/><path d="M9 8h6"/><path d="M17 16h6"/></svg>
        </div>
        <span class="tlabel">Effects</span>
      </button>
      <button class="tbtn" onclick="openPresets()">
        <div class="ticon" style="background:linear-gradient(135deg,#7c3aed,#a855f7)">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/><path d="M12 7l.9 1.8 2 .3-1.45 1.4.35 2L12 11.5l-1.8 1 .35-2L9.1 9.1l2-.3z"/></svg>
        </div>
        <span class="tlabel">Presets</span>
      </button>
      <button class="tbtn" onclick="openAutoEcho()">
        <div class="ticon" style="background:linear-gradient(135deg,#06b6d4,#8b5cf6)">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3z"/><path d="M19 3l.8 2.2L22 6l-2.2.8L19 9l-.8-2.2L16 6l2.2-.8L19 3z"/></svg>
        </div>
        <span class="tlabel">Auto Echo</span>
      </button>
    </nav>

    <!-- Pedal Body -->
    <div class="pedal-body">
      <div class="pedal-panel">
        <div class="check-row">
          <div class="check-label">CHECK</div>
          <div class="led" id="check-led"></div>
        </div>
        <div class="knobs-row">
          <div class="knob-col">
            <div class="knob-title">E.LEVEL</div>
            <div class="knob-wrap" id="kw-elevel"><div class="knob" id="k-elevel"></div></div>
            <div class="knob-val" id="v-elevel">50%</div>
          </div>
          <div class="knob-col">
            <div class="knob-title">F.BACK</div>
            <div class="knob-wrap" id="kw-fback"><div class="knob" id="k-fback"></div></div>
            <div class="knob-val" id="v-fback">40%</div>
          </div>
          <div class="knob-col">
            <div class="knob-title">D.TIME</div>
            <div class="knob-wrap" id="kw-dtime"><div class="knob" id="k-dtime"></div></div>
            <div class="knob-val" id="v-dtime">113 ms</div>
          </div>
          <div class="knob-col">
            <div class="knob-title">MODE</div>
            <div class="knob-wrap" id="kw-mode" onclick="cycleMode()"><div class="knob" id="k-mode"></div></div>
            <div class="knob-val" id="v-mode">200 ms</div>
          </div>
        </div>
        <div class="panel-foot" id="panel-foot">SET TEMPO: HOLD</div>
      </div>

      <div class="pedal-brand">
        <div class="brand-dd">Digital Delay</div>
        <div class="brand-model" id="pedal-model-label">DD-3T</div>
      </div>

      <button class="footswitch active" id="footswitch" onclick="toggleEffect()" aria-label="Toggle effect bypass">
        <span class="boss-logo">BOSS</span>
      </button>
    </div>

    <!-- Readout Pill -->
    <div class="readout-pill" id="readout-pill">
      Delay: <span class="ro-ms" id="ro-ms">112.5 ms</span> (<span class="ro-bpm" id="ro-bpm">533 BPM</span>)
    </div>

    <!-- Tap Tempo & Effect ON/BYPASS -->
    <div class="pctrl-row">
      <button class="pbtn pbtn-tap" id="btn-tap" onclick="handleTapTempo()">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>
        TAP TEMPO
      </button>
      <button class="pbtn pbtn-fx on" id="btn-fx" onclick="toggleEffect()">
        EFFECT: ON
      </button>
    </div>

    <!-- Ping Pong -->
    <button class="pbtn pbtn-pp" id="btn-pp" onclick="togglePingPong()">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 16l-4-4 4-4"/><path d="M17 8l4 4-4 4"/><path d="M3 12h18"/></svg>
      <span id="pp-label">PING PONG: OFF</span>
    </button>

    <!-- Hold / Loop button (shown only on HOLD / SHORT LOOP / LOOP modes) -->
    <button class="pbtn pbtn-hold hidden" id="btn-hold" onclick="toggleHoldLoop()">
      HOLD / LOOP
    </button>

    <!-- Recording Studio Card -->
    <div class="studio-card">
      <input type="file" id="file-input" accept="audio/*,video/*" class="hidden" onchange="onFilePicked(this)">
      <div class="studio-row2">
        <button class="sbtn sbtn-file" onclick="document.getElementById('file-input').click()">
          <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>
          Choose File
        </button>
        <button class="sbtn sbtn-rec" id="btn-rec" onclick="toggleRecord()">
          <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2.5" fill="#fff"/></svg>
          <span id="rec-label">Record</span>
        </button>
      </div>

      <button class="sbtn sbtn-live" id="btn-live" onclick="toggleLive()">
        <span style="display:flex;align-items:center;gap:6px">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/></svg>
          <span id="live-title">LIVE</span>
        </span>
        <span class="live-sub" id="live-sub">mic → earphone with echo</span>
      </button>
      <div class="live-hint">Live uses the phone mic and plays through your earphone. Wear earphones (wired gives the lowest delay).</div>

      <div class="file-bar">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>
        <span id="file-name">No file selected yet</span>
      </div>

      <div class="play-dl-row">
        <div class="player-box">
          <div class="player-lbl">Now playing</div>
          <audio id="audio-el" controls loop playsinline></audio>
        </div>
        <button class="sbtn sbtn-dl" id="btn-dl" onclick="downloadEchoRecording()">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
          <span id="dl-label">Download echo recording</span>
        </button>
      </div>

      <div class="echo-badge hidden" id="echo-badge">
        <span style="width:7px;height:7px;border-radius:50%;background:#ef4444;display:inline-block"></span>
        Echo applied to this recording
      </div>

      <div class="studio-status" id="studio-status"></div>
      <div id="dl-fallback-wrap" class="hidden"></div>
    </div>
  </section>
</div>

<!-- ==================== MODAL HOST ==================== -->
<div class="mod hidden" id="modal-root" onclick="if(event.target===this) closeModal()">
  <div class="mbox" id="modal-box"></div>
</div>

<!-- ==================== TOAST ==================== -->
<div id="toast"></div>

<script>
// =========================================================================
// 1. CONSTANTS, PEDALS, AND DEFAULT STATE
// =========================================================================
const PEDALS = [
  {{
    id:'DD-3', name:'DD-3', tap:false, color:'#ef4444', c2:'#991b1b',
    desc:'Classic digital delay. 12.5 ms to 800 ms with Hold.',
    modes:[
      {{name:'50 ms', min:0.0125, max:0.05, type:'std'}},
      {{name:'200 ms', min:0.025, max:0.2, type:'std'}},
      {{name:'800 ms', min:0.05, max:0.8, type:'std'}},
      {{name:'HOLD', min:0.05, max:0.8, type:'hold'}}
    ]
  }},
  {{
    id:'DD-3T', name:'DD-3T', tap:true, color:'#3b82f6', c2:'#1d4ed8',
    desc:'DD-3 with Tap Tempo and Short Loop.',
    modes:[
      {{name:'S 50ms', min:0.0125, max:0.05, type:'std'}},
      {{name:'M 200ms', min:0.025, max:0.2, type:'std'}},
      {{name:'L 800ms', min:0.05, max:0.8, type:'std'}},
      {{name:'SHORT LOOP', min:0.05, max:0.8, type:'hold'}}
    ]
  }},
  {{
    id:'DD-5', name:'DD-5', tap:true, color:'#22c55e', c2:'#15803d',
    desc:'Longer delay up to 2 s, Tap Tempo and Hold.',
    modes:[
      {{name:'50 ms', min:0.0125, max:0.05, type:'std'}},
      {{name:'200 ms', min:0.025, max:0.2, type:'std'}},
      {{name:'800 ms', min:0.05, max:0.8, type:'std'}},
      {{name:'2000 ms', min:0.1, max:2.0, type:'std'}},
      {{name:'HOLD', min:0.1, max:2.0, type:'hold'}}
    ]
  }},
  {{
    id:'DD-6', name:'DD-6', tap:true, color:'#a855f7', c2:'#7e22ce',
    desc:'Up to 5.2 s. Reverse, Warp and Hold.',
    modes:[
      {{name:'50 ms', min:0.0125, max:0.05, type:'std'}},
      {{name:'200 ms', min:0.025, max:0.2, type:'std'}},
      {{name:'800 ms', min:0.05, max:0.8, type:'std'}},
      {{name:'5200 ms', min:0.2, max:5.2, type:'std'}},
      {{name:'REVERSE', min:0.1, max:1.6, type:'reverse'}},
      {{name:'WARP', min:0.05, max:2.0, type:'warp'}},
      {{name:'HOLD', min:0.1, max:5.2, type:'hold'}}
    ]
  }},
  {{
    id:'DD-7', name:'DD-7', tap:true, color:'#f97316', c2:'#c2410c',
    desc:'Up to 6.4 s. Analog, Modulate, Reverse and Hold.',
    modes:[
      {{name:'50 ms', min:0.0125, max:0.05, type:'std'}},
      {{name:'200 ms', min:0.025, max:0.2, type:'std'}},
      {{name:'800 ms', min:0.05, max:0.8, type:'std'}},
      {{name:'3200 ms', min:0.1, max:3.2, type:'std'}},
      {{name:'ANALOG', min:0.05, max:0.8, type:'analog'}},
      {{name:'MOD', min:0.05, max:0.8, type:'mod'}},
      {{name:'REVERSE', min:0.1, max:1.6, type:'reverse'}},
      {{name:'HOLD', min:0.1, max:6.4, type:'hold'}}
    ]
  }},
  {{
    id:'DD-8', name:'DD-8', tap:true, color:'#14b8a6', c2:'#0f766e',
    desc:'11 modes: Standard, Analog, Tape, Warm, Reverse and more.',
    modes:[
      {{name:'STANDARD', min:0.0125, max:3.2, type:'std'}},
      {{name:'ANALOG', min:0.0125, max:0.8, type:'analog'}},
      {{name:'TAPE', min:0.0125, max:1.5, type:'tape'}},
      {{name:'WARM', min:0.0125, max:1.5, type:'warm'}},
      {{name:'REVERSE', min:0.1, max:1.6, type:'reverse'}},
      {{name:'+RV', min:0.05, max:1.5, type:'rv'}},
      {{name:'SHIMMER', min:0.05, max:1.5, type:'shimmer'}},
      {{name:'MOD', min:0.0125, max:1.5, type:'mod'}},
      {{name:'LOOP', min:0.1, max:6.4, type:'hold'}},
      {{name:'WARP', min:0.05, max:2.0, type:'warp'}},
      {{name:'GLT', min:0.05, max:1.5, type:'glt'}}
    ]
  }}
];

// Presets list starts EMPTY (format: {{ped:'DD-3', n:'NAME', e:0.50, f:0.35, ms:740, m:'800 ms'}})
const PRESETS = [];

const BEAT_STEPS = [
  {{ label:'1/16T', sec: (60/120)/4 * (2/3) }},
  {{ label:'1/16',  sec: (60/120)/4 }},
  {{ label:'1/16.', sec: (60/120)/4 * 1.5 }},
  {{ label:'1/8T',  sec: (60/120)/2 * (2/3) }},
  {{ label:'1/8',   sec: (60/120)/2 }},
  {{ label:'1/8.',  sec: (60/120)/2 * 1.5 }},
  {{ label:'1/4T',  sec: (60/120) * (2/3) }},
  {{ label:'1/4',   sec: (60/120) }},
  {{ label:'1/2',   sec: (60/120) * 2 }}
];

const GEQ_FREQS = [100, 200, 400, 800, 1600, 3200, 6400];
const GEQ_LABELS = ['100','200','400','800','1.6k','3.2k','6.4k'];

function makeDefaultFx() {{
  return {{
    gate:   {{ on:false, attack:5, release:150, threshold:-39.6 }},
    comp:   {{ on:false, threshold:-24, ratio:4, attack:10, release:150, knee:10, makeup:0 }},
    ba2a:   {{ on:false, peakRed:45, gain:35, mode:'COMPRESS' }},
    digi:   {{ on:false, threshold:-20, ratio:6, attack:5, release:120, gain:0, mix:100 }},
    eq3m:   {{ on:false, low:0, mid:0, high:0, sweep:1000 }},
    geq:    {{ on:false, bands:[0,0,0,0,0,0,0], level:0 }},
    fecho:  {{ on:false, mix:30, timeMode:'BEAT', beatIdx:4, timeMs:250, feedback:38, cutoff:2400 }},
    ddelay: {{ on:false, timeMs:380, feedback:38, hp:120, lp:6500, dry:100, wet:32, vol:0, spread:65 }},
    reverb: {{ on:false, mix:28, tone:55, size:48 }}
  }};
}}

function makeDefaultSettings() {{
  return {{
    advMode: false,
    latencyMode: 'fastest', // 'fastest' | 'balanced' | 'stable'
    sampleRate: 0, // 0=Auto, 48000, 44100
    echoOffsetMs: 0,
    cleanVoice: true,
    phoneFilters: false,
    monoInput: true,
    volumeDb: 0,
    micBoostDb: 0,
    outBoostDb: 0,
    lastLatencyMs: null
  }};
}}

const state = {{
  view: 'home',
  pedal: PEDALS[1], // default DD-3T
  elevel: 0.5,
  fback: 0.4,
  dtime: 0.5,
  modeIdx: 1,
  fxOn: true,
  pingPong: false,
  holdLatched: false,
  fx: makeDefaultFx(),
  settings: makeDefaultSettings(),
  activePresetIdx: -1,
  presetBackup: null,
  autoEchoUndo: null,
  autoEchoResult: null,
  fileObj: null,
  fileName: '',
  fileUrl: null,
  decodedBuffer: null,
  tapTimes: [],
  recording: false,
  liveOn: false
}};

const FX_META = [
  {{ key:'gate',   name:'NOISE GATE',          color:'#22c55e', desc:'Cuts background hiss between words with smooth hold.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M3 12h4l2-5 3 10 2-5h7"/><line x1="2" y1="16" x2="22" y2="16" stroke-dasharray="2 2"/></svg>' }},
  {{ key:'comp',   name:'COMPRESSOR',          color:'#a855f7', desc:'Evens out vocal loudness cleanly for smooth repeats.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12c2-6 4-6 6 0s4 6 6 0"/><path d="M12 2v4m-2-2l2 2 2-2"/><path d="M12 22v-4m-2 2l2-2 2 2"/></svg>' }},
  {{ key:'ba2a',   name:'TECLAB BA-2A',        color:'#06b6d4', desc:'Warm optical-style compressor & limiter with tube glow.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M4 17a8 8 0 0 1 16 0"/><line x1="12" y1="17" x2="16" y2="11"/><circle cx="12" cy="17" r="1.5" fill="#fff"/></svg>' }},
  {{ key:'digi',   name:'DIGI COMPRESSOR',     color:'#ef4444', desc:'Fast hard-knee digital compressor with parallel mix.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="2 16 6 16 6 8 10 8 10 14 14 14 14 10 18 10 18 12 22 12"/></svg>' }},
  {{ key:'eq3m',   name:'EQ3-M EQUALIZER',     color:'#f59e0b', desc:'Low, Mid (with sweep) and High 3-band vocal shaping.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M4 20V4m8 16V4m8 16V4"/><circle cx="4" cy="14" r="2.2" fill="#f59e0b"/><circle cx="12" cy="9" r="2.2" fill="#f59e0b"/><circle cx="20" cy="13" r="2.2" fill="#f59e0b"/></svg>' }},
  {{ key:'geq',    name:'GRAPHIC EQ EQUALIZER',color:'#ec4899', desc:'7-band graphic EQ from 100 Hz to 6.4 kHz + level.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M4 20v-8m3.2 8V9m3.2 11v-6m3.2 6V6m3.2 14v-9m3.2 9v-5"/></svg>' }},
  {{ key:'fecho',  name:'FILTER ECHO + DELAY', color:'#3b82f6', desc:'Beat-synced or ms delay with resonant darkening filter.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><circle cx="9" cy="12" r="5"/><circle cx="14" cy="12" r="4" opacity="0.65"/><circle cx="18" cy="12" r="2.5" opacity="0.4"/></svg>' }},
  {{ key:'ddelay', name:'D-DELAY + DELAY',     color:'#84cc16', desc:'Dual dotted (0.75x) + normal stereo delay with spread.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M4 15V7l4 4m8 2V7l4 4"/><line x1="3" y1="19" x2="21" y2="19"/></svg>' }},
  {{ key:'reverb', name:'STUDIO REVERB',       color:'#6366f1', desc:'Lush stereo room ambience with tone and size controls.', icon:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M8 10a3 3 0 0 1 0 4m4-6a6 6 0 0 1 0 8m4-10a9 9 0 0 1 0 12" opacity="0.8"/></svg>' }}
];

// =========================================================================
// 2. HELPERS
// =========================================================================
const dbToLin = db => Math.pow(10, db / 20);
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const clone = o => JSON.parse(JSON.stringify(o));

function currentMode() {{
  return state.pedal.modes[state.modeIdx] || state.pedal.modes[0];
}}
function getDelaySec() {{
  const m = currentMode();
  return m.min * Math.pow(m.max / m.min, clamp(state.dtime, 0, 1));
}}
function secToDTime(sec, m) {{
  m = m || currentMode();
  const c = clamp(sec, m.min, m.max);
  return clamp(Math.log(c / m.min) / Math.log(m.max / m.min), 0, 1);
}}
function fmtDelay(sec) {{
  return sec >= 1 ? sec.toFixed(2) + ' s' : Math.round(sec * 1000) + ' ms';
}}
function fmtDelayPrecise(sec) {{
  if (sec >= 1) return sec.toFixed(2) + ' s';
  return (sec * 1000).toFixed(1) + ' ms';
}}

let toastTimer = null;
function showToast(msg) {{
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 2400);
}}

function setStatus(msg, cls='') {{
  const el = document.getElementById('studio-status');
  el.textContent = msg;
  el.className = 'studio-status ' + cls;
}}

// Soft clipper curve (input pre-scaled by 0.4 so |u| up to 2.5 maps cleanly)
function makeSoftClipCurve() {{
  const n = 4096;
  const c = new Float32Array(n);
  for (let i = 0; i < n; i++) {{
    const x = (i / (n - 1)) * 2 - 1;
    const u = x / 0.4; // -2.5..+2.5
    const a = Math.abs(u);
    if (a <= 0.8) c[i] = u;
    else c[i] = Math.sign(u) * (0.8 + 0.2 * Math.tanh((a - 0.8) / 0.2));
  }}
  return c;
}}

// Unity small-signal tanh saturator curve (input pre-scaled by 0.5)
function makeTanhCurve() {{
  const n = 2048;
  const c = new Float32Array(n);
  for (let i = 0; i < n; i++) {{
    const x = (i / (n - 1)) * 2 - 1;
    c[i] = Math.tanh(x * 2.0);
  }}
  return c;
}}

const SOFT_CLIP_CURVE = makeSoftClipCurve();
const TANH_CURVE = makeTanhCurve();

// Generate stereo impulse response for reverb (low-cut 150Hz)
function generateImpulse(ctx, decaySec, brighter=false) {{
  const sr = ctx.sampleRate;
  const len = Math.max(128, Math.floor(sr * clamp(decaySec, 0.25, 6.0)));
  const buf = ctx.createBuffer(2, len, sr);
  const rc = 1 / (2 * Math.PI * (brighter ? 450 : 150));
  const alpha = rc / (rc + 1 / sr);
  for (let ch = 0; ch < 2; ch++) {{
    const d = buf.getChannelData(ch);
    let prevX = 0, prevY = 0;
    for (let i = 0; i < len; i++) {{
      const t = i / len;
      const env = Math.pow(1 - t, brighter ? 1.85 : 2.55) * (i < 48 ? i / 48 : 1);
      const raw = (Math.random() * 2 - 1) * env;
      // 1-pole high-pass at ~150Hz
      const hp = alpha * (prevY + raw - prevX);
      prevX = raw;
      prevY = hp;
      d[i] = hp * 0.55;
    }}
  }}
  return buf;
}}

// Build an offline Noise Gate processed buffer (deterministic, zero crackle)
function applyNoiseGateOffline(inBuf, cfg) {{
  if (!cfg.on) return inBuf;
  const sr = inBuf.sampleRate;
  const nCh = inBuf.numberOfChannels;
  const len = inBuf.length;
  const out = new AudioBuffer({{ length: len, numberOfChannels: nCh, sampleRate: sr }});
  const attCoef = Math.exp(-1 / (sr * Math.max(0.001, cfg.attack / 1000)));
  const relCoef = Math.exp(-1 / (sr * Math.max(0.005, cfg.release / 1000)));
  const openTh = dbToLin(cfg.threshold);
  const closeTh = dbToLin(cfg.threshold - 6);
  const holdSamples = Math.floor(sr * 0.06);
  let env = 0, gain = 1, isOpen = false, hold = 0;

  const ins = [];
  const outs = [];
  for (let ch = 0; ch < nCh; ch++) {{ ins.push(inBuf.getChannelData(ch)); outs.push(out.getChannelData(ch)); }}

  for (let i = 0; i < len; i++) {{
    let peak = 0;
    for (let ch = 0; ch < nCh; ch++) {{
      const s = Math.abs(ins[ch][i]);
      if (s > peak) peak = s;
    }}
    env = peak > env ? env * 0.99 + peak * 0.01 : env * 0.9992 + peak * 0.0008;
    if (!isOpen) {{
      if (env >= openTh) {{ isOpen = true; hold = holdSamples; }}
    }} else {{
      if (env >= closeTh) hold = holdSamples;
      else if (hold > 0) hold--;
      else isOpen = false;
    }}
    const target = isOpen ? 1 : 0;
    const c = target > gain ? attCoef : relCoef;
    gain = c * gain + (1 - c) * target;
    for (let ch = 0; ch < nCh; ch++) outs[ch][i] = ins[ch][i] * gain;
  }}
  return out;
}}

// Build an offline chunk-by-chunk reversed wet buffer (5 ms fades at edges)
function buildReverseWetBuffer(dryBuf, delaySec, feedback, wetLevel) {{
  const sr = dryBuf.sampleRate;
  const nCh = dryBuf.numberOfChannels;
  const len = dryBuf.length;
  const chunkLen = Math.max(64, Math.floor(delaySec * sr));
  const fadeLen = Math.min(Math.floor(chunkLen / 4), Math.floor(0.005 * sr));
  const wetBuf = new AudioBuffer({{ length: len, numberOfChannels: nCh, sampleRate: sr }});
  const fb = clamp(feedback * 0.72, 0, 0.78);

  for (let ch = 0; ch < nCh; ch++) {{
    const src = dryBuf.getChannelData(ch);
    const dst = wetBuf.getChannelData(ch);
    const temp = new Float32Array(len);
    for (let start = 0; start < len; start += chunkLen) {{
      const end = Math.min(len, start + chunkLen);
      const sz = end - start;
      const outStart = start + chunkLen;
      if (outStart >= len) break;
      for (let i = 0; i < sz && outStart + i < len; i++) {{
        let f = 1;
        if (fadeLen > 0) {{
          if (i < fadeLen) f = i / fadeLen;
          else if (i > sz - fadeLen) f = (sz - i) / fadeLen;
        }}
        const val = src[end - 1 - i] * f;
        temp[outStart + i] += val;
      }}
    }}
    // Simple feedback echo tail on reversed chunks
    for (let i = chunkLen; i < len; i++) {{
      temp[i] = Math.tanh((temp[i] + temp[i - chunkLen] * fb) * 0.95);
    }}
    for (let i = 0; i < len; i++) dst[i] = temp[i] * wetLevel;
  }}
  return wetBuf;
}}

// =========================================================================
// 3. UNIFIED AUDIO ENGINE GRAPH BUILDER (File / Live / Offline)
// =========================================================================
function buildEffectGraph(ctx, opts) {{
  // opts: {{ isLive, isOffline, forceOutputLimiter }}
  const isLive = !!opts.isLive;
  const isOffline = !!opts.isOffline;
  const input = ctx.createGain();
  const nodes = {{ input, ctx, isLive, isOffline }};

  // Optional live mic chain
  let cursor = input;
  if (isLive) {{
    nodes.micBoost = ctx.createGain();
    nodes.micBoost.gain.value = dbToLin(state.settings.micBoostDb);
    nodes.liveHp = ctx.createBiquadFilter();
    nodes.liveHp.type = 'highpass';
    nodes.liveHp.frequency.value = 100;
    cursor.connect(nodes.micBoost);
    nodes.micBoost.connect(nodes.liveHp);
    cursor = nodes.liveHp;
  }}

  // Helper for parallel click-free bypass
  function makeBypass() {{
    const inN = ctx.createGain();
    const outN = ctx.createGain();
    const dryG = ctx.createGain();
    const wetG = ctx.createGain();
    inN.connect(dryG);
    dryG.connect(outN);
    wetG.connect(outN);
    return {{ inN, outN, dryG, wetG }};
  }}

  // --- 1. NOISE GATE ---
  nodes.gate = makeBypass();
  if (!isOffline) {{
    const bufSize = isLive ? 512 : 2048;
    const sp = ctx.createScriptProcessor(bufSize, 2, 2);
    sp._env = 0; sp._gain = 1; sp._open = false; sp._hold = 0;
    sp.onaudioprocess = ev => {{
      const cfg = state.fx.gate;
      const inL = ev.inputBuffer.getChannelData(0);
      const inR = ev.inputBuffer.numberOfChannels > 1 ? ev.inputBuffer.getChannelData(1) : inL;
      const outL = ev.outputBuffer.getChannelData(0);
      const outR = ev.outputBuffer.getChannelData(1);
      if (!cfg.on) {{
        outL.set(inL); outR.set(inR);
        return;
      }}
      const sr = ctx.sampleRate;
      const attC = Math.exp(-1 / (sr * Math.max(0.001, cfg.attack / 1000)));
      const relC = Math.exp(-1 / (sr * Math.max(0.005, cfg.release / 1000)));
      const openTh = dbToLin(cfg.threshold);
      const closeTh = dbToLin(cfg.threshold - 6);
      const holdS = Math.floor(sr * 0.06);
      let env = sp._env, g = sp._gain, open = sp._open, hold = sp._hold;
      for (let i = 0; i < inL.length; i++) {{
        const peak = Math.max(Math.abs(inL[i]), Math.abs(inR[i]));
        env = peak > env ? env * 0.99 + peak * 0.01 : env * 0.9992 + peak * 0.0008;
        if (!open) {{
          if (env >= openTh) {{ open = true; hold = holdS; }}
        }} else {{
          if (env >= closeTh) hold = holdS;
          else if (hold > 0) hold--;
          else open = false;
        }}
        const tgt = open ? 1 : 0;
        const c = tgt > g ? attC : relC;
        g = c * g + (1 - c) * tgt;
        outL[i] = inL[i] * g;
        outR[i] = inR[i] * g;
      }}
      sp._env = env; sp._gain = g; sp._open = open; sp._hold = hold;
    }};
    nodes.gate.proc = sp;
    nodes.gate.inN.connect(sp);
    sp.connect(nodes.gate.wetG);
  }} else {{
    // Offline gate is pre-applied directly on the AudioBuffer
    nodes.gate.inN.connect(nodes.gate.wetG);
  }}
  cursor.connect(nodes.gate.inN);
  cursor = nodes.gate.outN;

  // --- 2. COMPRESSOR ---
  nodes.comp = makeBypass();
  nodes.comp.node = ctx.createDynamicsCompressor();
  nodes.comp.makeup = ctx.createGain();
  nodes.comp.inN.connect(nodes.comp.node);
  nodes.comp.node.connect(nodes.comp.makeup);
  nodes.comp.makeup.connect(nodes.comp.wetG);
  cursor.connect(nodes.comp.inN);
  cursor = nodes.comp.outN;

  // --- 3. TECLAB BA-2A ---
  nodes.ba2a = makeBypass();
  nodes.ba2a.node = ctx.createDynamicsCompressor();
  nodes.ba2a.pre = ctx.createGain();
  nodes.ba2a.pre.gain.value = 0.5;
  nodes.ba2a.warm = ctx.createWaveShaper();
  nodes.ba2a.warm.curve = TANH_CURVE;
  nodes.ba2a.makeup = ctx.createGain();
  nodes.ba2a.inN.connect(nodes.ba2a.node);
  nodes.ba2a.node.connect(nodes.ba2a.pre);
  nodes.ba2a.pre.connect(nodes.ba2a.warm);
  nodes.ba2a.warm.connect(nodes.ba2a.makeup);
  nodes.ba2a.makeup.connect(nodes.ba2a.wetG);
  cursor.connect(nodes.ba2a.inN);
  cursor = nodes.ba2a.outN;

  // --- 4. DIGI COMPRESSOR ---
  nodes.digi = makeBypass();
  nodes.digi.node = ctx.createDynamicsCompressor();
  nodes.digi.makeup = ctx.createGain();
  nodes.digi.mixDry = ctx.createGain();
  nodes.digi.mixWet = ctx.createGain();
  nodes.digi.inN.connect(nodes.digi.mixDry);
  nodes.digi.mixDry.connect(nodes.digi.wetG);
  nodes.digi.inN.connect(nodes.digi.node);
  nodes.digi.node.connect(nodes.digi.makeup);
  nodes.digi.makeup.connect(nodes.digi.mixWet);
  nodes.digi.mixWet.connect(nodes.digi.wetG);
  cursor.connect(nodes.digi.inN);
  cursor = nodes.digi.outN;

  // --- 5. EQ3-M ---
  nodes.eq3m = makeBypass();
  nodes.eq3m.low = ctx.createBiquadFilter();
  nodes.eq3m.low.type = 'lowshelf';
  nodes.eq3m.low.frequency.value = 120;
  nodes.eq3m.mid = ctx.createBiquadFilter();
  nodes.eq3m.mid.type = 'peaking';
  nodes.eq3m.mid.Q.value = 0.9;
  nodes.eq3m.high = ctx.createBiquadFilter();
  nodes.eq3m.high.type = 'highshelf';
  nodes.eq3m.high.frequency.value = 6000;
  nodes.eq3m.inN.connect(nodes.eq3m.low);
  nodes.eq3m.low.connect(nodes.eq3m.mid);
  nodes.eq3m.mid.connect(nodes.eq3m.high);
  nodes.eq3m.high.connect(nodes.eq3m.wetG);
  cursor.connect(nodes.eq3m.inN);
  cursor = nodes.eq3m.outN;

  // --- 6. GRAPHIC EQ (7 bands + level) ---
  nodes.geq = makeBypass();
  nodes.geq.bands = GEQ_FREQS.map(f => {{
    const biq = ctx.createBiquadFilter();
    biq.type = 'peaking';
    biq.frequency.value = f;
    biq.Q.value = 1.4;
    return biq;
  }});
  nodes.geq.level = ctx.createGain();
  let gCur = nodes.geq.inN;
  nodes.geq.bands.forEach(b => {{ gCur.connect(b); gCur = b; }});
  gCur.connect(nodes.geq.level);
  nodes.geq.level.connect(nodes.geq.wetG);
  cursor.connect(nodes.geq.inN);
  cursor = nodes.geq.outN;

  // --- 7. FILTER ECHO + DELAY ---
  nodes.fecho = makeBypass();
  nodes.fecho.delay = ctx.createDelay(2.0);
  nodes.fecho.lp = ctx.createBiquadFilter();
  nodes.fecho.lp.type = 'lowpass';
  nodes.fecho.lp.Q.value = 2.0;
  nodes.fecho.fb = ctx.createGain();
  nodes.fecho.satPre = ctx.createGain();
  nodes.fecho.satPre.gain.value = 0.5;
  nodes.fecho.sat = ctx.createWaveShaper();
  nodes.fecho.sat.curve = TANH_CURVE;
  nodes.fecho.mixDry = ctx.createGain();
  nodes.fecho.mixWet = ctx.createGain();
  nodes.fecho.inN.connect(nodes.fecho.mixDry);
  nodes.fecho.mixDry.connect(nodes.fecho.wetG);
  nodes.fecho.inN.connect(nodes.fecho.delay);
  nodes.fecho.delay.connect(nodes.fecho.lp);
  nodes.fecho.lp.connect(nodes.fecho.mixWet);
  nodes.fecho.mixWet.connect(nodes.fecho.wetG);
  nodes.fecho.lp.connect(nodes.fecho.satPre);
  nodes.fecho.satPre.connect(nodes.fecho.sat);
  nodes.fecho.sat.connect(nodes.fecho.fb);
  nodes.fecho.fb.connect(nodes.fecho.delay);
  cursor.connect(nodes.fecho.inN);
  cursor = nodes.fecho.outN;

  // --- 8. D-DELAY + DELAY ---
  nodes.ddelay = makeBypass();
  nodes.ddelay.hp = ctx.createBiquadFilter();
  nodes.ddelay.hp.type = 'highpass';
  nodes.ddelay.lp = ctx.createBiquadFilter();
  nodes.ddelay.lp.type = 'lowpass';
  nodes.ddelay.dNorm = ctx.createDelay(2.5);
  nodes.ddelay.dDot = ctx.createDelay(2.5);
  nodes.ddelay.fbN = ctx.createGain();
  nodes.ddelay.fbD = ctx.createGain();
  nodes.ddelay.panN = ctx.createStereoPanner();
  nodes.ddelay.panD = ctx.createStereoPanner();
  nodes.ddelay.dryG2 = ctx.createGain();
  nodes.ddelay.wetG2 = ctx.createGain();
  nodes.ddelay.volG = ctx.createGain();

  nodes.ddelay.inN.connect(nodes.ddelay.dryG2);
  nodes.ddelay.dryG2.connect(nodes.ddelay.volG);
  nodes.ddelay.inN.connect(nodes.ddelay.hp);
  nodes.ddelay.hp.connect(nodes.ddelay.lp);
  // normal delay
  nodes.ddelay.lp.connect(nodes.ddelay.dNorm);
  nodes.ddelay.dNorm.connect(nodes.ddelay.fbN);
  nodes.ddelay.fbN.connect(nodes.ddelay.dNorm);
  nodes.ddelay.dNorm.connect(nodes.ddelay.panN);
  nodes.ddelay.panN.connect(nodes.ddelay.wetG2);
  // dotted delay (0.75x)
  nodes.ddelay.lp.connect(nodes.ddelay.dDot);
  nodes.ddelay.dDot.connect(nodes.ddelay.fbD);
  nodes.ddelay.fbD.connect(nodes.ddelay.dDot);
  nodes.ddelay.dDot.connect(nodes.ddelay.panD);
  nodes.ddelay.panD.connect(nodes.ddelay.wetG2);

  nodes.ddelay.wetG2.connect(nodes.ddelay.volG);
  nodes.ddelay.volG.connect(nodes.ddelay.wetG);
  cursor.connect(nodes.ddelay.inN);
  cursor = nodes.ddelay.outN;

  // --- 9. STUDIO REVERB (convolver connected only when ON) ---
  nodes.reverb = makeBypass();
  nodes.reverb.preDelay = ctx.createDelay(0.1);
  nodes.reverb.tone = ctx.createBiquadFilter();
  nodes.reverb.tone.type = 'lowpass';
  nodes.reverb.mixDry = ctx.createGain();
  nodes.reverb.mixWet = ctx.createGain();
  nodes.reverb.convolver = null;
  nodes.reverb.lastSize = -1;
  nodes.reverb.connected = false;
  nodes.reverb.inN.connect(nodes.reverb.mixDry);
  nodes.reverb.mixDry.connect(nodes.reverb.wetG);
  nodes.reverb.inN.connect(nodes.reverb.preDelay);
  nodes.reverb.tone.connect(nodes.reverb.mixWet);
  nodes.reverb.mixWet.connect(nodes.reverb.wetG);
  cursor.connect(nodes.reverb.inN);
  cursor = nodes.reverb.outN;

  // --- 10. PEDAL DELAY ---
  const pedalOut = ctx.createGain();
  nodes.pedalDry = ctx.createGain();
  nodes.pedalDry.gain.value = 1.0;
  cursor.connect(nodes.pedalDry);
  nodes.pedalDry.connect(pedalOut);

  // Input gate for Hold/Loop freeze
  nodes.holdGate = ctx.createGain();
  nodes.holdGate.gain.value = 1.0;
  cursor.connect(nodes.holdGate);

  // Normal pedal delay path
  nodes.pDelay = ctx.createDelay(6.5);
  nodes.pLp = ctx.createBiquadFilter();
  nodes.pLp.type = 'lowpass';
  nodes.pLp.frequency.value = 4500;
  nodes.pSatPre = ctx.createGain();
  nodes.pSatPre.gain.value = 0.5;
  nodes.pSat = ctx.createWaveShaper();
  nodes.pSat.curve = TANH_CURVE;
  nodes.pFb = ctx.createGain();
  nodes.pWet = ctx.createGain();

  // Modulation LFO (TAPE, MOD, GLT, WARP)
  nodes.pLfo = ctx.createOscillator();
  nodes.pLfo.type = 'sine';
  nodes.pLfo.frequency.value = 0.6;
  nodes.pLfoGain = ctx.createGain();
  nodes.pLfoGain.gain.value = 0;
  nodes.pLfo.connect(nodes.pLfoGain);
  nodes.pLfoGain.connect(nodes.pDelay.delayTime);
  nodes.pLfo.start();

  // Pedal reverb tail (+RV / SHIMMER)
  nodes.pRevConv = ctx.createConvolver();
  nodes.pRevConv.buffer = generateImpulse(ctx, 2.6, false);
  nodes.pRevShimConv = ctx.createConvolver();
  nodes.pRevShimConv.buffer = generateImpulse(ctx, 3.4, true);
  nodes.pRevHp = ctx.createBiquadFilter();
  nodes.pRevHp.type = 'highpass';
  nodes.pRevHp.frequency.value = 1200;
  nodes.pRevGain = ctx.createGain();
  nodes.pRevGain.gain.value = 0;
  nodes.pRevShimGain = ctx.createGain();
  nodes.pRevShimGain.gain.value = 0;

  nodes.holdGate.connect(nodes.pDelay);
  nodes.pDelay.connect(nodes.pLp);
  nodes.pLp.connect(nodes.pSatPre);
  nodes.pSatPre.connect(nodes.pSat);
  nodes.pSat.connect(nodes.pFb);
  nodes.pFb.connect(nodes.pDelay);
  nodes.pLp.connect(nodes.pWet);
  nodes.pWet.connect(pedalOut);

  // Connect +RV and SHIMMER tails off delay lp output
  nodes.pLp.connect(nodes.pRevConv);
  nodes.pRevConv.connect(nodes.pRevGain);
  nodes.pRevGain.connect(nodes.pWet);
  nodes.pLp.connect(nodes.pRevHp);
  nodes.pRevHp.connect(nodes.pRevShimConv);
  nodes.pRevShimConv.connect(nodes.pRevShimGain);
  nodes.pRevShimGain.connect(nodes.pWet);

  // Ping Pong path (hard L, R, L, R alternating cross-feedback)
  nodes.ppMono = ctx.createGain();
  nodes.ppMono.channelCount = 1;
  nodes.ppMono.channelCountMode = 'explicit';
  nodes.ppDelayL = ctx.createDelay(6.5);
  nodes.ppDelayR = ctx.createDelay(6.5);
  nodes.ppLpL = ctx.createBiquadFilter();
  nodes.ppLpL.type = 'lowpass';
  nodes.ppLpL.frequency.value = 4500;
  nodes.ppLpR = ctx.createBiquadFilter();
  nodes.ppLpR.type = 'lowpass';
  nodes.ppLpR.frequency.value = 4500;
  nodes.ppSatPreL = ctx.createGain(); nodes.ppSatPreL.gain.value = 0.5;
  nodes.ppSatPreR = ctx.createGain(); nodes.ppSatPreR.gain.value = 0.5;
  nodes.ppSatL = ctx.createWaveShaper(); nodes.ppSatL.curve = TANH_CURVE;
  nodes.ppSatR = ctx.createWaveShaper(); nodes.ppSatR.curve = TANH_CURVE;
  nodes.ppFbLR = ctx.createGain();
  nodes.ppFbRL = ctx.createGain();
  nodes.ppMerger = ctx.createChannelMerger(2);
  nodes.ppWet = ctx.createGain();

  nodes.holdGate.connect(nodes.ppMono);
  nodes.ppMono.connect(nodes.ppDelayL);
  nodes.ppDelayL.connect(nodes.ppLpL);
  nodes.ppLpL.connect(nodes.ppSatPreL);
  nodes.ppSatPreL.connect(nodes.ppSatL);
  nodes.ppSatL.connect(nodes.ppMerger, 0, 0);
  nodes.ppSatL.connect(nodes.ppFbLR);
  nodes.ppFbLR.connect(nodes.ppDelayR);
  nodes.ppDelayR.connect(nodes.ppLpR);
  nodes.ppLpR.connect(nodes.ppSatPreR);
  nodes.ppSatPreR.connect(nodes.ppSatR);
  nodes.ppSatR.connect(nodes.ppMerger, 0, 1);
  nodes.ppSatR.connect(nodes.ppFbRL);
  nodes.ppFbRL.connect(nodes.ppDelayL);
  nodes.ppMerger.connect(nodes.ppWet);
  nodes.ppWet.connect(pedalOut);

  // Reverse ring-buffer node (connected ONLY while REVERSE is selected live)
  nodes.revConnected = false;
  nodes.revWet = ctx.createGain();
  nodes.revWet.gain.value = 0;
  nodes.revWet.connect(pedalOut);
  if (!isOffline) {{
    nodes.revProc = null;
    nodes.revSource = cursor;
  }}

  // --- 11. MASTER OUTPUT ---
  nodes.mVol = ctx.createGain();
  nodes.mHead = ctx.createGain();
  nodes.mHead.gain.value = 0.8;
  nodes.mBoost = ctx.createGain();
  nodes.mLimiter = ctx.createDynamicsCompressor();
  nodes.mLimiter.threshold.value = -3;
  nodes.mLimiter.knee.value = 2;
  nodes.mLimiter.ratio.value = 20;
  nodes.mLimiter.attack.value = 0.002;
  nodes.mLimiter.release.value = 0.15;
  nodes.mClipPre = ctx.createGain();
  nodes.mClipPre.gain.value = 0.4;
  nodes.mClip = ctx.createWaveShaper();
  nodes.mClip.curve = SOFT_CLIP_CURVE;
  nodes.mClip.oversample = isOffline ? '2x' : 'none';
  nodes.output = ctx.createGain();

  // Parallel limiter bypass for LIVE low-latency mode when outBoost == 0
  nodes.mLimDry = ctx.createGain();
  nodes.mLimWet = ctx.createGain();

  pedalOut.connect(nodes.mVol);
  nodes.mVol.connect(nodes.mHead);
  nodes.mHead.connect(nodes.mBoost);
  nodes.mBoost.connect(nodes.mLimDry);
  nodes.mLimDry.connect(nodes.mClipPre);
  nodes.mBoost.connect(nodes.mLimiter);
  nodes.mLimiter.connect(nodes.mLimWet);
  nodes.mLimWet.connect(nodes.mClipPre);
  nodes.mClipPre.connect(nodes.mClip);
  nodes.mClip.connect(nodes.output);

  applyParamsToGraph(nodes, !!opts.instant);
  return nodes;
}}

function ensureLiveReverseProc(nodes) {{
  if (nodes.revProc || nodes.isOffline) return;
  const ctx = nodes.ctx;
  const sr = ctx.sampleRate;
  const maxBuf = Math.floor(sr * 2.0);
  const ringL = new Float32Array(maxBuf);
  const ringR = new Float32Array(maxBuf);
  let wr = 0, playIdx = 0, chunkSnap = 1;
  const proc = ctx.createScriptProcessor(nodes.isLive ? 512 : 2048, 2, 2);
  proc.onaudioprocess = ev => {{
    const inL = ev.inputBuffer.getChannelData(0);
    const inR = ev.inputBuffer.numberOfChannels > 1 ? ev.inputBuffer.getChannelData(1) : inL;
    const outL = ev.outputBuffer.getChannelData(0);
    const outR = ev.outputBuffer.getChannelData(1);
    const dSec = getDelaySec();
    const cLen = clamp(Math.floor(dSec * sr), 128, maxBuf - 1);
    const fade = Math.min(Math.floor(cLen / 4), Math.floor(0.005 * sr));
    for (let i = 0; i < inL.length; i++) {{
      ringL[wr] = inL[i];
      ringR[wr] = inR[i];
      if (playIdx >= cLen) {{ playIdx = 0; chunkSnap = wr; }}
      const rd = (chunkSnap - playIdx + maxBuf) % maxBuf;
      let f = 1;
      if (fade > 0) {{
        if (playIdx < fade) f = playIdx / fade;
        else if (playIdx > cLen - fade) f = (cLen - playIdx) / fade;
      }}
      outL[i] = ringL[rd] * f;
      outR[i] = ringR[rd] * f;
      wr = (wr + 1) % maxBuf;
      playIdx++;
    }}
  }};
  nodes.revProc = proc;
}}

function applyParamsToGraph(nodes, instant=false) {{
  if (!nodes) return;
  const ctx = nodes.ctx;
  const now = ctx.currentTime;
  const tau = instant ? 0.0001 : 0.035;
  const setP = (param, val) => {{
    if (instant) {{
      param.cancelScheduledValues(now);
      param.setValueAtTime(val, now);
    }} else {{
      param.setTargetAtTime(val, now, tau);
    }}
  }};
  const setBypass = (bp, on) => {{
    setP(bp.dryG.gain, on ? 0 : 1);
    setP(bp.wetG.gain, on ? 1 : 0);
  }};

  const fx = state.fx;
  // 1. Noise gate
  setBypass(nodes.gate, !nodes.isOffline && fx.gate.on);

  // 2. Compressor
  setBypass(nodes.comp, fx.comp.on);
  setP(nodes.comp.node.threshold, fx.comp.threshold);
  setP(nodes.comp.node.ratio, fx.comp.ratio);
  setP(nodes.comp.node.attack, fx.comp.attack / 1000);
  setP(nodes.comp.node.release, fx.comp.release / 1000);
  setP(nodes.comp.node.knee, fx.comp.knee);
  setP(nodes.comp.makeup.gain, dbToLin(fx.comp.makeup));

  // 3. BA-2A
  setBypass(nodes.ba2a, fx.ba2a.on);
  const isLim = fx.ba2a.mode === 'LIMIT';
  setP(nodes.ba2a.node.threshold, -(fx.ba2a.peakRed / 100) * 42);
  setP(nodes.ba2a.node.ratio, isLim ? 20 : 3.5);
  setP(nodes.ba2a.node.attack, isLim ? 0.004 : 0.012);
  setP(nodes.ba2a.node.release, isLim ? 0.15 : 0.25);
  setP(nodes.ba2a.node.knee, 24);
  setP(nodes.ba2a.makeup.gain, dbToLin((fx.ba2a.gain / 100) * 20));

  // 4. Digi Comp
  setBypass(nodes.digi, fx.digi.on);
  setP(nodes.digi.node.threshold, fx.digi.threshold);
  setP(nodes.digi.node.ratio, fx.digi.ratio);
  setP(nodes.digi.node.attack, fx.digi.attack / 1000);
  setP(nodes.digi.node.release, fx.digi.release / 1000);
  setP(nodes.digi.node.knee, 0);
  setP(nodes.digi.makeup.gain, dbToLin(fx.digi.gain));
  const dMix = clamp(fx.digi.mix / 100, 0, 1);
  setP(nodes.digi.mixDry.gain, 1 - dMix);
  setP(nodes.digi.mixWet.gain, dMix);

  // 5. EQ3-M
  setBypass(nodes.eq3m, fx.eq3m.on);
  setP(nodes.eq3m.low.gain, fx.eq3m.low);
  setP(nodes.eq3m.mid.gain, fx.eq3m.mid);
  setP(nodes.eq3m.mid.frequency, fx.eq3m.sweep);
  setP(nodes.eq3m.high.gain, fx.eq3m.high);

  // 6. Graphic EQ
  setBypass(nodes.geq, fx.geq.on);
  nodes.geq.bands.forEach((b, i) => setP(b.gain, fx.geq.bands[i] || 0));
  setP(nodes.geq.level.gain, dbToLin(fx.geq.level));

  // 7. Filter Echo
  setBypass(nodes.fecho, fx.fecho.on);
  const feSec = fx.fecho.timeMode === 'BEAT'
    ? BEAT_STEPS[clamp(fx.fecho.beatIdx, 0, BEAT_STEPS.length - 1)].sec
    : clamp(fx.fecho.timeMs / 1000, 0.02, 1.5);
  setP(nodes.fecho.delay.delayTime, feSec);
  setP(nodes.fecho.lp.frequency, fx.fecho.cutoff);
  setP(nodes.fecho.fb.gain, clamp(fx.fecho.feedback / 100, 0, 0.92));
  const feMix = clamp(fx.fecho.mix / 100, 0, 1);
  setP(nodes.fecho.mixDry.gain, 1 - feMix * 0.5);
  setP(nodes.fecho.mixWet.gain, feMix);

  // 8. D-Delay + Delay
  setBypass(nodes.ddelay, fx.ddelay.on);
  const ddSec = clamp(fx.ddelay.timeMs / 1000, 0.02, 2.0);
  setP(nodes.ddelay.dNorm.delayTime, ddSec);
  setP(nodes.ddelay.dDot.delayTime, ddSec * 0.75);
  const ddFb = clamp(fx.ddelay.feedback / 100, 0, 0.9);
  setP(nodes.ddelay.fbN.gain, ddFb);
  setP(nodes.ddelay.fbD.gain, ddFb * 0.92);
  setP(nodes.ddelay.hp.frequency, fx.ddelay.hp);
  setP(nodes.ddelay.lp.frequency, fx.ddelay.lp);
  const spVal = clamp(fx.ddelay.spread / 100, 0, 1);
  setP(nodes.ddelay.panN.pan, -spVal);
  setP(nodes.ddelay.panD.pan, spVal);
  setP(nodes.ddelay.dryG2.gain, fx.ddelay.dry / 100);
  setP(nodes.ddelay.wetG2.gain, fx.ddelay.wet / 100);
  setP(nodes.ddelay.volG.gain, dbToLin(fx.ddelay.vol));

  // 9. Studio Reverb (connected ONLY when ON)
  setBypass(nodes.reverb, fx.reverb.on);
  if (fx.reverb.on) {{
    const sz = fx.reverb.size / 100;
    const preDelayS = 0.005 + sz * 0.035;
    const decayS = 0.4 + sz * 4.6;
    const toneHz = 1000 * Math.pow(16, fx.reverb.tone / 100);
    setP(nodes.reverb.preDelay.delayTime, preDelayS);
    setP(nodes.reverb.tone.frequency, toneHz);
    if (!nodes.reverb.convolver || Math.abs(nodes.reverb.lastSize - fx.reverb.size) > 4) {{
      if (nodes.reverb.convolver && nodes.reverb.connected) {{
        try {{ nodes.reverb.preDelay.disconnect(nodes.reverb.convolver); nodes.reverb.convolver.disconnect(nodes.reverb.tone); }} catch(e){{}}
        nodes.reverb.connected = false;
      }}
      nodes.reverb.convolver = ctx.createConvolver();
      nodes.reverb.convolver.buffer = generateImpulse(ctx, decayS, false);
      nodes.reverb.lastSize = fx.reverb.size;
    }}
    if (!nodes.reverb.connected) {{
      nodes.reverb.preDelay.connect(nodes.reverb.convolver);
      nodes.reverb.convolver.connect(nodes.reverb.tone);
      nodes.reverb.connected = true;
    }}
    const rMix = clamp(fx.reverb.mix / 100, 0, 1);
    setP(nodes.reverb.mixDry.gain, 1 - rMix * 0.45);
    setP(nodes.reverb.mixWet.gain, rMix * 1.15);
  }} else if (nodes.reverb.connected) {{
    try {{
      nodes.reverb.preDelay.disconnect(nodes.reverb.convolver);
      nodes.reverb.convolver.disconnect(nodes.reverb.tone);
    }} catch(e){{}}
    nodes.reverb.connected = false;
  }}

  // 10. Pedal Delay
  const m = currentMode();
  let delaySec = getDelaySec();
  if (nodes.isLive && state.settings.echoOffsetMs > 0) {{
    delaySec = Math.max(0.0125, delaySec - state.settings.echoOffsetMs / 1000);
  }}
  const on = state.fxOn;
  const pp = state.pingPong;
  const isRev = m.type === 'reverse';
  const isHold = m.type === 'hold';
  const wetAmt = on ? state.elevel * 1.3 : 0;
  let fbAmt = on ? state.fback * 0.95 : 0;

  let lpFreq = 4500, lfoFreq = 0.6, lfoDepth = 0, rvAmt = 0, shimAmt = 0;
  if (m.type === 'analog') lpFreq = 1800;
  else if (m.type === 'tape') {{ lpFreq = 2800; lfoFreq = 0.6; lfoDepth = 0.0012; }}
  else if (m.type === 'warm') lpFreq = 2200;
  else if (m.type === 'mod') {{ lpFreq = 4500; lfoFreq = 0.8; lfoDepth = 0.004; }}
  else if (m.type === 'glt') {{ lpFreq = 4500; lfoFreq = 6.0; lfoDepth = 0.01; }}
  else if (m.type === 'warp') {{
    lpFreq = 3500; lfoFreq = 0.25; lfoDepth = 0.02;
    fbAmt = on ? Math.min(0.97, state.fback * 0.97 + 0.05) : 0;
  }}
  else if (m.type === 'rv') {{ lpFreq = 4500; rvAmt = 0.42; }}
  else if (m.type === 'shimmer') {{ lpFreq = 5500; shimAmt = 0.55; }}
  else if (isHold) {{ fbAmt = on ? 0.997 : 0; }}

  setP(nodes.holdGate.gain, (isHold && state.holdLatched && on) ? 0 : 1);
  setP(nodes.pDelay.delayTime, clamp(delaySec, 0.0125, 6.45));
  setP(nodes.pLp.frequency, lpFreq);
  setP(nodes.pLfo.frequency, lfoFreq);
  setP(nodes.pLfoGain.gain, lfoDepth);
  setP(nodes.pRevGain.gain, rvAmt);
  setP(nodes.pRevShimGain.gain, shimAmt);
  setP(nodes.pFb.gain, fbAmt);

  // Ping pong always LP 4500, standard cross feedback
  setP(nodes.ppDelayL.delayTime, clamp(delaySec, 0.0125, 6.45));
  setP(nodes.ppDelayR.delayTime, clamp(delaySec, 0.0125, 6.45));
  const ppFb = on ? clamp(state.fback * 0.95, 0, 0.95) : 0;
  setP(nodes.ppFbLR.gain, ppFb);
  setP(nodes.ppFbRL.gain, ppFb);

  if (pp) {{
    setP(nodes.pWet.gain, 0);
    setP(nodes.revWet.gain, 0);
    setP(nodes.ppWet.gain, wetAmt);
  }} else if (isRev && !nodes.isOffline) {{
    setP(nodes.pWet.gain, 0);
    setP(nodes.ppWet.gain, 0);
    setP(nodes.revWet.gain, wetAmt);
  }} else {{
    setP(nodes.pWet.gain, (isRev && nodes.isOffline) ? 0 : wetAmt);
    setP(nodes.ppWet.gain, 0);
    setP(nodes.revWet.gain, 0);
  }}

  // Connect/disconnect live reverse ScriptProcessor ONLY while REVERSE & !PP
  if (!nodes.isOffline) {{
    const wantRev = on && !pp && isRev;
    if (wantRev && !nodes.revConnected) {{
      ensureLiveReverseProc(nodes);
      nodes.revSource.connect(nodes.revProc);
      nodes.revProc.connect(nodes.revWet);
      nodes.revConnected = true;
    }} else if (!wantRev && nodes.revConnected) {{
      try {{
        nodes.revSource.disconnect(nodes.revProc);
        nodes.revProc.disconnect(nodes.revWet);
      }} catch(e){{}}
      nodes.revConnected = false;
    }}
  }}

  // 11. Master Output
  if (nodes.micBoost) setP(nodes.micBoost.gain, dbToLin(state.settings.micBoostDb));
  setP(nodes.mVol.gain, dbToLin(state.settings.volumeDb));
  setP(nodes.mBoost.gain, dbToLin(state.settings.outBoostDb));
  const useLim = !nodes.isLive || state.settings.outBoostDb > 0;
  setP(nodes.mLimDry.gain, useLim ? 0 : 1);
  setP(nodes.mLimWet.gain, useLim ? 1 : 0);
}}

// Live Audio Contexts
let fileCtx = null, fileGraph = null, fileSource = null;
let liveCtx = null, liveGraph = null, liveStream = null, liveSource = null;

function ensureFileAudio() {{
  const AC = window.AudioContext || window.webkitAudioContext;
  if (!fileCtx) {{
    const opts = {{ latencyHint: 'playback' }};
    if (state.settings.sampleRate > 0) opts.sampleRate = state.settings.sampleRate;
    try {{ fileCtx = new AC(opts); }} catch(e) {{ fileCtx = new AC(); }}
    const el = document.getElementById('audio-el');
    fileSource = fileCtx.createMediaElementSource(el);
    fileGraph = buildEffectGraph(fileCtx, {{ isLive: false, isOffline: false }});
    fileSource.connect(fileGraph.input);
    fileGraph.output.connect(fileCtx.destination);
  }}
  if (fileCtx.state === 'suspended') fileCtx.resume().catch(()=>{{}});
  applyParamsToGraph(fileGraph, false);
}}

function syncAllGraphs() {{
  if (fileGraph) applyParamsToGraph(fileGraph, false);
  if (liveGraph) applyParamsToGraph(liveGraph, false);
}}

// =========================================================================
// 4. SPLASH SCREEN & PARTICLES
// =========================================================================
let splashDone = false;
let splashTimer = null;
(function initSplash() {{
  const cvs = document.getElementById('splash-canvas');
  const ctx = cvs.getContext('2d');
  let w = 0, h = 0;
  function resize() {{ w = cvs.width = window.innerWidth; h = cvs.height = window.innerHeight; }}
  resize();
  window.addEventListener('resize', resize);

  const pts = [];
  for (let i = 0; i < 26; i++) {{
    pts.push({{
      x: Math.random() * w,
      y: Math.random() * h,
      r: 1.2 + Math.random() * 2.4,
      vy: 0.35 + Math.random() * 0.9,
      vx: (Math.random() - 0.5) * 0.3,
      a: 0.25 + Math.random() * 0.7
    }});
  }}
  function tick() {{
    if (splashDone) return;
    ctx.clearRect(0, 0, w, h);
    for (const p of pts) {{
      p.y -= p.vy; p.x += p.vx;
      if (p.y < -10) {{ p.y = h + 10; p.x = Math.random() * w; }}
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(56,195,255,${{p.a}})`;
      ctx.shadowColor = '#00d4ff';
      ctx.shadowBlur = 10;
      ctx.fill();
    }}
    requestAnimationFrame(tick);
  }}
  requestAnimationFrame(tick);
  splashTimer = setTimeout(skipSplash, 3500);
}})();

function skipSplash() {{
  if (splashDone) return;
  splashDone = true;
  clearTimeout(splashTimer);
  const el = document.getElementById('splash');
  el.classList.add('out');
  setTimeout(() => el.classList.add('hidden'), 700);
}}

// =========================================================================
// 5. NAVIGATION & HOME GRID
// =========================================================================
function renderHomeGrid() {{
  const grid = document.getElementById('pedal-grid');
  grid.innerHTML = PEDALS.map((p, idx) => `
    <button class="pcard" onclick="openPedal(${{idx}})" style="background:linear-gradient(160deg,${{p.color}} 0%,${{p.c2}} 100%)">
      <div class="pcard-art">
        <div class="mini-pedal">
          <div class="mini-panel">
            <div class="mini-led"></div>
            <div class="mini-knobs">
              <span class="mini-knob"></span><span class="mini-knob"></span>
              <span class="mini-knob"></span><span class="mini-knob"></span>
            </div>
          </div>
          <div class="mini-mid">
            <span class="mini-dd">Digital Delay</span>
            <span class="mini-model">${{p.name}}</span>
          </div>
          <div class="mini-switch">BOSS</div>
        </div>
      </div>
      <div class="pcard-body">
        <div class="pcard-name">${{p.name}}</div>
        <div class="pcard-type">Digital Delay</div>
        <div class="pcard-desc">${{p.desc}}</div>
        <div class="pcard-chips">
          <span class="pchip">${{p.modes.length}} modes</span>
          ${{p.tap ? '<span class="pchip">tap tempo</span>' : ''}}
        </div>
      </div>
    </button>
  `).join('');
}}

function toggleDrawer(open) {{
  document.getElementById('drawer-wrap').classList.toggle('open', open);
}}

function goView(v) {{
  state.view = v;
  document.getElementById('view-home').classList.toggle('hidden', v !== 'home');
  document.getElementById('view-info').classList.toggle('hidden', v !== 'info');
  document.getElementById('view-pedal').classList.toggle('hidden', v !== 'pedal');
  document.getElementById('topbar').classList.toggle('hidden', v === 'pedal');
  document.getElementById('nav-home').classList.toggle('active', v === 'home');
  document.getElementById('nav-info').classList.toggle('active', v === 'info');
  if (v === 'home') document.getElementById('topbar-title').textContent = 'BOSS Digital Delay';
  if (v === 'info') document.getElementById('topbar-title').textContent = 'Info';
  window.scrollTo(0, 0);
}}

function goHomeFromPedal() {{
  const el = document.getElementById('audio-el');
  if (!el.paused) el.pause();
  goView('home');
}}

function openPedal(idx) {{
  state.pedal = PEDALS[idx];
  state.elevel = 0.5;
  state.fback = 0.4;
  state.dtime = 0.5;
  state.modeIdx = Math.min(1, state.pedal.modes.length - 1);
  state.fxOn = true;
  state.holdLatched = false;
  state.activePresetIdx = -1;
  state.presetBackup = null;
  state.tapTimes = [];
  updatePedalUI();
  syncAllGraphs();
  goView('pedal');
}}

// Android hardware back handler hook
window.handleBackPress = function() {{
  const mod = document.getElementById('modal-root');
  if (!mod.classList.contains('hidden')) {{ closeModal(); return true; }}
  const drw = document.getElementById('drawer-wrap');
  if (drw.classList.contains('open')) {{ toggleDrawer(false); return true; }}
  if (state.view === 'pedal') {{ goHomeFromPedal(); return true; }}
  if (state.view === 'info') {{ goView('home'); return true; }}
  return false;
}};

// =========================================================================
// 6. PEDAL UI, KNOBS, LED, TAP TEMPO, HOLD
// =========================================================================
let ledTimer = null;
function scheduleLedBlink() {{
  clearInterval(ledTimer);
  const led = document.getElementById('check-led');
  if (!state.fxOn) {{
    led.className = 'led';
    return;
  }}
  const ms = clamp(getDelaySec() * 1000, 50, 4000);
  const flash = () => {{
    if (!state.fxOn) {{ led.className = 'led'; return; }}
    led.className = 'led on';
    setTimeout(() => {{ if (state.fxOn) led.className = 'led dim'; }}, Math.min(140, ms * 0.42));
  }};
  flash();
  ledTimer = setInterval(flash, ms);
}}

function updatePedalUI() {{
  const p = state.pedal;
  const m = currentMode();
  const sec = getDelaySec();
  const bpm = Math.round(60 / sec);

  document.getElementById('pedal-model-label').textContent = p.name;
  document.getElementById('panel-foot').textContent = p.tap ? 'SET TEMPO: HOLD' : 'NO TAP TEMPO (DD-3)';

  // Knobs rotation
  document.getElementById('k-elevel').style.transform = `rotate(${{-135 + state.elevel * 270}}deg)`;
  document.getElementById('k-fback').style.transform = `rotate(${{-135 + state.fback * 270}}deg)`;
  document.getElementById('k-dtime').style.transform = `rotate(${{-135 + state.dtime * 270}}deg)`;
  const mCount = p.modes.length;
  const mAng = mCount > 1 ? -120 + (state.modeIdx / (mCount - 1)) * 240 : 0;
  document.getElementById('k-mode').style.transform = `rotate(${{mAng}}deg)`;

  // Knob live values
  document.getElementById('v-elevel').textContent = Math.round(state.elevel * 100) + '%';
  document.getElementById('v-fback').textContent = Math.round(state.fback * 100) + '%';
  document.getElementById('v-dtime').textContent = fmtDelay(sec);
  document.getElementById('v-mode').textContent = m.name;

  // Readout pill
  document.getElementById('ro-ms').textContent = fmtDelayPrecise(sec);
  document.getElementById('ro-bpm').textContent = bpm + ' BPM';

  // Buttons
  const tapBtn = document.getElementById('btn-tap');
  tapBtn.disabled = !p.tap;
  const fxBtn = document.getElementById('btn-fx');
  fxBtn.textContent = state.fxOn ? 'EFFECT: ON' : 'EFFECT: BYPASS';
  fxBtn.className = 'pbtn pbtn-fx ' + (state.fxOn ? 'on' : 'off');
  document.getElementById('footswitch').classList.toggle('active', state.fxOn);

  const ppBtn = document.getElementById('btn-pp');
  ppBtn.classList.toggle('on', state.pingPong);
  document.getElementById('pp-label').textContent = state.pingPong ? 'PING PONG: ON' : 'PING PONG: OFF';

  const holdBtn = document.getElementById('btn-hold');
  holdBtn.classList.toggle('hidden', m.type !== 'hold');
  holdBtn.classList.toggle('active', state.holdLatched);
  holdBtn.textContent = state.holdLatched ? 'RELEASE' : 'HOLD / LOOP';

  const badge = document.getElementById('echo-badge');
  badge.classList.toggle('hidden', !(state.fxOn && (state.fileObj || state.fileUrl)));

  scheduleLedBlink();
}}

function bindDragKnob(wrapId, getVal, setVal) {{
  const el = document.getElementById(wrapId);
  let startY = 0, startV = 0, dragging = false;
  el.addEventListener('pointerdown', e => {{
    dragging = true;
    startY = e.clientY;
    startV = getVal();
    el.setPointerCapture(e.pointerId);
  }});
  el.addEventListener('pointermove', e => {{
    if (!dragging) return;
    const dy = startY - e.clientY;
    const nv = clamp(startV + dy / 140, 0, 1);
    setVal(nv);
    updatePedalUI();
    syncAllGraphs();
  }});
  const end = () => {{ dragging = false; }};
  el.addEventListener('pointerup', end);
  el.addEventListener('pointercancel', end);
}}

bindDragKnob('kw-elevel', () => state.elevel, v => state.elevel = v);
bindDragKnob('kw-fback',  () => state.fback,  v => state.fback = v);
bindDragKnob('kw-dtime',  () => state.dtime,  v => state.dtime = v);

function cycleMode() {{
  state.modeIdx = (state.modeIdx + 1) % state.pedal.modes.length;
  state.holdLatched = false;
  updatePedalUI();
  syncAllGraphs();
  showToast('Mode: ' + currentMode().name);
}}

function toggleEffect() {{
  state.fxOn = !state.fxOn;
  updatePedalUI();
  syncAllGraphs();
  showToast(state.fxOn ? 'Effect ON' : 'Effect BYPASS');
}}

function togglePingPong() {{
  state.pingPong = !state.pingPong;
  updatePedalUI();
  syncAllGraphs();
  showToast(state.pingPong ? 'Ping Pong ON' : 'Ping Pong OFF');
}}

function toggleHoldLoop() {{
  state.holdLatched = !state.holdLatched;
  updatePedalUI();
  syncAllGraphs();
  showToast(state.holdLatched ? 'Loop held — repeating!' : 'Loop released');
}}

function handleTapTempo() {{
  if (!state.pedal.tap) return;
  const now = performance.now();
  if (state.tapTimes.length && now - state.tapTimes[state.tapTimes.length - 1] > 2500) {{
    state.tapTimes = [];
  }}
  state.tapTimes.push(now);
  if (state.tapTimes.length > 5) state.tapTimes.shift();
  if (state.tapTimes.length >= 2) {{
    let sum = 0;
    for (let i = 1; i < state.tapTimes.length; i++) sum += state.tapTimes[i] - state.tapTimes[i - 1];
    const avgSec = (sum / (state.tapTimes.length - 1)) / 1000;
    state.dtime = secToDTime(avgSec);
    updatePedalUI();
    syncAllGraphs();
    showToast('Tap: ' + fmtDelay(getDelaySec()));
  }}
}}

// =========================================================================
// 7. RECORDING STUDIO (File, Record, Live, Direct WAV Download)
// =========================================================================
async function loadMediaSource(blobOrFile, displayName) {{
  if (state.fileUrl) {{ try {{ URL.revokeObjectURL(state.fileUrl); }} catch(e){{}} }}
  state.fileObj = blobOrFile;
  state.fileName = displayName;
  state.fileUrl = URL.createObjectURL(blobOrFile);
  state.decodedBuffer = null;
  document.getElementById('file-name').textContent = displayName;
  document.getElementById('dl-fallback-wrap').classList.add('hidden');
  document.getElementById('dl-fallback-wrap').innerHTML = '';

  const el = document.getElementById('audio-el');
  el.src = state.fileUrl;
  el.load();
  updatePedalUI();

  try {{
    ensureFileAudio();
    await el.play().catch(()=>{{}});
    setStatus('Loaded & ready. Turn knobs to hear live echo!', 'ok');
  }} catch(e) {{
    setStatus('Loaded: ' + displayName, '');
  }}
}}

function onFilePicked(input) {{
  const f = input.files && input.files[0];
  if (!f) return;
  loadMediaSource(f, f.name);
  input.value = '';
}}

async function getDecodedAudioBuffer() {{
  if (state.decodedBuffer) return state.decodedBuffer;
  if (!state.fileObj) throw new Error('No file loaded');
  const ab = await state.fileObj.arrayBuffer();
  const AC = window.AudioContext || window.webkitAudioContext;
  const tmp = new AC();
  try {{
    const decoded = await tmp.decodeAudioData(ab.slice(0));
    state.decodedBuffer = decoded;
    return decoded;
  }} finally {{
    try {{ tmp.close(); }} catch(e){{}}
  }}
}}

// In-app Mic Recording
let mediaRec = null, recChunks = [], recTimer = null, recStartMs = 0;
async function toggleRecord() {{
  if (state.recording) {{
    if (mediaRec && mediaRec.state !== 'inactive') mediaRec.stop();
    return;
  }}
  if (state.liveOn) await stopLive();
  try {{
    const stream = await navigator.mediaDevices.getUserMedia({{
      audio: {{ echoCancellation:false, noiseSuppression:false, autoGainControl:false }}
    }});
    const prefs = ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg'];
    let mime = '';
    for (const t of prefs) {{ if (window.MediaRecorder && MediaRecorder.isTypeSupported(t)) {{ mime = t; break; }} }}
    mediaRec = mime ? new MediaRecorder(stream, {{ mimeType: mime }}) : new MediaRecorder(stream);
    recChunks = [];
    mediaRec.ondataavailable = e => {{ if (e.data && e.data.size > 0) recChunks.push(e.data); }};
    mediaRec.onstop = () => {{
      stream.getTracks().forEach(t => t.stop());
      clearInterval(recTimer);
      state.recording = false;
      const btn = document.getElementById('btn-rec');
      btn.classList.remove('recording');
      document.getElementById('rec-label').textContent = 'Record';
      const ext = (mediaRec.mimeType || '').includes('mp4') ? 'm4a' : (mediaRec.mimeType || '').includes('ogg') ? 'ogg' : 'webm';
      const blob = new Blob(recChunks, {{ type: mediaRec.mimeType || 'audio/webm' }});
      const stamp = new Date().toTimeString().slice(0,8).replace(/:/g,'');
      loadMediaSource(blob, `Voice_${{stamp}}.${{ext}}`);
      showToast('Recording loaded!');
    }};
    mediaRec.start();
    state.recording = true;
    recStartMs = Date.now();
    document.getElementById('btn-rec').classList.add('recording');
    const tick = () => {{
      const s = Math.floor((Date.now() - recStartMs) / 1000);
      document.getElementById('rec-label').textContent = `Stop ${{Math.floor(s/60)}}:${{String(s%60).padStart(2,'0')}}`;
    }};
    tick();
    recTimer = setInterval(tick, 500);
    setStatus('Recording... tap Stop when finished.', '');
  }} catch(err) {{
    setStatus('Microphone blocked or unavailable: ' + (err.message || err), 'err');
    showToast('Mic permission required');
  }}
}}

// LIVE (mic -> effects -> earphone)
async function toggleLive() {{
  if (state.liveOn) await stopLive();
  else await startLive();
}}
async function startLive() {{
  if (state.recording) toggleRecord();
  const el = document.getElementById('audio-el');
  if (!el.paused) el.pause();
  try {{
    const s = state.settings;
    const constraints = {{
      audio: {{
        echoCancellation: s.phoneFilters ? true : false,
        autoGainControl: s.phoneFilters ? true : false,
        noiseSuppression: s.cleanVoice ? true : false,
        channelCount: s.monoInput ? 1 : 2,
        latency: {{ ideal: 0 }}
      }}
    }};
    liveStream = await navigator.mediaDevices.getUserMedia(constraints);
    const AC = window.AudioContext || window.webkitAudioContext;
    let hint = 0;
    if (s.latencyMode === 'balanced') hint = 'interactive';
    else if (s.latencyMode === 'stable') hint = 'playback';
    const ctxOpts = {{ latencyHint: hint }};
    if (s.sampleRate > 0) ctxOpts.sampleRate = s.sampleRate;
    try {{ liveCtx = new AC(ctxOpts); }} catch(e) {{ liveCtx = new AC(); }}
    if (liveCtx.state === 'suspended') await liveCtx.resume();
    liveSource = liveCtx.createMediaStreamSource(liveStream);
    liveGraph = buildEffectGraph(liveCtx, {{ isLive: true, isOffline: false }});
    liveSource.connect(liveGraph.input);
    liveGraph.output.connect(liveCtx.destination);
    applyParamsToGraph(liveGraph, true);

    const latMs = Math.round(((liveCtx.baseLatency || 0) + (liveCtx.outputLatency || 0)) * 1000);
    state.settings.lastLatencyMs = latMs > 0 ? latMs : 28;
    state.liveOn = true;
    const btn = document.getElementById('btn-live');
    btn.classList.add('on');
    document.getElementById('live-title').textContent = 'STOP LIVE';
    document.getElementById('live-sub').textContent = `Est. latency ~${{state.settings.lastLatencyMs}} ms (wired earphones fastest)`;
    setStatus(`LIVE ON (~${{state.settings.lastLatencyMs}} ms). Zero latency is not possible; Bluetooth adds 150-300 ms.`, 'ok');
  }} catch(err) {{
    setStatus('Could not start LIVE mic: ' + (err.message || err), 'err');
    showToast('Mic access failed');
  }}
}}
async function stopLive() {{
  try {{
    if (liveSource) liveSource.disconnect();
    if (liveStream) liveStream.getTracks().forEach(t => t.stop());
    if (liveCtx) await liveCtx.close();
  }} catch(e){{}}
  liveSource = null; liveStream = null; liveCtx = null; liveGraph = null;
  state.liveOn = false;
  document.getElementById('btn-live').classList.remove('on');
  document.getElementById('live-title').textContent = 'LIVE';
  document.getElementById('live-sub').textContent = 'mic → earphone with echo';
  setStatus('LIVE stopped.', '');
}}

// 16-bit stereo WAV encoder
function encodeWav16(audioBuffer) {{
  const nCh = Math.min(2, audioBuffer.numberOfChannels);
  const sr = audioBuffer.sampleRate;
  const len = audioBuffer.length;
  const blockAlign = nCh * 2;
  const dataSize = len * blockAlign;
  const buf = new ArrayBuffer(44 + dataSize);
  const v = new DataView(buf);
  const wStr = (o, s) => {{ for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); }};
  wStr(0, 'RIFF'); v.setUint32(4, 36 + dataSize, true); wStr(8, 'WAVE');
  wStr(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true);
  v.setUint16(22, nCh, true); v.setUint32(24, sr, true);
  v.setUint32(28, sr * blockAlign, true); v.setUint16(32, blockAlign, true);
  v.setUint16(34, 16, true); wStr(36, 'data'); v.setUint32(40, dataSize, true);

  const chs = [];
  for (let c = 0; c < nCh; c++) chs.push(audioBuffer.getChannelData(c));
  let off = 44;
  for (let i = 0; i < len; i++) {{
    for (let c = 0; c < nCh; c++) {{
      const s = clamp(chs[c][i], -1, 1);
      v.setInt16(off, s < 0 ? s * 0x8000 : s * 0x7FFF, true);
      off += 2;
    }}
  }}
  return new Blob([buf], {{ type: 'audio/wav' }});
}}

function blobToBase64(blob) {{
  return new Promise((res, rej) => {{
    const fr = new FileReader();
    fr.onload = () => res(String(fr.result || ''));
    fr.onerror = () => rej(fr.error || new Error('Base64 read error'));
    fr.readAsDataURL(blob);
  }});
}}

async function downloadEchoRecording() {{
  if (!state.fileObj) {{
    setStatus('Please choose a recording or record your voice first.', 'err');
    showToast('Choose a file first');
    return;
  }}
  const btn = document.getElementById('btn-dl');
  const lbl = document.getElementById('dl-label');
  const fbWrap = document.getElementById('dl-fallback-wrap');
  btn.disabled = true;
  lbl.textContent = 'Preparing...';
  fbWrap.classList.add('hidden');
  fbWrap.innerHTML = '';
  setStatus('Rendering echo offline (44.1 kHz stereo WAV)...', '');

  try {{
    const decoded = await getDecodedAudioBuffer();
    const targetSr = 44100;
    const baseSec = decoded.duration;
    const mainDelayTail = Math.min(12, getDelaySec() * 12 + 1);
    const fxDelayTail = (state.fx.fecho.on || state.fx.ddelay.on) ? 5 : 0;
    const revTail = state.fx.reverb.on ? Math.min(8, (0.4 + (state.fx.reverb.size / 100) * 4.6) + 1) : 0;
    const tailSec = state.fxOn || fxDelayTail || revTail ? Math.max(mainDelayTail, fxDelayTail, revTail) : 0.25;
    const totalFrames = Math.ceil((baseSec + tailSec) * targetSr);

    // Pre-apply Noise Gate deterministically if enabled
    const gatedBuf = applyNoiseGateOffline(decoded, state.fx.gate);

    const off = new OfflineAudioContext(2, totalFrames, targetSr);
    const src = off.createBufferSource();
    src.buffer = gatedBuf;
    const graph = buildEffectGraph(off, {{ isLive: false, isOffline: true }});
    src.connect(graph.input);
    graph.output.connect(off.destination);
    applyParamsToGraph(graph, true);
    src.start(0);

    let rendered = await off.startRendering();

    // Handle REVERSE mode offline (chunk-by-chunk reversed wet signal)
    const m = currentMode();
    if (state.fxOn && !state.pingPong && m.type === 'reverse') {{
      const revWet = buildReverseWetBuffer(rendered, getDelaySec(), state.fback, state.elevel * 1.3);
      for (let ch = 0; ch < rendered.numberOfChannels; ch++) {{
        const d = rendered.getChannelData(ch);
        const w = revWet.getChannelData(Math.min(ch, revWet.numberOfChannels - 1));
        for (let i = 0; i < d.length; i++) d[i] += w[i];
      }}
    }}

    // Normalize if peak > 0.98
    let peak = 0;
    for (let ch = 0; ch < rendered.numberOfChannels; ch++) {{
      const d = rendered.getChannelData(ch);
      for (let i = 0; i < d.length; i++) {{
        const a = Math.abs(d[i]);
        if (a > peak) peak = a;
      }}
    }}
    if (peak > 0.98) {{
      const norm = 0.98 / peak;
      for (let ch = 0; ch < rendered.numberOfChannels; ch++) {{
        const d = rendered.getChannelData(ch);
        for (let i = 0; i < d.length; i++) d[i] *= norm;
      }}
    }}

    const wavBlob = encodeWav16(rendered);
    if (!wavBlob || wavBlob.size < 44) throw new Error('Generated WAV was empty');
    const baseName = (state.fileName || 'recording').replace(/\.[^/.]+$/, '').replace(/[^a-zA-Z0-9_-]/g, '_');
    const pedSlug = state.pedal.id.replace(/[^a-zA-Z0-9_-]/g, '');
    const outName = `${{baseName}}_${{pedSlug}}_echo.wav`;
    const sizeText = wavBlob.size > 1048576
      ? (wavBlob.size / 1048576).toFixed(2) + ' MB'
      : Math.round(wavBlob.size / 1024) + ' KB';

    // Save via AndroidBridge if running inside Android WebView APK
    let savedByBridge = false;
    if (window.AndroidBridge && typeof window.AndroidBridge.saveFile === 'function') {{
      try {{
        const b64 = await blobToBase64(wavBlob);
        const res = window.AndroidBridge.saveFile(b64, outName, 'audio/wav');
        if (String(res).startsWith('SUCCESS:')) {{
          savedByBridge = true;
          lbl.textContent = 'Downloaded';
          setStatus(`Saved to Downloads: ${{outName}} (${{sizeText}})`, 'ok');
          showToast('Saved to Downloads!');
        }}
      }} catch(e) {{ /* fall through to web download */ }}
    }}

    // Standard Chrome / Web anchor download
    const dlUrl = URL.createObjectURL(wavBlob);
    if (!savedByBridge) {{
      try {{
        const a = document.createElement('a');
        a.href = dlUrl;
        a.download = outName;
        a.style.display = 'none';
        document.body.appendChild(a);
        a.click();
        a.remove();
        lbl.textContent = 'Downloaded';
        setStatus(`Downloaded: ${{outName}} (${{sizeText}})`, 'ok');
        showToast('Downloaded ' + sizeText);
      }} catch(e) {{
        setStatus('Automatic download blocked. Tap the link below.', 'err');
      }}
    }}

    // Always provide discreet fallback link just in case browser sandbox blocked auto-click
    const fbA = document.createElement('a');
    fbA.className = 'dl-fallback';
    fbA.href = dlUrl;
    fbA.download = outName;
    fbA.textContent = 'Download failed, tap here';
    fbWrap.appendChild(fbA);
    if (!savedByBridge) fbWrap.classList.remove('hidden');

    setTimeout(() => {{ try {{ URL.revokeObjectURL(dlUrl); }} catch(e){{}} }}, 60000);
    setTimeout(() => {{ lbl.textContent = 'Download echo recording'; }}, 3500);
  }} catch(err) {{
    lbl.textContent = 'Download echo recording';
    setStatus('Download error: ' + (err.message || err), 'err');
    showToast('Download failed');
  }} finally {{
    btn.disabled = false;
  }}
}}

// =========================================================================
// 8. MODAL SYSTEM
// =========================================================================
function openModal(html) {{
  document.getElementById('modal-box').innerHTML = html;
  document.getElementById('modal-root').classList.remove('hidden');
}}
function closeModal() {{
  document.getElementById('modal-root').classList.add('hidden');
  document.getElementById('modal-box').innerHTML = '';
}}

// =========================================================================
// 9. EFFECTS PANEL (9 effects + per-effect settings)
// =========================================================================
function openEffects() {{
  const tiles = FX_META.map(f => {{
    const on = state.fx[f.key].on;
    return `
      <button class="fx-tile" onclick="openEffectDetail('${{f.key}}')"
        style="border-left-color:${{f.color}};background:linear-gradient(120deg,${{f.color}}24 0%,#141a29 70%)">
        <div class="fx-logo" style="background:linear-gradient(135deg,${{f.color}},${{f.color}}99)">${{f.icon}}</div>
        <div class="fx-info">
          <div class="fx-name">${{f.name}}</div>
          <div class="fx-desc">${{f.desc}}</div>
        </div>
        <div class="fx-badge ${{on?'on':''}}">${{on?'ON':'OFF'}}</div>
      </button>
    `;
  }}).join('');

  openModal(`
    <div class="mhead">
      <div class="mtitle">
        <span style="width:28px;height:28px;border-radius:8px;background:linear-gradient(135deg,#f97316,#ef4444);display:flex;align-items:center;justify-content:center">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/></svg>
        </span>
        Effects Chain
      </div>
      <button class="mclose" onclick="closeModal()">×</button>
    </div>
    <div class="mbody">${{tiles}}</div>
    <div class="mfoot">
      <button class="mbtn mbtn-danger" onclick="resetAllEffects()">Reset all effects</button>
      <button class="mbtn mbtn-pri" onclick="closeModal()">Done</button>
    </div>
  `);
}}

function resetAllEffects() {{
  state.fx = makeDefaultFx();
  syncAllGraphs();
  showToast('All effects reset & OFF');
  openEffects();
}}

function resetSingleEffect(key) {{
  const def = makeDefaultFx()[key];
  def.on = state.fx[key].on; // keep ON/OFF state per spec
  state.fx[key] = def;
  syncAllGraphs();
  showToast('Reset to defaults');
  openEffectDetail(key);
}}

function toggleSingleFx(key) {{
  state.fx[key].on = !state.fx[key].on;
  syncAllGraphs();
  const sw = document.getElementById('fx-tgl-' + key);
  if (sw) sw.classList.toggle('on', state.fx[key].on);
}}

function sliderRow(lbl, valText, id, min, max, step, val, onInputJs) {{
  return `
    <div class="ctrl-row">
      <div class="ctrl-head">
        <span class="ctrl-lbl">${{lbl}}</span>
        <span class="ctrl-val" id="val-${{id}}">${{valText}}</span>
      </div>
      <input type="range" min="${{min}}" max="${{max}}" step="${{step}}" value="${{val}}" oninput="${{onInputJs}}">
    </div>
  `;
}}

function openEffectDetail(key) {{
  const meta = FX_META.find(m => m.key === key);
  const c = state.fx[key];
  let body = `
    <div class="fx-head-switch">
      <b>Enable ${{meta.name}}</b>
      <button class="tgl ${{c.on?'on':''}}" id="fx-tgl-${{key}}" onclick="toggleSingleFx('${{key}}')"></button>
    </div>
  `;

  if (key === 'gate') {{
    body += sliderRow('Attack', Math.round(c.attack)+' ms', 'g-att', 1, 100, 1, c.attack,
      "state.fx.gate.attack=+this.value;document.getElementById('val-g-att').textContent=Math.round(this.value)+' ms';syncAllGraphs()");
    body += sliderRow('Release', Math.round(c.release)+' ms', 'g-rel', 1, 2000, 1, c.release,
      "state.fx.gate.release=+this.value;document.getElementById('val-g-rel').textContent=Math.round(this.value)+' ms';syncAllGraphs()");
    body += sliderRow('Threshold', Number(c.threshold).toFixed(1)+' dB', 'g-thr', -90, 0, 0.1, c.threshold,
      "state.fx.gate.threshold=+this.value;document.getElementById('val-g-thr').textContent=(+this.value).toFixed(1)+' dB';syncAllGraphs()");
  }} else if (key === 'comp') {{
    body += sliderRow('Threshold', c.threshold+' dB', 'c-thr', -60, 0, 1, c.threshold,
      "state.fx.comp.threshold=+this.value;document.getElementById('val-c-thr').textContent=this.value+' dB';syncAllGraphs()");
    body += sliderRow('Ratio', c.ratio+':1', 'c-rat', 1, 20, 0.5, c.ratio,
      "state.fx.comp.ratio=+this.value;document.getElementById('val-c-rat').textContent=this.value+':1';syncAllGraphs()");
    body += sliderRow('Attack', c.attack+' ms', 'c-att', 1, 100, 1, c.attack,
      "state.fx.comp.attack=+this.value;document.getElementById('val-c-att').textContent=this.value+' ms';syncAllGraphs()");
    body += sliderRow('Release', c.release+' ms', 'c-rel', 10, 1000, 5, c.release,
      "state.fx.comp.release=+this.value;document.getElementById('val-c-rel').textContent=this.value+' ms';syncAllGraphs()");
    body += sliderRow('Knee', c.knee+' dB', 'c-kn', 0, 40, 1, c.knee,
      "state.fx.comp.knee=+this.value;document.getElementById('val-c-kn').textContent=this.value+' dB';syncAllGraphs()");
    body += sliderRow('Makeup Gain', '+'+c.makeup+' dB', 'c-mk', 0, 24, 0.5, c.makeup,
      "state.fx.comp.makeup=+this.value;document.getElementById('val-c-mk').textContent='+'+this.value+' dB';syncAllGraphs()");
  }} else if (key === 'ba2a') {{
    body += `
      <div class="seg-row">
        <button class="seg-btn ${{c.mode==='COMPRESS'?'on':''}}" onclick="state.fx.ba2a.mode='COMPRESS';syncAllGraphs();openEffectDetail('ba2a')">COMPRESS</button>
        <button class="seg-btn ${{c.mode==='LIMIT'?'on':''}}" onclick="state.fx.ba2a.mode='LIMIT';syncAllGraphs();openEffectDetail('ba2a')">LIMIT</button>
      </div>
    `;
    body += sliderRow('Peak Reduction', c.peakRed+'', 'b-pr', 0, 100, 1, c.peakRed,
      "state.fx.ba2a.peakRed=+this.value;document.getElementById('val-b-pr').textContent=this.value;syncAllGraphs()");
    body += sliderRow('Gain', c.gain+'', 'b-gn', 0, 100, 1, c.gain,
      "state.fx.ba2a.gain=+this.value;document.getElementById('val-b-gn').textContent=this.value;syncAllGraphs()");
  }} else if (key === 'digi') {{
    body += sliderRow('Threshold', c.threshold+' dB', 'd-thr', -60, 0, 1, c.threshold,
      "state.fx.digi.threshold=+this.value;document.getElementById('val-d-thr').textContent=this.value+' dB';syncAllGraphs()");
    body += sliderRow('Ratio', c.ratio+':1', 'd-rat', 1, 20, 0.5, c.ratio,
      "state.fx.digi.ratio=+this.value;document.getElementById('val-d-rat').textContent=this.value+':1';syncAllGraphs()");
    body += sliderRow('Attack', c.attack+' ms', 'd-att', 1, 100, 1, c.attack,
      "state.fx.digi.attack=+this.value;document.getElementById('val-d-att').textContent=this.value+' ms';syncAllGraphs()");
    body += sliderRow('Release', c.release+' ms', 'd-rel', 10, 1000, 5, c.release,
      "state.fx.digi.release=+this.value;document.getElementById('val-d-rel').textContent=this.value+' ms';syncAllGraphs()");
    body += sliderRow('Gain', (c.gain>=0?'+':'')+c.gain+' dB', 'd-gn', -12, 24, 0.5, c.gain,
      "state.fx.digi.gain=+this.value;document.getElementById('val-d-gn').textContent=(+this.value>=0?'+':'')+this.value+' dB';syncAllGraphs()");
    body += sliderRow('Mix', c.mix+'%', 'd-mix', 0, 100, 1, c.mix,
      "state.fx.digi.mix=+this.value;document.getElementById('val-d-mix').textContent=this.value+'%';syncAllGraphs()");
  }} else if (key === 'eq3m') {{
    const swPos = Math.round((Math.log(c.sweep / 200) / Math.log(5000 / 200)) * 100);
    body += sliderRow('Low (120 Hz)', (c.low>=0?'+':'')+c.low+' dB', 'e-lo', -15, 15, 0.5, c.low,
      "state.fx.eq3m.low=+this.value;document.getElementById('val-e-lo').textContent=(+this.value>=0?'+':'')+this.value+' dB';syncAllGraphs()");
    body += sliderRow('Mid', (c.mid>=0?'+':'')+c.mid+' dB', 'e-mi', -15, 15, 0.5, c.mid,
      "state.fx.eq3m.mid=+this.value;document.getElementById('val-e-mi').textContent=(+this.value>=0?'+':'')+this.value+' dB';syncAllGraphs()");
    body += sliderRow('Mid Sweep', Math.round(c.sweep)+' Hz', 'e-sw', 0, 100, 1, swPos,
      "const f=Math.round(200*Math.pow(25,+this.value/100));state.fx.eq3m.sweep=f;document.getElementById('val-e-sw').textContent=f+' Hz';syncAllGraphs()");
    body += sliderRow('High (6 kHz)', (c.high>=0?'+':'')+c.high+' dB', 'e-hi', -15, 15, 0.5, c.high,
      "state.fx.eq3m.high=+this.value;document.getElementById('val-e-hi').textContent=(+this.value>=0?'+':'')+this.value+' dB';syncAllGraphs()");
  }} else if (key === 'geq') {{
    body += `<div class="geq-wrap">`;
    GEQ_LABELS.forEach((lab, i) => {{
      const bv = c.bands[i];
      body += `
        <div class="geq-col">
          <div class="geq-v" id="geq-v-${{i}}">${{bv>0?'+':''}}${{bv}}</div>
          <div class="geq-slider-box">
            <input type="range" min="-15" max="15" step="0.5" value="${{bv}}"
              oninput="state.fx.geq.bands[${{i}}]=+this.value;document.getElementById('geq-v-${{i}}').textContent=(+this.value>0?'+':'')+this.value;syncAllGraphs()">
          </div>
          <div class="geq-f">${{lab}}</div>
        </div>
      `;
    }});
    body += `</div>`;
    body += sliderRow('Level', (c.level>=0?'+':'')+c.level+' dB', 'gq-lv', -12, 12, 0.5, c.level,
      "state.fx.geq.level=+this.value;document.getElementById('val-gq-lv').textContent=(+this.value>=0?'+':'')+this.value+' dB';syncAllGraphs()");
    body += `<button class="mbtn" onclick="state.fx.geq.bands=[0,0,0,0,0,0,0];syncAllGraphs();openEffectDetail('geq')">Reset all bands to 0</button>`;
  }} else if (key === 'fecho') {{
    body += sliderRow('Mix', c.mix+'%', 'fe-mix', 0, 100, 1, c.mix,
      "state.fx.fecho.mix=+this.value;document.getElementById('val-fe-mix').textContent=this.value+'%';syncAllGraphs()");
    if (c.timeMode === 'BEAT') {{
      body += `
        <div class="ctrl-row">
          <div class="ctrl-head">
            <span class="ctrl-lbl">Time <button class="mini-mode-btn" onclick="state.fx.fecho.timeMode='MS';openEffectDetail('fecho')">BEAT → ms</button></span>
            <span class="ctrl-val" id="val-fe-bt">${{BEAT_STEPS[c.beatIdx].label}}</span>
          </div>
          <input type="range" min="0" max="8" step="1" value="${{c.beatIdx}}"
            oninput="state.fx.fecho.beatIdx=+this.value;document.getElementById('val-fe-bt').textContent=BEAT_STEPS[+this.value].label;syncAllGraphs()">
        </div>
      `;
    }} else {{
      body += `
        <div class="ctrl-row">
          <div class="ctrl-head">
            <span class="ctrl-lbl">Time <button class="mini-mode-btn" onclick="state.fx.fecho.timeMode='BEAT';openEffectDetail('fecho')">ms → BEAT</button></span>
            <span class="ctrl-val" id="val-fe-ms">${{c.timeMs}} ms</span>
          </div>
          <input type="range" min="20" max="1500" step="5" value="${{c.timeMs}}"
            oninput="state.fx.fecho.timeMs=+this.value;document.getElementById('val-fe-ms').textContent=this.value+' ms';syncAllGraphs()">
        </div>
      `;
    }}
    body += sliderRow('Feedback', c.feedback+'%', 'fe-fb', 0, 92, 1, c.feedback,
      "state.fx.fecho.feedback=+this.value;document.getElementById('val-fe-fb').textContent=this.value+'%';syncAllGraphs()");
    body += sliderRow('Cutoff', c.cutoff+' Hz', 'fe-cu', 300, 12000, 50, c.cutoff,
      "state.fx.fecho.cutoff=+this.value;document.getElementById('val-fe-cu').textContent=this.value+' Hz';syncAllGraphs()");
  }} else if (key === 'ddelay') {{
    body += sliderRow('Time (D-Delay 0.75×)', c.timeMs+' ms', 'dd-tm', 40, 1500, 5, c.timeMs,
      "state.fx.ddelay.timeMs=+this.value;document.getElementById('val-dd-tm').textContent=this.value+' ms';syncAllGraphs()");
    body += sliderRow('Feedback', c.feedback+'%', 'dd-fb', 0, 90, 1, c.feedback,
      "state.fx.ddelay.feedback=+this.value;document.getElementById('val-dd-fb').textContent=this.value+'%';syncAllGraphs()");
    body += sliderRow('High pass', c.hp+' Hz', 'dd-hp', 20, 2000, 10, c.hp,
      "state.fx.ddelay.hp=+this.value;document.getElementById('val-dd-hp').textContent=this.value+' Hz';syncAllGraphs()");
    body += sliderRow('Low pass', c.lp+' Hz', 'dd-lp', 1000, 20000, 100, c.lp,
      "state.fx.ddelay.lp=+this.value;document.getElementById('val-dd-lp').textContent=this.value+' Hz';syncAllGraphs()");
    body += sliderRow('Dry', c.dry+'%', 'dd-dr', 0, 100, 1, c.dry,
      "state.fx.ddelay.dry=+this.value;document.getElementById('val-dd-dr').textContent=this.value+'%';syncAllGraphs()");
    body += sliderRow('Wet', c.wet+'%', 'dd-wt', 0, 100, 1, c.wet,
      "state.fx.ddelay.wet=+this.value;document.getElementById('val-dd-wt').textContent=this.value+'%';syncAllGraphs()");
    body += sliderRow('Volume', (c.vol>=0?'+':'')+c.vol+' dB', 'dd-vl', -18, 12, 0.5, c.vol,
      "state.fx.ddelay.vol=+this.value;document.getElementById('val-dd-vl').textContent=(+this.value>=0?'+':'')+this.value+' dB';syncAllGraphs()");
    body += sliderRow('Spread', c.spread+'%', 'dd-sp', 0, 100, 1, c.spread,
      "state.fx.ddelay.spread=+this.value;document.getElementById('val-dd-sp').textContent=this.value+'%';syncAllGraphs()");
  }} else if (key === 'reverb') {{
    body += sliderRow('Mix', c.mix+'%', 'rv-mx', 0, 100, 1, c.mix,
      "state.fx.reverb.mix=+this.value;document.getElementById('val-rv-mx').textContent=this.value+'%';syncAllGraphs()");
    body += sliderRow('Tone', c.tone+'%', 'rv-tn', 0, 100, 1, c.tone,
      "state.fx.reverb.tone=+this.value;document.getElementById('val-rv-tn').textContent=this.value+'%';syncAllGraphs()");
    body += sliderRow('Size', c.size+'%', 'rv-sz', 0, 100, 1, c.size,
      "state.fx.reverb.size=+this.value;document.getElementById('val-rv-sz').textContent=this.value+'%';syncAllGraphs()");
  }}

  openModal(`
    <div class="mhead">
      <div class="mtitle">
        <span style="width:28px;height:28px;border-radius:8px;background:${{meta.color}};display:flex;align-items:center;justify-content:center">${{meta.icon}}</span>
        ${{meta.name}}
      </div>
      <button class="mclose" onclick="openEffects()">←</button>
    </div>
    <div class="mbody">${{body}}</div>
    <div class="mfoot">
      <button class="mbtn mbtn-danger" onclick="resetSingleEffect('${{key}}')">Reset all to default</button>
      <button class="mbtn mbtn-pri" onclick="openEffects()">Done</button>
    </div>
  `);
}}

// =========================================================================
// 10. PRESETS PANEL (empty by default, search, slim ON/OFF rows)
// =========================================================================
let presetQuery = '';
function openPresets() {{
  renderPresetsModal();
}}
function renderPresetsModal() {{
  const pedId = state.pedal.id;
  const mine = PRESETS.map((p, idx) => ({{ ...p, idx }})).filter(p => p.ped === pedId);
  const q = presetQuery.trim().toLowerCase();
  const filtered = q ? mine.filter(p =>
    p.n.toLowerCase().includes(q) ||
    p.m.toLowerCase().includes(q) ||
    String(p.ms).includes(q)
  ) : mine;

  let listHtml = '';
  if (mine.length === 0) {{
    listHtml = `<div class="empty-msg">No presets for this pedal yet.</div>`;
  }} else if (filtered.length === 0) {{
    listHtml = `<div class="empty-msg">No preset found</div>`;
  }} else {{
    listHtml = filtered.map((p, i) => {{
      const isOn = state.activePresetIdx === p.idx;
      return `
        <div class="preset-row" onclick="togglePreset(${{p.idx}})">
          <span class="preset-num">${{String(i+1).padStart(2,'0')}}</span>
          <div class="preset-meta">
            <div class="preset-name">${{p.n}}</div>
            <div class="preset-vals">E.LEVEL ${{Math.round(p.e*100)}}% · F.BACK ${{Math.round(p.f*100)}}% · D.TIME ${{p.ms}} ms · MODE ${{p.m}}</div>
          </div>
          <button class="tgl preset ${{isOn?'on':''}}" type="button"></button>
        </div>
      `;
    }}).join('');
  }}

  openModal(`
    <div class="mhead">
      <div class="mtitle">
        <span style="width:28px;height:28px;border-radius:8px;background:linear-gradient(135deg,#7c3aed,#a855f7);display:flex;align-items:center;justify-content:center">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
        </span>
        Presets — ${{pedId}}
      </div>
      <button class="mclose" onclick="closeModal()">×</button>
    </div>
    <div class="mbody">
      <div class="search-box">
        <input type="text" id="preset-search" placeholder="Search presets by name or ms..." value="${{presetQuery.replace(/"/g,'&quot;')}}"
          oninput="presetQuery=this.value;updatePresetListOnly()">
        <button class="search-clear" onclick="presetQuery='';document.getElementById('preset-search').value='';updatePresetListOnly()">×</button>
      </div>
      <div id="preset-list" style="display:flex;flex-direction:column;gap:7px">${{listHtml}}</div>
    </div>
    <div class="mfoot">
      <button class="mbtn mbtn-pri" onclick="closeModal()">Done</button>
    </div>
  `);
}}
function updatePresetListOnly() {{
  const el = document.getElementById('preset-list');
  if (!el) return;
  const cur = presetQuery;
  renderPresetsModal();
  const inp = document.getElementById('preset-search');
  if (inp) {{ inp.focus(); inp.setSelectionRange(cur.length, cur.length); }}
}}
function togglePreset(idx) {{
  if (state.activePresetIdx === idx) {{
    if (state.presetBackup) {{
      state.elevel = state.presetBackup.elevel;
      state.fback = state.presetBackup.fback;
      state.dtime = state.presetBackup.dtime;
      state.modeIdx = state.presetBackup.modeIdx;
    }}
    state.activePresetIdx = -1;
    state.presetBackup = null;
  }} else {{
    if (!state.presetBackup) {{
      state.presetBackup = {{
        elevel: state.elevel, fback: state.fback,
        dtime: state.dtime, modeIdx: state.modeIdx
      }};
    }}
    const p = PRESETS[idx];
    const mIdx = state.pedal.modes.findIndex(m => m.name === p.m);
    if (mIdx >= 0) state.modeIdx = mIdx;
    state.elevel = p.e;
    state.fback = p.f;
    state.dtime = secToDTime(p.ms / 1000, currentMode());
    state.activePresetIdx = idx;
  }}
  updatePedalUI();
  syncAllGraphs();
  renderPresetsModal();
}}

// =========================================================================
// 11. AUTO ECHO (90s analysis, 5ms RMS, onset autocorr, beat fold)
// =========================================================================
function openAutoEcho() {{
  if (!state.fileObj) {{
    openModal(`
      <div class="mhead">
        <div class="mtitle">Auto Echo</div>
        <button class="mclose" onclick="closeModal()">×</button>
      </div>
      <div class="mbody">
        <div class="empty-msg">No recording loaded yet.<br>Choose a recording and Auto Echo will analyze its tempo and set the ideal beat-matched echo automatically.</div>
      </div>
      <div class="mfoot">
        <button class="mbtn mbtn-pri" onclick="closeModal();document.getElementById('file-input').click()">Choose recording</button>
      </div>
    `);
    return;
  }}

  openModal(`
    <div class="mhead">
      <div class="mtitle">Auto Echo</div>
      <button class="mclose" onclick="closeModal()">×</button>
    </div>
    <div class="mbody">
      <div class="empty-msg">Analyzing "${{state.fileName}}" (first 90 seconds)...</div>
    </div>
  `);

  setTimeout(() => runAutoEchoAnalysis(), 60);
}}

async function runAutoEchoAnalysis() {{
  try {{
    const buf = await getDecodedAudioBuffer();
    const sr = buf.sampleRate;
    const maxLen = Math.min(buf.length, Math.floor(sr * 90));
    const ch0 = buf.getChannelData(0);
    const ch1 = buf.numberOfChannels > 1 ? buf.getChannelData(1) : null;

    // 5 ms RMS envelope
    const win = Math.max(1, Math.floor(sr * 0.005));
    const nFrames = Math.floor(maxLen / win);
    if (nFrames < 80) throw new Error('Recording too short to analyze');
    const env = new Float32Array(nFrames);
    const envDb = new Float32Array(nFrames);
    for (let f = 0; f < nFrames; f++) {{
      let sum = 0;
      const off = f * win;
      for (let i = 0; i < win; i++) {{
        const s = ch1 ? (ch0[off+i] + ch1[off+i]) * 0.5 : ch0[off+i];
        sum += s * s;
      }}
      const rms = Math.sqrt(sum / win);
      env[f] = rms;
      envDb[f] = 20 * Math.log10(Math.max(1e-5, rms));
    }}

    // Noise floor (10th percentile) & voice level (90th percentile)
    const sorted = Array.from(envDb).sort((a,b) => a - b);
    const noiseFloorDb = sorted[Math.floor(sorted.length * 0.10)];
    const voiceLevelDb = sorted[Math.floor(sorted.length * 0.90)];
    const activeThresh = noiseFloorDb + Math.max(6, (voiceLevelDb - noiseFloorDb) * 0.35);
    let activeCnt = 0;
    for (let i = 0; i < nFrames; i++) if (envDb[i] > activeThresh) activeCnt++;
    const duty = activeCnt / nFrames;

    // Onset strength (smoothed positive rises)
    const onset = new Float32Array(nFrames);
    for (let i = 2; i < nFrames; i++) {{
      const prev = (env[i-1] + env[i-2]) * 0.5;
      const diff = env[i] - prev;
      onset[i] = diff > 0 ? diff : 0;
    }}

    // Autocorrelation over lags 300..2000 ms (60..400 frames of 5ms)
    const lagMin = 60, lagMax = Math.min(400, Math.floor(nFrames / 2));
    const ac = new Float32Array(lagMax + 1);
    let acMax = 0, bestLag = 140;
    for (let lag = lagMin; lag <= lagMax; lag++) {{
      let s = 0;
      const cnt = nFrames - lag;
      for (let i = 0; i < cnt; i++) s += onset[i] * onset[i + lag];
      ac[lag] = s / cnt;
      if (ac[lag] > acMax) {{ acMax = ac[lag]; bestLag = lag; }}
    }}

    // Parabolic interpolation around bestLag
    let refinedLag = bestLag;
    if (bestLag > lagMin && bestLag < lagMax) {{
      const y0 = ac[bestLag - 1], y1 = ac[bestLag], y2 = ac[bestLag + 1];
      const denom = (y0 - 2 * y1 + y2);
      if (Math.abs(denom) > 1e-12) {{
        refinedLag = bestLag + clamp(0.5 * (y0 - y2) / denom, -0.5, 0.5);
      }}
    }}
    let rawMs = refinedLag * 5;

    // Fold beat into 450..780 ms window using weighted ratios
    const ratios = [
      [1,1.0],[0.5,0.92],[2,0.90],[0.75,0.82],[1.5,0.80],
      [0.25,0.68],[4,0.66],[2/3,0.65],[1/3,0.58],[3,0.56]
    ];
    let bestScore = -1, foldedMs = 700;
    const meanAc = ac.reduce((a,b)=>a+b,0) / (lagMax - lagMin + 1);
    const confidence = meanAc > 0 ? acMax / meanAc : 0;

    if (confidence > 1.28) {{
      for (const [r, w] of ratios) {{
        const cand = rawMs * r;
        if (cand >= 450 && cand <= 780) {{
          const centerBonus = 1 - Math.abs(cand - 635) / 500;
          const sc = w * centerBonus;
          if (sc > bestScore) {{ bestScore = sc; foldedMs = cand; }}
        }}
      }}
    }} else {{
      // Low confidence fallback: median pause length * 0.9, else 700 ms
      const pauses = [];
      let curPause = 0;
      for (let i = 0; i < nFrames; i++) {{
        if (envDb[i] <= activeThresh) curPause++;
        else {{
          if (curPause >= 30 && curPause <= 400) pauses.push(curPause * 5);
          curPause = 0;
        }}
      }}
      if (pauses.length >= 3) {{
        pauses.sort((a,b)=>a-b);
        foldedMs = clamp(pauses[Math.floor(pauses.length/2)] * 0.9, 450, 780);
      }} else {{
        foldedMs = 700;
      }}
    }}

    // Save undo snapshot
    state.autoEchoUndo = {{
      elevel: state.elevel, fback: state.fback, dtime: state.dtime,
      modeIdx: state.modeIdx, fxOn: state.fxOn, pingPong: state.pingPong,
      fx: clone(state.fx)
    }};

    // Select target mode per spec
    let targetModeName = '800 ms';
    if (state.pedal.id === 'DD-3T') targetModeName = 'L 800ms';
    else if (state.pedal.id === 'DD-8') targetModeName = 'TAPE';
    const mIdx = state.pedal.modes.findIndex(m => m.name === targetModeName);
    if (mIdx >= 0) state.modeIdx = mIdx;

    const ePct = Math.round(clamp(53 - duty * 8, 45, 53));
    const fPct = Math.round(clamp(41 - duty * 6, 35, 41));
    state.elevel = ePct / 100;
    state.fback = fPct / 100;
    state.dtime = secToDTime(foldedMs / 1000, currentMode());
    state.fxOn = true;

    // Auto-enable Gate, Comp, EQ3-M
    state.fx.gate.on = true;
    state.fx.gate.threshold = Math.round(clamp(noiseFloorDb + 8, -90, 0) * 10) / 10;
    state.fx.gate.attack = 5;
    state.fx.gate.release = 250;

    state.fx.comp.on = true;
    state.fx.comp.threshold = -22;
    state.fx.comp.ratio = 3;
    state.fx.comp.attack = 12;
    state.fx.comp.release = 200;
    state.fx.comp.knee = 10;
    state.fx.comp.makeup = 3;

    state.fx.eq3m.on = true;
    state.fx.eq3m.low = 1.5;
    state.fx.eq3m.mid = 1.0;
    state.fx.eq3m.sweep = Math.round(200 * Math.pow(25, 0.4));
    state.fx.eq3m.high = -1.5;

    updatePedalUI();
    syncAllGraphs();

    const bpm = Math.round(60000 / foldedMs);
    const msRounded = Math.round(foldedMs);
    state.autoEchoResult = {{ ePct, fPct, msRounded, bpm, mode: currentMode().name, noiseFloorDb: Math.round(noiseFloorDb), dutyPct: Math.round(duty*100) }};

    // Start playing
    ensureFileAudio();
    document.getElementById('audio-el').play().catch(()=>{{}});
    renderAutoEchoResult();
  }} catch(err) {{
    openModal(`
      <div class="mhead"><div class="mtitle">Auto Echo</div><button class="mclose" onclick="closeModal()">×</button></div>
      <div class="mbody"><div class="empty-msg">Analysis failed: ${{err.message || err}}</div></div>
      <div class="mfoot"><button class="mbtn mbtn-pri" onclick="closeModal()">Done</button></div>
    `);
  }}
}}

function renderAutoEchoResult() {{
  const r = state.autoEchoResult;
  if (!r) return;
  openModal(`
    <div class="mhead">
      <div class="mtitle">Auto Echo Result</div>
      <button class="mclose" onclick="closeModal()">×</button>
    </div>
    <div class="mbody">
      <div class="ae-grid">
        <div class="ae-stat"><div class="ae-stat-k">E.LEVEL</div><div class="ae-stat-v">${{r.ePct}}%</div></div>
        <div class="ae-stat"><div class="ae-stat-k">F.BACK</div><div class="ae-stat-v">${{r.fPct}}%</div></div>
        <div class="ae-stat"><div class="ae-stat-k">D.TIME</div><div class="ae-stat-v">${{r.msRounded}} ms</div></div>
        <div class="ae-stat"><div class="ae-stat-k">MODE</div><div class="ae-stat-v">${{r.mode}}</div></div>
      </div>
      <ul class="ae-bullets">
        <li>Tempo found: about <b>${{r.bpm}} BPM</b> (beat ${{r.msRounded}} ms). Echo set on the beat.</li>
        <li>Voice activity: ${{r.dutyPct}}% · Noise floor: ${{r.noiseFloorDb}} dB.</li>
        <li>Enabled Noise Gate, Compressor, and EQ3-M for clean vocals.</li>
      </ul>
      <button class="pbtn pbtn-pp ${{state.pingPong?'on':''}}" onclick="togglePingPong();renderAutoEchoResult()">
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 16l-4-4 4-4"/><path d="M17 8l4 4-4 4"/><path d="M3 12h18"/></svg>
        PING PONG: ${{state.pingPong?'ON':'OFF'}}
      </button>
    </div>
    <div class="mfoot">
      <button class="mbtn mbtn-danger" onclick="undoAutoEcho()">Undo</button>
      <button class="mbtn mbtn-pri" onclick="closeModal()">Done</button>
    </div>
  `);
}}

function undoAutoEcho() {{
  const u = state.autoEchoUndo;
  if (!u) return;
  state.elevel = u.elevel; state.fback = u.fback; state.dtime = u.dtime;
  state.modeIdx = u.modeIdx; state.fxOn = u.fxOn; state.pingPong = u.pingPong;
  state.fx = clone(u.fx);
  updatePedalUI();
  syncAllGraphs();
  showToast('Auto Echo undone');
  closeModal();
}}

// =========================================================================
// 12. SETTINGS PANEL (Latency Fix + Sound Levels dB)
// =========================================================================
function getLatRating(ms) {{
  if (ms === null || ms === undefined) return {{ label:'Not tested', bg:'#273043', fg:'#cbd5e1' }};
  if (ms < 40)  return {{ label:'Excellent',  bg:'rgba(34,197,94,0.2)',  fg:'#4ade80' }};
  if (ms < 80)  return {{ label:'Very good',  bg:'rgba(132,204,22,0.2)', fg:'#a3e635' }};
  if (ms < 120) return {{ label:'Good',       bg:'rgba(234,179,8,0.2)',  fg:'#facc15' }};
  if (ms < 200) return {{ label:'Fair',       bg:'rgba(249,115,22,0.2)', fg:'#fb923c' }};
  return {{ label:'High delay', bg:'rgba(239,68,68,0.2)', fg:'#f87171' }};
}}

function openSettings() {{
  const s = state.settings;
  const rat = getLatRating(s.lastLatencyMs);
  const latTxt = s.lastLatencyMs === null ? '--' : s.lastLatencyMs + ' ms';
  const markerPct = s.lastLatencyMs === null ? 0 : clamp((s.lastLatencyMs / 300) * 100, 0, 100);

  openModal(`
    <div class="mhead">
      <div class="mtitle">
        <span style="width:28px;height:28px;border-radius:8px;background:linear-gradient(135deg,#0d9488,#6366f1);display:flex;align-items:center;justify-content:center">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4"/></svg>
        </span>
        Settings
      </div>
      <button class="mclose" onclick="closeModal()">×</button>
    </div>
    <div class="mbody">
      <div class="set-card">
        <div class="set-title">LATENCY FIX</div>
        <div class="lat-top">
          <div class="lat-num" id="lat-num">${{latTxt}}</div>
          <div class="lat-tag" id="lat-tag" style="background:${{rat.bg}};color:${{rat.fg}}">${{rat.label}}</div>
        </div>
        <div class="lat-bar"><div class="lat-marker" id="lat-marker" style="left:${{markerPct}}%"></div></div>
        <div class="lat-ticks"><span>0</span><span>100</span><span>200</span><span>300+</span></div>

        <div class="seg-row">
          <button class="mode-card ${{!s.advMode?'on':''}}" onclick="setAutoLatencyDefaults()">
            <b>Auto</b><span>Fastest safe defaults</span>
          </button>
          <button class="mode-card ${{s.advMode?'on':''}}" onclick="state.settings.advMode=true;openSettings()">
            <b>Advanced</b><span>Manual tuning</span>
          </button>
        </div>

        <button class="mbtn mbtn-pri" id="btn-retest" onclick="retestLatency()">
          <span style="display:inline-flex;align-items:center;gap:6px">
            <svg id="retest-ico" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M23 4v6h-6"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/></svg>
            Retest latency
          </span>
        </button>

        ${{s.advMode ? `
          <div style="display:flex;flex-direction:column;gap:8px;margin-top:4px">
            <div style="font-size:11px;font-weight:800;color:#94a3b8">Latency mode</div>
            <div class="seg-row3">
              <button class="seg-btn ${{s.latencyMode==='fastest'?'on':''}}" onclick="state.settings.latencyMode='fastest';openSettings()">Fastest</button>
              <button class="seg-btn ${{s.latencyMode==='balanced'?'on':''}}" onclick="state.settings.latencyMode='balanced';openSettings()">Balanced</button>
              <button class="seg-btn ${{s.latencyMode==='stable'?'on':''}}" onclick="state.settings.latencyMode='stable';openSettings()">Stable</button>
            </div>
            <div style="font-size:11px;font-weight:800;color:#94a3b8;margin-top:2px">Sample rate</div>
            <div class="seg-row3">
              <button class="seg-btn ${{s.sampleRate===0?'on':''}}" onclick="state.settings.sampleRate=0;openSettings()">Auto</button>
              <button class="seg-btn ${{s.sampleRate===48000?'on':''}}" onclick="state.settings.sampleRate=48000;openSettings()">48 kHz</button>
              <button class="seg-btn ${{s.sampleRate===44100?'on':''}}" onclick="state.settings.sampleRate=44100;openSettings()">44.1 kHz</button>
            </div>
            ${{sliderRow('Echo timing fix', s.echoOffsetMs+' ms', 's-off', 0, 150, 1, s.echoOffsetMs,
              "state.settings.echoOffsetMs=+this.value;document.getElementById('val-s-off').textContent=this.value+' ms';syncAllGraphs()")}}
            <div class="sw-row">
              <div class="sw-txt"><b>Clean voice</b><span>Noise suppression for live mic</span></div>
              <button class="tgl ${{s.cleanVoice?'on':''}}" onclick="state.settings.cleanVoice=!state.settings.cleanVoice;this.classList.toggle('on',state.settings.cleanVoice)"></button>
            </div>
            <div class="sw-row">
              <div class="sw-txt"><b>Phone noise/echo filters</b><span>OFF is fastest (adds delay when ON)</span></div>
              <button class="tgl ${{s.phoneFilters?'on':''}}" onclick="state.settings.phoneFilters=!state.settings.phoneFilters;this.classList.toggle('on',state.settings.phoneFilters)"></button>
            </div>
            <div class="sw-row">
              <div class="sw-txt"><b>Mono input</b><span>Single channel vocal mic input</span></div>
              <button class="tgl ${{s.monoInput?'on':''}}" onclick="state.settings.monoInput=!state.settings.monoInput;this.classList.toggle('on',state.settings.monoInput)"></button>
            </div>
          </div>
        ` : ''}}
      </div>

      <div class="set-card gold">
        <div class="set-title">SOUND LEVELS (dB)</div>
        ${{sliderRow('Volume', (s.volumeDb>=0?'+':'')+s.volumeDb+' dB', 'lv-v', -30, 6, 0.5, s.volumeDb,
          "state.settings.volumeDb=+this.value;document.getElementById('val-lv-v').textContent=(+this.value>=0?'+':'')+this.value+' dB';syncAllGraphs()")}}
        ${{sliderRow('Mic boost (live)', '+'+s.micBoostDb+' dB', 'lv-m', 0, 30, 0.5, s.micBoostDb,
          "state.settings.micBoostDb=+this.value;document.getElementById('val-lv-m').textContent='+'+this.value+' dB';syncAllGraphs()")}}
        ${{sliderRow('Output boost', '+'+s.outBoostDb+' dB', 'lv-o', 0, 24, 0.5, s.outBoostDb,
          "state.settings.outBoostDb=+this.value;document.getElementById('val-lv-o').textContent='+'+this.value+' dB';syncAllGraphs()")}}
        <button class="mbtn" onclick="state.settings.volumeDb=0;state.settings.micBoostDb=0;state.settings.outBoostDb=0;syncAllGraphs();openSettings()">Reset levels to 0 dB</button>
      </div>
    </div>
    <div class="mfoot">
      <button class="mbtn" onclick="closeModal()">Close</button>
      <button class="mbtn mbtn-pri" onclick="applySettings()">Apply</button>
    </div>
  `);
}}

function setAutoLatencyDefaults() {{
  const s = state.settings;
  s.advMode = false;
  s.latencyMode = 'fastest';
  s.sampleRate = 0;
  s.echoOffsetMs = 0;
  s.cleanVoice = true;
  s.phoneFilters = false;
  s.monoInput = true;
  syncAllGraphs();
  openSettings();
  showToast('Auto defaults applied');
}}

async function retestLatency() {{
  const ico = document.getElementById('retest-ico');
  if (ico) ico.classList.add('spin');
  try {{
    const AC = window.AudioContext || window.webkitAudioContext;
    const hint = state.settings.latencyMode === 'balanced' ? 'interactive'
      : state.settings.latencyMode === 'stable' ? 'playback' : 0;
    const opts = {{ latencyHint: hint }};
    if (state.settings.sampleRate > 0) opts.sampleRate = state.settings.sampleRate;
    const ctx = new AC(opts);
    if (ctx.state === 'suspended') await ctx.resume();
    await new Promise(r => setTimeout(r, 120));
    let ms = Math.round(((ctx.baseLatency || 0) + (ctx.outputLatency || 0)) * 1000);
    if (!ms || ms < 1) ms = state.settings.latencyMode === 'stable' ? 95 : state.settings.latencyMode === 'balanced' ? 48 : 26;
    await ctx.close();
    state.settings.lastLatencyMs = ms;
    const rat = getLatRating(ms);
    const numEl = document.getElementById('lat-num');
    const tagEl = document.getElementById('lat-tag');
    const mkEl = document.getElementById('lat-marker');
    if (numEl) numEl.textContent = ms + ' ms';
    if (tagEl) {{ tagEl.textContent = rat.label; tagEl.style.background = rat.bg; tagEl.style.color = rat.fg; }}
    if (mkEl) mkEl.style.left = clamp((ms / 300) * 100, 0, 100) + '%';
    showToast(`Latency: ${{ms}} ms (${{rat.label}})`);
  }} catch(e) {{
    showToast('Latency test failed');
  }} finally {{
    if (ico) ico.classList.remove('spin');
  }}
}}

async function applySettings() {{
  syncAllGraphs();
  if (state.liveOn) {{
    await stopLive();
    await startLive();
  }}
  closeModal();
  showToast('Settings applied');
}}

// Initialize Home Grid
renderHomeGrid();
updatePedalUI();
</script>
</body>
</html>
'''

out_root = 'DD_Series_Delay_APP.html'
out_asset = os.path.join('app', 'src', 'main', 'assets', 'DD_Series_Delay_APP.html')
with open(out_root, 'w', encoding='utf-8') as f:
    f.write(html_doc)
os.makedirs(os.path.dirname(out_asset), exist_ok=True)
shutil.copyfile(out_root, out_asset)
print(f"Generated {out_root} ({len(html_doc)} bytes) and copied to {out_asset}")
