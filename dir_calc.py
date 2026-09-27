import numpy as np

hs = 20.0  # handshake RTT (ms)
A = [20.4, 23.1, 20.2, 24.6, 21.0, 20.8, 25.3, 20.1, 22.7, 21.8,
     20.6, 22.2, 24.1, 20.3, 21.5, 23.6, 20.9, 22.4, 21.2, 20.5]  # no standing queue
B = list(range(60, 100, 2))                                       # slowly growing queue
C = [a + 580 for a in A]                                          # trace A on a GEO path
hsC = hs + 580


def jitter_steps(d):
    J, out = 0.0, []
    for x in np.abs(np.diff(d)):
        J += (x - J) / 16
        out.append(J)
    return out


def quantile_steps(d, q=0.95):
    s = sorted(d)
    n = len(s)
    h = (n - 1) * q + 1
    k = int(np.floor(h))
    Q = s[k - 1] + (h - k) * (s[k] - s[k - 1])
    return s, h, k, Q


for name, d, h0 in [("A", A, hs), ("B", B, hs), ("C", C, hsC)]:
    s, h, k, Q = quantile_steps(d)
    assert abs(Q - np.quantile(d, 0.95)) < 1e-9
    dmin = min(min(d), h0)
    J = jitter_steps(d)
    print(f"Trace {name}: sorted={s}")
    print(f"  h={h:.2f}, x_({k})={s[k-1]}, x_({k+1})={s[k]}, Q95={Q:.4f}")
    r = int(np.ceil(0.95 * len(d)))
    Qn = s[r - 1]
    assert Qn == np.quantile(d, 0.95, method="inverted_cdf")
    dmn = min(min(d), h0)
    print(f"  nearest rank: k=ceil(0.95*{len(d)})={r}, Q95={Qn}, "
          f"Delta={Qn-dmn:.4f}, DIR={(Qn-dmn)/Qn:.4f}")
    print(f"  mean={np.mean(d):.4f}, dmin={dmin}, Delta={Q-dmin:.4f}, "
          f"DIR={(Q-dmin)/Q:.4f}, flow-only DIR={(Q-min(d))/Q:.4f}")
    print(f"  |D|={[round(x, 2) for x in np.abs(np.diff(d))]}")
    print(f"  J steps={[round(x, 4) for x in J]}")

# closed-form example (Fig. 1 setting)
rho, mu, d0, q = 0.8, 1000.0, 20.0, 0.95
tq = np.log(rho / (1 - q)) / (mu * (1 - rho)) * 1e3
print(f"closed form: ln(16)={np.log(16):.4f}, tq={tq:.4f} ms, "
      f"Q={d0+tq:.4f}, DIR={tq/(d0+tq):.4f}")
