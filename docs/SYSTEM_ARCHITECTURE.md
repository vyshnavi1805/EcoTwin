
# EcoTwin – System Architecture

## 1. Overview

EcoTwin follows a modular architecture that combines traffic simulation, Reinforcement Learning, backend communication, and an interactive dashboard.

The system is designed to simulate urban traffic conditions and explore how intelligent traffic signal control can balance traffic flow and carbon emissions.

## 2. Main Components

### 2.1 Simulation Environment – SUMO

SUMO (Simulation of Urban MObility) is planned as the traffic simulation engine. It will represent a mock city road network and generate traffic and vehicle emission data.

### 2.2 Reinforcement Learning Agent

The Reinforcement Learning component will use Ray RLlib and an OpenAI Gym-compatible environment. The agent is planned to learn traffic signal control strategies using a reward function that considers vehicle waiting time and carbon emissions.

### 2.3 Backend API – FastAPI and WebSockets

FastAPI will provide backend API services. WebSockets are planned to stream simulation information, including vehicle positions, carbon levels, and traffic signal states.

### 2.4 Dashboard – React and Deck.gl / Leaflet

The frontend will provide a map-based visualization of the simulated city. It is planned to display vehicle movement, traffic conditions, and carbon concentration heatmaps.

## 3. System Data Flow

The expected data flow is:

1. SUMO generates simulated traffic and emission data.
2. The Reinforcement Learning environment uses simulation information for agent training and decision-making.
3. The agent determines traffic signal control actions.
4. FastAPI and WebSockets provide simulation updates to the frontend.
5. The React dashboard visualizes traffic movement and carbon concentration.

## 4. Technology Stack

- Simulation: SUMO
- Reinforcement Learning: Ray RLlib, OpenAI Gym
- Backend: Python, FastAPI, WebSockets
- Frontend: React, Deck.gl / Leaflet

## 5. Expected Outcome

The architecture aims to connect traffic simulation, intelligent signal control, backend data streaming, and map-based visualization into one integrated urban traffic management system.
