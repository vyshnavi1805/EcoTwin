# EcoTwin: Week 2

## RL environment
`rl/EcoTwin_Week2_RL_Env.ipynb` (Google Colab, Runtime > Run all).

## Live dashboard
Use two terminals, both starting from the repository folder.

Terminal 1, the data API (first time only: create the environment and install):

    cd backend
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn server:app --port 8000

Later runs: `cd backend && source .venv/bin/activate && uvicorn server:app --port 8000`

Terminal 2, the map:

    cd frontend
    npm install
    npm run dev

Open the URL that Vite prints.

The stream runs at 5x real time and restarts after one simulated hour. It uses SUMO's
fixed-time signals; the RL agent takes over control in Week 4.
The latest raw vehicle and emissions data is also at http://127.0.0.1:8000/state.
