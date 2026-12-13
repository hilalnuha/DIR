"""Delay Inflation Ratio (DIR): minimal example.

DIR_q = (Q_q - d_min) / Q_q, where Q_q is the q-quantile of the RTT samples
and d_min = min(min RTT, handshake RTT).
"""
import numpy as np


def dir_metric(rtt, rtt_hs=None, q=0.95):
    """Return DIR in [0, 1) for a list of RTT samples (any time unit)."""
    rtt = np.asarray(rtt, dtype=float)
    d_min = rtt.min() if rtt_hs is None else min(rtt.min(), rtt_hs)
    Q = np.quantile(rtt, q)
    return (Q - d_min) / Q


def jitter_rfc3550(rtt):
    """RFC 3550 interarrival jitter, for comparison."""
    J = 0.0
    for D in np.abs(np.diff(rtt)):
        J += (D - J) / 16
    return J


if __name__ == "__main__":
    A = [20.4, 23.1, 20.2, 24.6, 21.0, 20.8, 25.3, 20.1, 22.7, 21.8,
         20.6, 22.2, 24.1, 20.3, 21.5, 23.6, 20.9, 22.4, 21.2, 20.5]
    B = list(range(60, 100, 2))   # slowly growing queue
    C = [a + 580 for a in A]      # trace A on a long (satellite) path

    for name, rtt, hs in [("A", A, 20.0), ("B", B, 20.0), ("C", C, 600.0)]:
        print(f"Trace {name}: DIR = {dir_metric(rtt, hs):.4f}, "
              f"jitter = {jitter_rfc3550(rtt):.3f} ms")
