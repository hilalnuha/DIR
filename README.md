# Delay Inflation Ratio (DIR)

DIR is a passive, bounded, and dimensionless metric for TCP queueing delay. It is the fraction of the tail round-trip time (RTT) caused by queueing:

DIR_q = (Q_q − d_min) / Q_q

where Q_q is the q-quantile of the RTT samples (default q = 0.95) and d_min is the smaller of the minimum RTT and the TCP handshake RTT.

## Usage

```python
from dir_calc import dir_metric

rtt = [20.4, 23.1, 20.2, 24.6, 21.0, 20.8, 25.3, 20.1, 22.7, 21.8]  # ms
print(dir_metric(rtt, rtt_hs=20.0))   # handshake RTT = 20 ms
```

Run `python dir_calc.py` to reproduce the hand-calculation example of the paper (Traces A, B, and C).

## Citation

If you use DIR or this code, please cite:

H. H. Nuha, A. Q. Istiqfarri, and K. Sofi, "Delay Inflation Ratio (DIR): A Passive Metric for TCP Queueing Delay," *International Journal of Wireless and Microwave Technologies (IJWMT)*, 2026.

```bibtex
@article{nuha2026dir,
  author  = {Hilal Hudan Nuha and Ayu Qatrunnada Istiqfarri and Khalis Sofi},
  title   = {Delay Inflation Ratio ({DIR}): A Passive Metric for {TCP} Queueing Delay},
  journal = {International Journal of Wireless and Microwave Technologies},
  year    = {2026}
}
```
