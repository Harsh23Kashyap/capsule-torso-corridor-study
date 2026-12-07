import "./base.css";
import "./style.css";
import { loadData, type StudyData } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { Playback, reducedMotion } from "./playback";
import { downloadJson } from "./export";
import { planSvg, chartSvg } from "./draw";

type Rule = "eq2" | "continuous" | "disc";
interface Cell { runs: number; deadlocks: number; mean_peak_rotation_deg: string | null; mean_travel_time_s: string | null; outcomes: string[] }
interface WidthEntry { width: string; rules: Record<Rule, Cell> }

const PREFS_KEY = "torso-crowds-prefs";
const RULES: Rule[] = ["eq2", "continuous", "disc"];

const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const playBtn = document.querySelector<HTMLButtonElement>("#play")!;
const playState = document.querySelector<HTMLElement>("#playstate")!;
const exportBtn = document.querySelector<HTMLButtonElement>("#export")!;
const widthBtns = [...document.querySelectorAll<HTMLButtonElement>("[data-width]")];

let data: StudyData | null = null;
let widths: WidthEntry[] = [];
let current = "6.0";
let playback: Playback | null = null;

function entry(w: string): WidthEntry {
  return widths.find((e) => e.width === w) ?? widths[0];
}

function select(w: string, save = true): void {
  current = w;
  const e = entry(w);
  for (const b of widthBtns) b.setAttribute("aria-pressed", String(b.dataset.width === w));
  for (const rule of RULES) {
    const cell = e.rules[rule];
    const lane = document.querySelector<HTMLElement>(`#lane-${rule}`)!;
    const passed = cell.runs - cell.deadlocks;
    lane.querySelector<HTMLElement>("[data-plan]")!.innerHTML = planSvg(Number(w), rule === "disc" ? null : Number(cell.mean_peak_rotation_deg), rule);
    lane.querySelector<HTMLElement>("[data-strip]")!.innerHTML = cell.outcomes.map((o) => `<span class="mark ${o}"></span>`).join("");
    lane.querySelector<HTMLElement>(".deadlocks")!.textContent = `${cell.deadlocks} of ${cell.runs} starts`;
    lane.querySelector<HTMLElement>(".rotation")!.textContent = cell.mean_peak_rotation_deg === null ? "none, discs do not turn" : `${cell.mean_peak_rotation_deg}°`;
    lane.querySelector<HTMLElement>(".travel")!.textContent = cell.mean_travel_time_s === null ? "no run passed" : `${cell.mean_travel_time_s} s over ${passed} runs`;
  }
  exportBtn.textContent = `Download width ${w} as JSON`;
  document.querySelector<HTMLElement>("#chart")!.innerHTML = chartSvg(widths, w);
  if (save) writePrefs(PREFS_KEY, { width: w });
}

function render(d: StudyData): void {
  widths = d.widths as WidthEntry[];
  const first = entry("6.0");
  document.querySelector<HTMLElement>("#hero-disc")!.innerHTML = planSvg(6, null, "disc");
  document.querySelector<HTMLElement>("#hero-capsule")!.innerHTML = planSvg(6, Number(first.rules.continuous.mean_peak_rotation_deg), "continuous");
  const saved = readPrefs(PREFS_KEY, { width: "6.0" }).width;
  select(widths.some((e) => e.width === saved) ? saved : "6.0", false);
  if (!playback) {
    playback = new Playback(widths.length, 1200, (i) => select(widths[i].width), (s) => {
      playState.textContent = s === "playing" ? "playing" : s === "paused" ? "paused" : "stopped at the last width";
      playBtn.textContent = s === "playing" ? "Pause" : "Step through widths";
    });
  }
}

async function start(): Promise<void> {
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    data = await loadData();
    if (!Array.isArray(data.widths)) throw new Error("unexpected data shape");
    render(data);
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

for (const b of widthBtns) {
  b.addEventListener("click", () => { playback?.pause(); select(b.dataset.width!); });
  b.addEventListener("keydown", (ev) => {
    const step = ev.key === "ArrowRight" ? 1 : ev.key === "ArrowLeft" ? -1 : 0;
    if (!step) return;
    const i = (widthBtns.indexOf(b) + step + widthBtns.length) % widthBtns.length;
    widthBtns[i].focus();
    widthBtns[i].click();
  });
}

function syncMotion(): void { playBtn.hidden = reducedMotion.matches; playState.hidden = reducedMotion.matches; }
reducedMotion.addEventListener("change", syncMotion);
syncMotion();

playBtn.addEventListener("click", () => {
  if (!playback) return;
  if (playBtn.textContent === "Pause") { playback.pause(); return; }
  const i = widths.findIndex((e) => e.width === current);
  playback.jump(i >= widths.length - 1 ? 0 : i);
  playback.play();
});

exportBtn.addEventListener("click", () => {
  if (!data) return;
  const e = entry(current);
  downloadJson(`torso-corridor-width-${current}.json`, { kind: "torso-corridor-width", width: e.width, rules: e.rules }, data, ["C4", "C5", "C7", "C8"]);
});

document.querySelector("#open-example")!.addEventListener("click", () => {
  if (widths.length) select("6.0");
  const h = document.querySelector<HTMLElement>("#inspect")!;
  h.scrollIntoView({ behavior: reducedMotion.matches ? "auto" : "smooth", block: "start" });
  h.focus({ preventScroll: true });
});

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
