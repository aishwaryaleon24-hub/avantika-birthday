#  python -m streamlit run hbd.py
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Avantika's 9th Birthday!", page_icon="🦄", layout="centered"
)

# Pastel Unicorn Theme Styling
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffdde1 0%, #ee9ca7 50%, #e0c3fc 100%);
    }
    h1 {
        color: #6a0572 !important;
        text-align: center;
        font-family: 'Comic Sans MS', 'Chalkboard SE', sans-serif;
        text-shadow: 2px 2px 0px #ffffff;
        margin-bottom: 0px;
    }
    .subtitle {
        text-align: center;
        color: #4a0e4e;
        font-size: 1.15rem;
        font-weight: bold;
        margin-bottom: 12px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    "<h1>🦄 Happy 9th Birthday, Avantika! 🎂</h1>", unsafe_allow_html=True
)
st.markdown(
    "<div class='subtitle'>A special birthday game made just for you by"
    " Aishwarya & Anju ✨</div>",
    unsafe_allow_html=True,
)

app_html = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0;
    padding: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    background: transparent;
    font-family: 'Comic Sans MS', 'Chalkboard SE', sans-serif;
    touch-action: none;
  }
  #cardFrame {
    position: relative;
    width: 100%;
    max-width: 460px;
    min-height: 540px;
    border-radius: 26px;
    box-shadow: 0 14px 35px rgba(106, 5, 114, 0.3);
    overflow: hidden;
    border: 5px solid #ffffff;
    background: linear-gradient(180deg, #a18cd1 0%, #fbc2eb 100%);
  }
  canvas {
    display: block;
    width: 100%;
    height: 540px;
    cursor: pointer;
  }
  .screen {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(255, 255, 255, 0.92);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 24px;
    overflow-y: auto;
  }
  .hidden { display: none !important; }
  
  button.primary-btn {
    background: linear-gradient(45deg, #ff6b6b, #f06595, #cc5de8);
    color: white;
    border: none;
    padding: 14px 32px;
    font-size: 20px;
    font-weight: bold;
    border-radius: 50px;
    cursor: pointer;
    box-shadow: 0 6px 15px rgba(240, 101, 149, 0.45);
    font-family: inherit;
    margin-top: 16px;
    transition: transform 0.12s;
  }
  button.primary-btn:active { transform: scale(0.95); }

  h2 { color: #6a0572; margin: 6px 0; font-size: 25px; }
  p { color: #4a0e4e; font-size: 15.5px; margin: 6px 0; line-height: 1.45; }

  /* 9 Wishes Star Grid */
  #starGrid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    width: 100%;
    max-width: 320px;
    margin: 12px 0;
  }
  .star-btn {
    background: linear-gradient(135deg, #fff3bf, #ffe066);
    border: 3px solid #fcc419;
    border-radius: 18px;
    padding: 12px 6px;
    font-size: 26px;
    cursor: pointer;
    box-shadow: 0 4px 10px rgba(252, 196, 25, 0.35);
    transition: transform 0.15s, background 0.2s;
    font-family: inherit;
  }
  .star-btn:hover { transform: scale(1.06); }
  .star-btn.opened {
    background: linear-gradient(135deg, #f3d9fa, #eebefa);
    border-color: #ae3ec9;
    transform: scale(0.97);
  }
  #wishDisplay {
    min-height: 76px;
    width: 100%;
    background: #fff0f6;
    border: 2px dashed #f06595;
    border-radius: 16px;
    padding: 12px 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #6a0572;
    font-weight: bold;
    font-size: 15px;
    margin-top: 6px;
  }

  /* Final Letter */
  .letter-box {
    background: #fff9db;
    border: 3px solid #ffd43b;
    border-radius: 22px;
    padding: 24px 20px;
    margin: 14px 0;
    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
  }
</style>
</head>
<body>

<div id="cardFrame">
  <canvas id="gameCanvas" width="460" height="540"></canvas>

  <!-- SCREEN 1: START -->
  <div id="startScreen" class="screen">
    <div style="font-size: 62px;">🦄✨</div>
    <h2>Unicorn Treat Catcher</h2>
    <p>Hey <b>Avantika</b>! Catch <b>15 sweets</b> to unlock your<br><b>9 Wishes Jar</b> & a special birthday note!</p>
    <p style="font-size: 14px; color: #862e9c;">Slide your finger to move:<br>Catch 🍫 & 🍨 (+1) • Dodge 🥦 (-2)</p>
    <button class="primary-btn" onclick="startGame()">PLAY NOW! 🎮</button>
  </div>

  <!-- SCREEN 2: 9 WISHES FOR TURNING 9 -->
  <div id="wishesScreen" class="screen hidden">
    <div style="font-size: 36px;">✨🏺✨</div>
    <h2>9 Wishes for Turning 9!</h2>
    <p style="font-size: 14px;">Tap all <b>9 magic stars</b> to read your birthday wishes:</p>
    
    <div id="starGrid"></div>
    
    <div id="wishDisplay">Tap any glowing star above! 🌟</div>
    
    <button id="unlockLetterBtn" class="primary-btn hidden" onclick="showLetter()">Open Your Birthday Note 💌</button>
  </div>

  <!-- SCREEN 3: PERSONAL NOTE -->
  <div id="letterScreen" class="screen hidden">
    <div style="font-size: 48px;">🦄💖🎂</div>
    <h2>Happy 9th Birthday, Avantika!</h2>
    
    <div class="letter-box">
      <p style="font-size: 17px; color: #5f3dc4; margin: 0; line-height: 1.55;">
        "Happy 9th Birthday! We wanted to make something special just for you, so we coded this unicorn game from scratch. Have the best year ever—<br><br>
        <b>Your cousins, Aishwarya and Anju</b> 💕"
      </p>
    </div>

    <button class="primary-btn" style="padding: 12px 28px; font-size: 17px;" onclick="startGame()">Play Arcade Again 🔄</button>
  </div>
</div>

<script>
const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

const startScreen = document.getElementById("startScreen");
const wishesScreen = document.getElementById("wishesScreen");
const letterScreen = document.getElementById("letterScreen");
const starGrid = document.getElementById("starGrid");
const wishDisplay = document.getElementById("wishDisplay");
const unlockLetterBtn = document.getElementById("unlockLetterBtn");

// Web Audio Synthesizer for Sound Effects
const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
function playSound(type) {
  if (audioCtx.state === 'suspended') audioCtx.resume();
  const osc = audioCtx.createOscillator();
  const gain = audioCtx.createGain();
  osc.connect(gain);
  gain.connect(audioCtx.destination);

  if (type === 'good') {
    osc.type = 'sine';
    osc.frequency.setValueAtTime(523.25, audioCtx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(1046.5, audioCtx.currentTime + 0.14);
    gain.gain.setValueAtTime(0.18, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.14);
    osc.start(); osc.stop(audioCtx.currentTime + 0.14);
  } else if (type === 'bad') {
    osc.type = 'sawtooth';
    osc.frequency.setValueAtTime(160, audioCtx.currentTime);
    osc.frequency.linearRampToValueAtTime(85, audioCtx.currentTime + 0.25);
    gain.gain.setValueAtTime(0.18, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.25);
    osc.start(); osc.stop(audioCtx.currentTime + 0.25);
  } else if (type === 'star') {
    osc.type = 'triangle';
    osc.frequency.setValueAtTime(659.25, audioCtx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(1318.5, audioCtx.currentTime + 0.2);
    gain.gain.setValueAtTime(0.18, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.2);
    osc.start(); osc.stop(audioCtx.currentTime + 0.2);
  } else if (type === 'win') {
    const notes = [523.25, 659.25, 783.99, 1046.50];
    notes.forEach((freq, idx) => {
      const o = audioCtx.createOscillator();
      const g = audioCtx.createGain();
      o.connect(g); g.connect(audioCtx.destination);
      o.type = 'triangle';
      o.frequency.setValueAtTime(freq, audioCtx.currentTime + idx * 0.12);
      g.gain.setValueAtTime(0.2, audioCtx.currentTime + idx * 0.12);
      g.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + idx * 0.12 + 0.3);
      o.start(audioCtx.currentTime + idx * 0.12);
      o.stop(audioCtx.currentTime + idx * 0.12 + 0.3);
    });
  }
}

// 9 Wishes Data
const wishes = [
  "🌟 Wish #1: May you always stay curious and ask big, wonderful questions!",
  "🦄 Wish #2: May your imagination always be as magical as a unicorn!",
  "😂 Wish #3: May you laugh until your tummy hurts every single week!",
  "🍨 Wish #4: May you always get the biggest scoop of your favorite ice cream!",
  "🎨 Wish #5: May you always have fun creating, dreaming, and trying new things!",
  "🌈 Wish #6: Even on rainy days, may you always find your own rainbow!",
  "🚀 Wish #7: Be brave and proud of who you are—being 9 is going to be awesome!",
  "🍫 Wish #8: May your year be filled with sweet surprises and extra chocolate!",
  "💖 Wish #9: Always remember that Aishwarya and Anju are cheering for you!"
];

let openedStars = new Set();

function setupWishesJar() {
  openedStars.clear();
  unlockLetterBtn.classList.add("hidden");
  wishDisplay.innerHTML = "Tap any glowing star above! 🌟";
  starGrid.innerHTML = "";

  wishes.forEach((wishText, index) => {
    const btn = document.createElement("button");
    btn.className = "star-btn";
    btn.innerHTML = `⭐<div style="font-size:12px; color:#6a0572; font-weight:bold;">#${index + 1}</div>`;
    btn.onclick = () => {
      playSound('star');
      btn.classList.add("opened");
      btn.innerHTML = `💖<div style="font-size:12px; color:#6a0572; font-weight:bold;">#${index + 1}</div>`;
      wishDisplay.innerHTML = wishText;
      openedStars.add(index);
      if (openedStars.size === 9) {
        playSound('win');
        unlockLetterBtn.classList.remove("hidden");
      }
    };
    starGrid.appendChild(btn);
  });
}

function showLetter() {
  playSound('win');
  wishesScreen.classList.add("hidden");
  letterScreen.classList.remove("hidden");
}

// Arcade Game Logic
let score = 0;
let gameRunning = false;
let items = [];
let particles = [];
let unicorn = { x: 230, y: 465 };
const TARGET_SCORE = 15;

function moveUnicorn(clientX) {
  const rect = canvas.getBoundingClientRect();
  const scaleX = canvas.width / rect.width;
  let newX = (clientX - rect.left) * scaleX;
  unicorn.x = Math.max(38, Math.min(canvas.width - 38, newX));
}

canvas.addEventListener("mousemove", e => { if (gameRunning) moveUnicorn(e.clientX); });
canvas.addEventListener("touchmove", e => {
  e.preventDefault();
  if (gameRunning && e.touches.length > 0) moveUnicorn(e.touches[0].clientX);
}, { passive: false });

document.addEventListener("keydown", e => {
  if (!gameRunning) return;
  if (e.key === "ArrowLeft") unicorn.x = Math.max(38, unicorn.x - 32);
  if (e.key === "ArrowRight") unicorn.x = Math.min(canvas.width - 38, unicorn.x + 32);
});

function spawnItem() {
  const types = [
    { emoji: "🍫", good: true, speed: 3.6 },
    { emoji: "🍨", good: true, speed: 4.1 },
    { emoji: "🍦", good: true, speed: 3.9 },
    { emoji: "⭐", good: true, speed: 4.8 },
    { emoji: "🥦", good: false, speed: 4.3 }
  ];
  const pick = types[Math.floor(Math.random() * types.length)];
  items.push({
    x: Math.random() * (canvas.width - 70) + 35,
    y: -30,
    emoji: pick.emoji,
    good: pick.good,
    speed: pick.speed + (score * 0.12)
  });
}

function createBurst(x, y, emoji) {
  for (let i = 0; i < 6; i++) {
    particles.push({
      x: x, y: y,
      vx: (Math.random() - 0.5) * 6,
      vy: (Math.random() - 0.5) * 6,
      life: 24,
      emoji: emoji
    });
  }
}

function startGame() {
  score = 0;
  items = [];
  particles = [];
  gameRunning = true;
  startScreen.classList.add("hidden");
  wishesScreen.classList.add("hidden");
  letterScreen.classList.add("hidden");
  requestAnimationFrame(gameLoop);
}

let frameCount = 0;
function gameLoop() {
  if (!gameRunning) return;
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  // Clouds
  ctx.font = "42px Arial";
  ctx.fillStyle = "rgba(255,255,255,0.45)";
  ctx.fillText("☁️", 45, 90);
  ctx.fillText("☁️", 340, 150);

  // Score Pill
  ctx.fillStyle = "rgba(255, 255, 255, 0.9)";
  ctx.beginPath();
  ctx.roundRect(16, 16, 190, 42, 20);
  ctx.fill();
  ctx.fillStyle = "#6a0572";
  ctx.textAlign = "left";
  ctx.font = "bold 21px 'Comic Sans MS', sans-serif";
  ctx.fillText(`Sweets: ${score} / ${TARGET_SCORE}`, 32, 44);

  frameCount++;
  if (frameCount % 30 === 0) spawnItem();

  ctx.font = "42px Arial";
  ctx.textAlign = "center";
  for (let i = items.length - 1; i >= 0; i--) {
    let it = items[i];
    it.y += it.speed;
    ctx.fillText(it.emoji, it.x, it.y);

    if (Math.abs(it.x - unicorn.x) < 42 && Math.abs(it.y - unicorn.y) < 42) {
      if (it.good) {
        score++;
        playSound('good');
        createBurst(it.x, it.y, "✨");
      } else {
        score = Math.max(0, score - 2);
        playSound('bad');
        createBurst(it.x, it.y, "💥");
      }
      items.splice(i, 1);

      if (score >= TARGET_SCORE) {
        gameRunning = false;
        playSound('win');
        setupWishesJar();
        wishesScreen.classList.remove("hidden");
        return;
      }
      continue;
    }

    if (it.y > canvas.height + 40) items.splice(i, 1);
  }

  ctx.font = "20px Arial";
  for (let i = particles.length - 1; i >= 0; i--) {
    let p = particles[i];
    p.x += p.vx;
    p.y += p.vy;
    p.life--;
    ctx.fillText(p.emoji, p.x, p.y);
    if (p.life <= 0) particles.splice(i, 1);
  }

  ctx.font = "66px Arial";
  ctx.fillText("🦄", unicorn.x, unicorn.y + 20);

  requestAnimationFrame(gameLoop);
}
</script>
</body>
</html>
"""

components.html(app_html, height=570)