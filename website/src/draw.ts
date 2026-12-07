// Plan view and chart. Geometry uses the paper's capsule: radius r = 1, segment l = 2, so the cross width at rotation t is 2 cos(t) + 2.
const R = 1;
const L = 2;
const VIEW_W = 16;
const VIEW_H = 9;

function capsule(cx: number, cy: number, rotDeg: number, cls: string): string {
  return `<rect class="${cls}" x="${cx - R}" y="${cy - (L / 2 + R)}" width="${2 * R}" height="${L + 2 * R}" rx="${R}" transform="rotate(${rotDeg} ${cx} ${cy})"/>`;
}

function chevron(x: number, y: number, dir: 1 | -1): string {
  const d = 0.35 * dir;
  return `<path class="heading" d="M${x - d} ${y - 0.35} L${x + d} ${y} L${x - d} ${y + 0.35}"/>`;
}

// rotDeg null draws discs of radius l/2 + r. Each agent sits against its own wall, so any overlap shows at the centre line.
export function planSvg(width: number, rotDeg: number | null, rule: string): string {
  const cy = VIEW_H / 2;
  const top = cy - width / 2;
  const bottom = cy + width / 2;
  const half = rotDeg === null ? L / 2 + R : (L * Math.cos((rotDeg * Math.PI) / 180) + 2 * R) / 2;
  const ya = top + half;
  const yb = bottom - half;
  const agents = rotDeg === null
    ? `<circle class="agent-disc" cx="6.4" cy="${ya}" r="${L / 2 + R}"/><circle class="agent-disc" cx="9.6" cy="${yb}" r="${L / 2 + R}"/>`
    : capsule(6.4, ya, rotDeg, `agent-${rule}`) + capsule(9.6, yb, -rotDeg, `agent-${rule}`);
  return `<svg viewBox="0 0 ${VIEW_W} ${VIEW_H}" aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMid meet">
<rect class="floor" x="0" y="${top}" width="${VIEW_W}" height="${width}"/>
<line class="wall" x1="0" x2="${VIEW_W}" y1="${top}" y2="${top}"/><line class="wall" x1="0" x2="${VIEW_W}" y1="${bottom}" y2="${bottom}"/>
${agents}
<line class="centre" x1="0" x2="${VIEW_W}" y1="${cy}" y2="${cy}"/>
${chevron(3.6, ya, 1)}${chevron(12.4, yb, -1)}
</svg>`;
}

interface ChartEntry { width: string; rules: Record<string, { mean_peak_rotation_deg: string | null }> }

export function chartSvg(entries: ChartEntry[], selected: string): string {
  const x0 = 70, x1 = 530, yBase = 236, yTop = 36, maxDeg = 80;
  const xs = entries.map((_, i) => x0 + (i * (x1 - x0)) / Math.max(1, entries.length - 1));
  const y = (deg: number) => yBase - ((yBase - yTop) * deg) / maxDeg;
  const grid = [20, 40, 60, 80].map((g) => `<line class="grid" x1="40" x2="560" y1="${y(g)}" y2="${y(g)}"/>`).join("");
  const band = entries.map((e, i) => e.width === selected ? `<rect class="band" x="${xs[i] - 30}" y="${yTop - 20}" width="60" height="${yBase - yTop + 20}" rx="6"/>` : "").join("");
  const series = (rule: string, cls: string, dy: number) => {
    const pts = entries.map((e, i) => [xs[i], y(Number(e.rules[rule].mean_peak_rotation_deg))] as const);
    const line = `<polyline class="line ${cls}" points="${pts.map((p) => p.join(",")).join(" ")}"/>`;
    const dots = pts.map((p) => `<circle class="dot ${cls}" cx="${p[0]}" cy="${p[1]}" r="5"/>`).join("");
    const labels = entries.map((e, i) => `<text class="val ${cls}" x="${pts[i][0]}" y="${pts[i][1] + dy}" text-anchor="middle">${e.rules[rule].mean_peak_rotation_deg}°</text>`).join("");
    return line + dots + labels;
  };
  const xlabels = entries.map((e, i) => `<text class="tick${e.width === selected ? " tick-on" : ""}" x="${xs[i]}" y="${yBase + 30}" text-anchor="middle">${e.width}</text>`).join("");
  return `<svg viewBox="0 0 600 280" aria-hidden="true" focusable="false">
${band}${grid}<line class="axis" x1="40" x2="560" y1="${yBase}" y2="${yBase}"/>
<text class="tick" x="34" y="${yBase + 5}" text-anchor="end">0°</text>
${series("eq2", "s-eq2", 26)}${series("continuous", "s-cont", -14)}${xlabels}
</svg>`;
}
