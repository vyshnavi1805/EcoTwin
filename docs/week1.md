# EcoTwin: Week 1

## Backend (SUMO)
Open `simulation/EcoTwin_Week1.ipynb` in Google Colab and choose Runtime > Run all.
It builds the grid and demand, runs a 1-hour fixed-signal baseline and writes everything to `sim/`.

## Frontend (React + Deck.gl)
Needs Node.js 22.12 or newer.

    cd frontend
    npm install
    npm run dev

Open the URL that Vite prints (usually http://localhost:5173).
`public/network.geojson` is already included. Replace it if you change the grid.

The city is a mock grid on a plain background; its coordinates are placeholders.
