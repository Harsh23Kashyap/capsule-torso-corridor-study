"""Two-agent corridor simulation of capsule (torso) and disc agents, reimplemented from
Talukdar and Weiss 2025, Section 3 (Eq. 1 to 6) and Table 1. Values the paper does not give
are the declared choices in DEFAULTS and are listed in BASELINE_FIDELITY.md."""
import math
from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Params:
    dt: float = 0.03            # Table 1
    radius: float = 1.0         # Table 1 capsule radius r
    length: float = 2.0         # Table 1 capsule segment length l
    s_forward: float = 0.8      # Table 1 preferred speed
    s_side: float = 0.6         # declared: not in the paper
    alpha: float = 0.3          # declared: Eq. 1 blend, not in the paper
    k_short: float = 1.0        # Table 1
    k_personal: float = 0.025   # Table 1 gives 0.005 to 0.045; midpoint
    d_personal: float = 0.1     # declared d_th
    k_long: float = 0.15        # Table 1
    tau0: float = 3.0           # declared, seconds
    tau_max: float = 5.0        # declared horizon for the long-range constraint, seconds
    rot_cap_deg: float = 2.0    # declared r_f, degrees per step
    capsule: bool = True        # False: disc of radius l/2 + r, no rotation
    rotation_rule: str = "eq2"  # "eq2": arccos(c/(2r+l)) as printed; "continuous": arccos((c-2r)/l)
    half_run: float = 5.0       # declared: start at x = -5 and +5, goals mirrored
    t_max: float = 40.0         # declared: no arrival by then counts as deadlock


DEFAULTS = Params()


def _rot(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def _closest_segments(p1, q1, p2, q2):
    """Closest points between segments p1q1 and p2q2 (Ericson, Real-Time Collision Detection 5.1.9)."""
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, f = d1 @ d1, d2 @ d2, d2 @ r
    eps = 1e-12
    if a <= eps and e <= eps:
        return p1, p2
    if a <= eps:
        s, t = 0.0, min(max(f / e, 0.0), 1.0)
    else:
        c = d1 @ r
        if e <= eps:
            s, t = min(max(-c / a, 0.0), 1.0), 0.0
        else:
            b = d1 @ d2
            den = a * e - b * b
            s = min(max((b * f - c * e) / den, 0.0), 1.0) if den > eps else 0.0
            t = (b * s + f) / e
            if t < 0.0:
                t, s = 0.0, min(max(-c / a, 0.0), 1.0)
            elif t > 1.0:
                t, s = 1.0, min(max((b - c) / a, 0.0), 1.0)
    return p1 + d1 * s, p2 + d2 * t


class Sim:
    def __init__(self, width, p=DEFAULTS, y_offsets=(0.0, 0.0), x_offsets=(0.0, 0.0)):
        self.p = p
        self.w = width
        self.r = p.radius if p.capsule else p.length / 2 + p.radius
        self.l = p.length if p.capsule else 0.0
        lane = width / 4.0
        self.x = np.array([[-p.half_run + x_offsets[0], lane + y_offsets[0]],
                           [p.half_run + x_offsets[1], -lane + y_offsets[1]]])
        self.goal = np.array([[p.half_run, self.x[0, 1]], [-p.half_run, self.x[1, 1]]])
        self.v = np.zeros((2, 2))
        self.theta = np.zeros(2)
        self.arrive = [None, None]
        self.peak_theta = np.zeros(2)
        self.contacts = 0
        self.t = 0.0

    def heading(self, i):
        d = self.goal[i] - self.x[i]
        n = np.linalg.norm(d)
        return d / n if n > 1e-9 else np.array([1.0 if i == 0 else -1.0, 0.0])

    def endpoints(self, i, x=None):
        x = self.x[i] if x is None else x
        seg = _rot(self.heading(i), self.theta[i] + math.pi / 2) * (self.l / 2)
        return x - seg, x + seg

    def clearance(self, i):
        """c = c1 + c2 measured across the heading at the look-ahead point x + (l + 2r) h (Section 3.2)."""
        h = self.heading(i)
        n = np.array([-h[1], h[0]])
        ahead = self.l + 2 * self.r
        q = self.x[i] + ahead * h
        sides = [math.inf, math.inf]
        for wall_y in (self.w / 2, -self.w / 2):
            if abs(n[1]) > 1e-9:
                t = (wall_y - q[1]) / n[1]
                sides[0 if t > 0 else 1] = min(sides[0 if t > 0 else 1], abs(t))
        j = 1 - i
        rel = self.x[j] - self.x[i]
        if -self.r <= rel @ h <= ahead + self.l / 2 + self.r:
            a, b = self.endpoints(j)
            seg = b - a
            half = self.r + 0.5 * abs(seg @ n)
            d = (self.x[j] - q) @ n
            side = 0 if d > 0 else 1
            sides[side] = min(sides[side], max(abs(d) - half, 0.0))
        return sides[0] + sides[1]

    def target_rotation(self, c):
        """Eq. 2. The continuous rule keeps Eq. 2's end cases and picks the smallest rotation whose
        cross width 2r + l cos(theta) fits in c."""
        full = 2 * self.r + self.l
        if c >= full:
            return 0.0
        if c <= 2 * self.r:
            return math.pi / 2
        if self.p.rotation_rule == "continuous":
            return math.acos((c - 2 * self.r) / self.l)
        return math.acos(c / full)

    def _pair(self, xs):
        a0, a1 = self.endpoints(0, xs[0])
        b0, b1 = self.endpoints(1, xs[1])
        return _closest_segments(a0, a1, b0, b1)

    def _push_pair(self, xs, gap, k):
        pa, pb = self._pair(xs)
        d = pa - pb
        dist = np.linalg.norm(d)
        c = dist - gap
        if c < 0 and dist > 1e-9:
            corr = 0.5 * k * c * d / dist
            xs[0] -= corr
            xs[1] += corr
            return True
        return False

    def _long_range(self, xs):
        """Eq. 6: disc time to collision between the closest capsule points, corrected at tau_hat."""
        pa, pb = self._pair(xs)
        rel_x = pa - pb
        rel_v = self.v[0] - self.v[1]
        rad = 2 * self.r
        a = rel_v @ rel_v
        b = rel_x @ rel_v
        c = rel_x @ rel_x - rad * rad
        disc = b * b - a * c
        if a < 1e-9 or disc <= 0 or b >= 0:
            return
        tau = (-b - math.sqrt(disc)) / a
        if not (0 < tau < self.p.tau_max):
            return
        tau_hat = tau + self.p.dt
        fa, fb = pa + tau_hat * self.v[0], pb + tau_hat * self.v[1]
        d = fa - fb
        dist = np.linalg.norm(d)
        pen = dist - rad
        if pen < 0 and dist > 1e-9:
            corr = 0.5 * self.p.k_long * math.exp(-tau_hat ** 2 / self.p.tau0) * pen * d / dist
            xs[0] -= corr
            xs[1] += corr

    def _walls(self, xs):
        for i in range(2):
            for e in self.endpoints(i, xs[i]):
                top = e[1] + self.r - self.w / 2
                bot = -self.w / 2 - (e[1] - self.r)
                if top > 0:
                    xs[i][1] -= top
                if bot > 0:
                    xs[i][1] += bot

    def step(self):
        p = self.p
        for i in range(2):
            if self.p.capsule:
                tgt = self.target_rotation(self.clearance(i))
                cap = math.radians(p.rot_cap_deg)
                self.theta[i] += max(-cap, min(cap, tgt - self.theta[i]))
                self.peak_theta[i] = max(self.peak_theta[i], abs(self.theta[i]))
            frac = abs(self.theta[i]) / (math.pi / 2)
            speed = p.s_forward + frac * (p.s_side - p.s_forward)
            v_pref = speed * self.heading(i) if self.arrive[i] is None else np.zeros(2)
            self.v[i] = (1 - p.alpha) * v_pref + p.alpha * self.v[i]
        xs = self.x + p.dt * self.v
        self._long_range(xs)
        if self._push_pair(xs, 2 * self.r, p.k_short):
            self.contacts += 1
        self._push_pair(xs, 2 * self.r + p.d_personal, p.k_personal)
        self._walls(xs)
        self.v = (xs - self.x) / p.dt
        self.x = xs
        self.t += p.dt
        for i, sign in ((0, 1), (1, -1)):
            if self.arrive[i] is None and sign * (self.x[i][0] - self.goal[i][0]) >= 0:
                self.arrive[i] = self.t

    def run(self):
        while self.t < self.p.t_max and None in self.arrive:
            self.step()
        done = None not in self.arrive
        return {
            "width": self.w,
            "capsule": self.p.capsule,
            "rot_cap_deg": self.p.rot_cap_deg,
            "rotation_rule": self.p.rotation_rule,
            "deadlock": not done,
            "travel_time": float(np.mean(self.arrive)) if done else None,
            "peak_rotation_deg": float(np.degrees(self.peak_theta).mean()),
            "contact_steps": self.contacts,
        }


def run_one(width, seed=None, **overrides):
    p = replace(DEFAULTS, **overrides)
    if seed is None:
        return Sim(width, p).run()
    rng = np.random.default_rng(seed)
    yo = tuple(rng.uniform(-0.2, 0.2, 2))
    xo = tuple(rng.uniform(-0.2, 0.2, 2))
    out = Sim(width, p, y_offsets=yo, x_offsets=xo).run()
    out["seed"] = seed
    return out
