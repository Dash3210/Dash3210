<p align="center">
  <img src="./assets/banner.svg?v=5" alt="Daksh Shah — Machine learning engineer" width="100%">
</p>

Machine learning engineer working on computer vision, explainable AI, and production forecasting systems. First-Class Physics, then an MSc in Data Science & AI (Distinction). Focused on what breaks after a model ships: temporal data leakage, silent target drift, and CI gates that catch degradation before merge.

---

## Live system: gridcast

A containerised forecasting service for Great Britain's half-hourly **grid carbon intensity**: daily 48-hour forecasts, an automated CI accuracy gate, and a public scoreboard benchmarked against the National Energy System Operator (NESO).

[![CI](https://github.com/Dash3210/gridcast/actions/workflows/ci.yml/badge.svg)](https://github.com/Dash3210/gridcast/actions/workflows/ci.yml) [![Nightly](https://github.com/Dash3210/gridcast/actions/workflows/nightly.yml/badge.svg)](https://github.com/Dash3210/gridcast/actions/workflows/nightly.yml)

<!-- gridcast-live-start -->
- **62 days live (`2026-11-02` to `2027-01-02`):** `lgbm-v3` (3-hub wind/solar NWP + 3h generation mix) scores `21.54` gCO2/kWh live macro MAE (`n=1,177` settled periods) vs. `35.85` (`n=5,017`) for `persistence-v0` — and `22.64` vs. `26.33` (`+14.0%` skill) against verified at-issue NESO `/fw48h` snapshots (`n=829`). On the frozen 15-origin benchmark: `22.198` vs. `53.741` persistence (`75.0%` of the gap to `11.666` NESO closed). See the [live scoreboard](https://dash3210.github.io/gridcast/).
<!-- gridcast-live-end -->
- **Leakage tests with mutation checks:** Features are restricted to values available at the `00:00 Europe/London` issue instant with a 3-hour actuals lag, enforced by tests that fail when future rows are injected.
- **Proven CI accuracy gate:** [PR #1](https://github.com/Dash3210/gridcast/pull/1) submits a degraded feature set (`48.682` > `43.3379` gCO2/kWh threshold) where lint, typing, 337 unit tests, and Docker smoke checks pass, and CI fails specifically on `make eval`.

**[gridcast repository](https://github.com/Dash3210/gridcast)** · **[Live scoreboard](https://dash3210.github.io/gridcast/)** · **[Failing-gate PR #1](https://github.com/Dash3210/gridcast/pull/1)**

---

## Selected work

| Project | What it is | Stack |
|---|---|---|
| [gridcast](https://github.com/Dash3210/gridcast) | 48-hour GB carbon-intensity forecast API: CI accuracy gate, nightly dual-model scoreboard, non-root Docker | Python, FastAPI, LightGBM, Docker, GitHub Actions |
| [defectops](https://github.com/Dash3210/defectops) | Industrial visual defect detection & pixel-level anomaly localization over MVTec AD + VisA (`0.902` mean Clean AUROC on frozen `DINOv2PatchCore` vs. `0.887` `ResNet-18 PatchCore`, Platt scaling, isolated PyTorch-free ONNX CPU bench at `79.05 MB` RSS / `194.23 FPS`, 47 balanced FP/FN failures with thumbnails, [live report](https://dash3210.github.io/defectops/) & [failing-gate PR #1](https://github.com/Dash3210/defectops/pull/1)) | Python, PyTorch, DINOv2, ONNX Runtime, FastAPI, Docker, GitHub Actions |
| [regrag](https://github.com/Dash3210/regrag) | Citation-grounded RAG & evaluation harness over multi-year FIA Formula 1 regulations (`0.804` recall@5, `0.748` nDCG@10, `0.000` version confusion, `$0` extractive baseline, [live report](https://dash3210.github.io/regrag/) & [failing-gate PR #1](https://github.com/Dash3210/regrag/pull/1)) | Python, FastAPI, BM25, Dense/RRF, Cross-Encoder, Docker, GitHub Actions |
| [pike-textiles-cpq](https://github.com/Dash3210/pike-textiles-cpq) | Configure-Price-Quote (CPQ) decision support prototype for bespoke upholstery swatch books: decoupled rules/costing engines, live config sandbox, 96% test coverage, standalone Windows `.exe` ([live demo](https://pike-textiles-cpq.vercel.app)) | Python, FastAPI, Pydantic v2, PyInstaller, pytest |
| [Sports-Analytics](https://github.com/Dash3210/Sports-Analytics) | End-to-end CV pipeline over match footage: detection, tracking, pitch-line segmentation, jersey OCR, and a classical fallback for cross-sport domain shift | PyTorch, YOLOv11, ByteTrack, OpenCV, EasyOCR |
| [Cryptogame](https://github.com/Dash3210/Cryptogame) | Cross-platform cryptogram puzzle app: 12 subject archives, daily cipher, timed mode, coin economy, 24 test suites | React Native, TypeScript (strict), Jest |
| **Cricket outcome modelling** *(MSc dissertation)* | XGBoost, Random Forest, SVM, and Swin Transformer over ~38,000 deliveries with SHAP attribution | scikit-learn, XGBoost, PyTorch, SHAP |
| **Cricket sequence modelling** *(research, paper in prep)* | LSTM, BiLSTM, GRU, and CNN with attention pooling across 5/10/15-ball contexts against gradient-boosted baselines | PyTorch |
| **Medical image classification** | ResNet-18/50, DenseNet-121, and Swin benchmark on a 7-class white blood cell task (`85.62%` ResNet-18 test accuracy) | PyTorch |
| **FairRide** | On-chain ridesharing: real-time reverse auction in Solidity on 300ms blocks, built in seven hours at Monad Blitz London | Solidity, Monad |

---

## Engineering habits

- **Leakage checks before models:** Forecasting and evaluation pipelines start with a failing test for temporal or split leakage before features or training code land.
- **Guards verified by sabotage:** Every test guard or CI gate gets a negative control so passing for the wrong reason fails loudly.
- **Immutable evaluation fixtures:** Benchmarks pin their ground-truth split and artifact SHA-256 hashes so daily archive updates cannot move published numbers silently.

---

## Toolkit

`Python` / `PyTorch` / `OpenCV` / `YOLO` / `scikit-learn` / `XGBoost` / `LightGBM` / `SHAP` /
`FastAPI` / `Docker` / `GitHub Actions` / `SQL (MySQL)` / `MongoDB` /
`AWS (SageMaker, S3)` / `Power BI` / `TypeScript`

---

## Open to

**Machine Learning Engineer, Data Scientist, and Computer Vision Engineer** roles in London & across the UK.
Full right to work in the UK (Graduate Visa to Feb 2028, no sponsorship required).

[LinkedIn](https://www.linkedin.com/in/daksh-shah-ml) · dakshshah3210@gmail.com
