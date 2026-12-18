# EcoTwin – SUMO Simulation Documentation

## 1. Introduction

EcoTwin uses SUMO (Simulation of Urban MObility) as its planned traffic simulation engine. SUMO is an open-source traffic simulator that can model vehicle movement and traffic conditions on a road network.

## 2. Purpose of Simulation

The simulation environment is intended to represent an urban road network where traffic conditions and vehicle emissions can be observed.

The main objectives are:
- Simulate vehicle movement across a mock city grid.
- Generate traffic demand and vehicle routes.
- Observe traffic congestion and vehicle waiting times.
- Collect vehicle emission information.
- Provide simulation data for the Reinforcement Learning environment.

## 3. Simulation Workflow

The planned workflow includes:

1. Configure the SUMO simulation environment.
2. Define a mock urban road network.
3. Generate traffic demand and vehicle routes.
4. Run the simulation to observe vehicle movement.
5. Collect traffic and emission-related data.
6. Make simulation information available for further processing.

## 4. Simulation Data

The simulation is expected to provide information such as:

- Vehicle positions
- Vehicle movement
- Traffic signal states
- Vehicle waiting times
- Carbon emission levels

## 5. Role in EcoTwin

SUMO will act as the foundation for the project's traffic simulation. Its output is intended to support the Reinforcement Learning agent and the dashboard visualization.

## 6. Expected Outcome

The expected outcome is a simulated urban traffic environment that can provide traffic and emission data for developing and evaluating intelligent traffic signal control strategies.

*Note: This document describes the planned simulation setup. Actual implementation details should be added after the simulation is configured and tested.*
