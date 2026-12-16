# EcoTwin: Reinforcement Learning for Urban Carbon Dispersal

## Problem Statement

Standard city traffic optimization algorithms are designed only to minimize vehicle wait times. They ignore the environmental impact of their decisions, which allows hazardous localized smog and CO2 to build up at major intersections.

## Solution

EcoTwin is a digital twin of a city grid in which a multi-objective Reinforcement Learning agent controls the traffic lights. The agent does not only keep cars moving. It also actively "flushes" and disperses pollution pockets, balancing commute times with atmospheric health.

## Use Case

An urban planner opens the EcoTwin dashboard and sees a simulated city grid. The map shows a heatmap of high carbon concentration ("smog clouds"). The active RL agent dynamically adjusts traffic light phases across the grid, reducing both congestion and localized pollution in real time.

## Key Modules

### 1. Simulation Environment (SUMO)
Simulation of Urban MObility runs the mock city grid and generates traffic and emissions data.

### 2. Reinforcement Learning Agent (Ray RLlib / OpenAI Gym)
A multi-objective RL agent trained with Proximal Policy Optimization (PPO) to control traffic lights. The SUMO environment is wrapped as a custom Gym environment. The reward function penalizes both vehicle wait time and localized CO2 build-up.

### 3. Data API (FastAPI and WebSockets)
Streams the live simulation state (vehicle positions, carbon levels, light states) to the client.

### 4. Cityscape Dashboard (React and Deck.gl / Leaflet)
A map-based UI that renders the live traffic simulation, carbon heatmaps and live metric charts (total CO2 emitted, average wait time).

## Tech Stack

| Area | Technologies |
|---|---|
| Simulation | SUMO |
| Machine Learning | Python, Ray RLlib, OpenAI Gym, PPO |
| Backend | FastAPI, WebSockets |
| Frontend | React, Deck.gl / Leaflet |
| Deployment | Docker |

## Development Plan

| Week | Backend and ML | Frontend |
|---|---|---|
| 1 | **Simulation setup:** configure SUMO, define a mock city grid, generate realistic traffic demand | **Map scaffolding:** build the React app, integrate Deck.gl or Leaflet, set up the base city grid view |
| 2 | **RL environment:** wrap SUMO in a custom Gym environment, define the reward function (wait time and localized CO2) | **Live render:** connect via WebSockets and render moving vehicles on the map |
| 3 | **Agent training:** train the PPO agent and tune hyperparameters to balance traffic flow and emissions | **Heatmap UI:** dynamic heatmap overlay showing carbon concentration pockets |
| 4 | **API and control:** the trained model controls live SUMO traffic lights, with optimized state broadcasting | **Refine and polish:** live charts (total CO2 emitted, average wait time) alongside the simulation |



