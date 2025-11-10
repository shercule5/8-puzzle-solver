const startInput = document.getElementById("start");
const goalInput  = document.getElementById("goal");
const solveBtn   = document.getElementById("solveBtn");
const playBtn    = document.getElementById("playBtn");
const pauseBtn   = document.getElementById("pauseBtn");
const resetBtn   = document.getElementById("resetBtn");
const statusMsg  = document.getElementById("status");
const cells = [...Array(9).keys()].map(i => document.getElementById(`c${i}`));

let states = [];
let idx = 0;
let timer = null;

function render(stateStr) {
  for (let i = 0; i < 9; i++) {
    const v = stateStr[i];
    cells[i].textContent = v === "0" ? "" : v;
    cells[i].classList.toggle("blank", v === "0");
  }
}

function validateState(s) {
  return /^[0-8]{9}$/.test(s) && new Set(s).size === 9;
}

async function solve() {
  const start = startInput.value.trim();
  const goal  = goalInput.value.trim();

  if (!validateState(start) || !validateState(goal)) {
    statusMsg.textContent = "Enter 9 unique digits (0-8). 0 is blank.";
    return;
  }

  statusMsg.textContent = "Solving...";
  playBtn.disabled = pauseBtn.disabled = resetBtn.disabled = true;

  try {
    const res = await fetch(`/api/solve?start=${encodeURIComponent(start)}&goal=${encodeURIComponent(goal)}`);
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "server error");

    states = data.states;
    idx = 0;
    render(states[0]);
    statusMsg.textContent = `Solved in ${states.length - 1} moves. Click Play to animate.`;
    playBtn.disabled = false;
    resetBtn.disabled = false;
  } catch (e) {
    statusMsg.textContent = e.message;
  }
}

function play() {
  if (!states || states.length === 0) return;
  playBtn.disabled = true;
  pauseBtn.disabled = false;

  if (idx >= states.length) idx = 0;
  render(states[idx]);

  timer = setInterval(() => {
    idx++;
    if (idx >= states.length) {
      clearInterval(timer);
      pauseBtn.disabled = true;
      playBtn.disabled = false;
      return;
    }
    render(states[idx]);
  }, 700);
}

function pause() {
  clearInterval(timer);
  pauseBtn.disabled = true;
  playBtn.disabled = false;
}

function reset() {
  clearInterval(timer);
  idx = 0;
  if (states && states.length) render(states[0]);
  pauseBtn.disabled = true;
  playBtn.disabled = states.length === 0;
}

solveBtn.addEventListener("click", solve);
playBtn.addEventListener("click", play);
pauseBtn.addEventListener("click", pause);
resetBtn.addEventListener("click", reset);

// initial blank board
render("000000000");
