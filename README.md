# 🐋 TAS — The Alpha Stream
**Real-time market audit & sentiment intelligence framework**

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![PM2](https://img.shields.io/badge/PM2-Process%20Manager-2B037A?style=flat-square&logo=pm2&logoColor=white)](https://pm2.keymetrics.io)
[![License](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey?style=flat-square)](LICENSE)

> *Audit the flow. Never predict the price.*

---

## 🛑 Non-Commercial Use Only

This project is licensed under **CC BY-NC 4.0**. You are free to share and adapt the material for personal, educational, or research purposes, but you **MAY NOT** use the material for commercial purposes, including but not limited to selling access to the signals, using it within a paid trading firm, or rebranding it as a commercial product.

---

## 📖 Project Overview

TAS is a **real-time capital flow monitoring and market sentiment auditing framework**. It is designed to capture institutional trading patterns, track large-scale capital movements, and produce structured intelligence reports delivered through automated notification pipelines.

### The TAS Standard
The system focuses exclusively on objective data, answering only three questions:
1. **Who** is buying or selling? (Whale-level order flow detection)
2. **How much** capital is moving? (Real-time turnover delta analysis)
3. **What** does market sentiment look like? (Gaussian-smoothed temperature scoring)

---

## 🏗️ Architecture

```text
TAS/
├── producer.py              # 📡 Scheduled full-market sentiment audits
├── main_whale_monitor.py    # 🐋 Real-time whale monitoring engine
├── scheduler.py             # ⏱️ Internal task orchestration dispatcher
├── monitor.py               # 🛡️ Fallback ingestion & resilience gateway
├── dispatcher.py            # 📱 Notification rendering engine (Feishu/Lark)
├── crypto_style_quant.py    # 🏦 Smart-money capital tracking logic
├── data/                    # 📂 SQLite storage & JSON snapshots
└── ecosystem.config.js      # 🚀 PM2 multi-process orchestration
```

---

## ⚙️ Core Modules

### 🐋 Whale Monitor — Dynamic Pulse Engine
The system adapts its polling frequency based on market phase to optimize signal-to-noise ratio:

| Market Phase | Interval | Purpose |
|:-------------|:---------|:--------|
| **Open / Close** | 60s | Capture institutional accumulation & closing auction |
| **Mid-Session** | 180s | Filter noise, reduce resource consumption |
| **Off-Market** | 600s | Heartbeat health check |

**Signal Indicators:**
- 🐋 **Whale**: Large-scale net inflow (Institutional accumulation)
- 🦈 **Shark**: Large-scale net outflow (Institutional distribution)
- ⚖️ **Balance**: Heavy two-sided confrontation (High volatility zone)

### 📊 Sentiment Producer — Four-Point Snapshot
TAS generates high-fidelity snapshots throughout the trading day:
- **07:55**: Pre-Market — Overnight global data digest.
- **11:40**: Midday — Morning session summary.
- **15:35**: Market Close — Full-day settlement review.
- **21:55**: Night — U.S. market opening & macro events (Mon–Fri only).

---

## 🛠️ Design Principles

- **Audit Over Prediction**: No forecasting. Only objective capital flow and sentiment data.
- **Cascade Fallback**: All data pipelines support multi-source failover. The intelligence stream never breaks.
- **Time-Slot Isolation**: Sequential task relays over parallel execution to preserve IP reputation and stability.
- **Low Entropy**: No dead code, no redundant modules, meaningful logs only.

---

## 🚀 Quick Start

### 1. Installation
```bash
git clone https://github.com/xuli82221-pixel/prin-TAS.git
cd TAS
pip install -r requirements.txt
```

### 2. Configuration
Copy the example environment file and fill in your credentials:
```bash
cp .env.example .env
```

### 3. Launch with PM2
```bash
pm2 start ecosystem.config.js
pm2 save
pm2 logs
```

---

## ⚖️ Disclaimer

TAS provides **objective market data analysis only**. Nothing in this system constitutes financial, investment, or trading advice. Users are solely responsible for their own decisions.

---
<div align="center">
**TAS** — Audit the flow. Never predict the price.
</div>
