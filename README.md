# Real-Time Anomaly Detection Dashboard

Self-directed full-stack anomaly detection pipeline that streams financial transactions in real time, scores them against a trained unsupervised model, and visualises results in a live dashboard. This was my first end-to-end project — previous work had been isolated to notebooks, standalone scripts, and tutorials. Building this forced every component to connect: the model had to serialise and load in a separate module, the API had to encode features identically to the training pipeline, and the frontend had to maintain a persistent WebSocket stream. Designed to demonstrate end-to-end ML deployment from data engineering through to frontend delivery.

## Pipeline Overview

Generated 1,000+ synthetic UK financial transactions with three injected anomaly types: unusual amounts (10x normal range), impossible travel (same user, different postcode within 10–30 minutes), and rapid frequency bursts (4–8 transactions from one user within 30 minutes). Normal transaction amounts range from £5–£5,000 across 8 UK postcodes with timestamps spanning January 2026.

Trained an Isolation Forest (scikit-learn) on four engineered features: transaction amount, label-encoded postcode, hour of day, and day of month. Set contamination parameter to 0.16 to match the actual anomaly distribution in the generated data. The model performs well on amount-based anomalies where values fall clearly outside the normal range, achieving reasonable separation on the amount feature alone. Location and frequency anomalies are present in the training data but the model struggles to detect them — each transaction is scored independently, meaning the model has no visibility into user-level patterns like time since last transaction or rolling transaction counts. This is a known limitation of the single-row feature approach.

Built a FastAPI backend serving both a `/predict` POST endpoint for individual transaction scoring and a `/stream` WebSocket endpoint for continuous real-time monitoring. The WebSocket generates random transactions (with a 10% chance of suspicious amounts between £10,000–£50,000), encodes features identically to the training pipeline, runs `model.predict()` on each, and pushes results to connected clients every 2 seconds. CORS middleware configured for frontend communication.

Developed a React frontend (Vite) that connects to the WebSocket on page load using `useEffect`, parses incoming JSON, and maintains transaction state with `useState`. The dashboard displays a live stats bar (total transactions, anomaly count, anomaly rate) tracked independently from the displayed list, which is capped at the 20 most recent transactions. Transactions are colour-coded — red background for flagged anomalies, green for normal — providing immediate visual identification.

## Project Structure

```
├── src/
│   ├── data_generator.py    # Transaction simulation with anomaly injection
│   ├── model.py             # Isolation Forest training and evaluation
│   ├── api.py               # FastAPI REST + WebSocket endpoints
│   └── streaming.py         # Random transaction generator for live demo
├── frontend/
│   └── src/
│       └── App.jsx          # React dashboard component
├── data/
│   ├── raw/                 # Generated transaction CSVs
│   └── processed/           # Serialised model (.pkl via joblib)
└── requirements.txt
```

## Tech Stack

- **Data Generation:** Python, Pandas, NumPy
- **Model:** scikit-learn (Isolation Forest), joblib for serialisation
- **Backend:** FastAPI, WebSocket streaming, Uvicorn, Pydantic
- **Frontend:** React 19, Vite, JavaScript (useState, useEffect hooks)

## Future Iterations

Engineer user-level features (time since last transaction, rolling transaction count per user, geographic distance between consecutive transactions) to enable detection of frequency and location-based anomalies. Experiment with alternative models such as autoencoders or LSTM networks that can capture sequential transaction patterns. Add time-series visualisation with Recharts, implement WebSocket reconnection handling on the frontend, and containerise with Docker for deployment.

