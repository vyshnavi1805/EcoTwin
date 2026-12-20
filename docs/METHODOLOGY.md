# EcoTwin – Project Methodology

## 1. Introduction

EcoTwin follows a Reinforcement Learning (RL)-based approach to study and improve urban traffic conditions and carbon emission levels. The proposed methodology combines traffic simulation, environmental data collection, and intelligent decision-making.

## 2. Problem Understanding

Urban traffic congestion can increase vehicle waiting times and fuel consumption, contributing to higher carbon emissions.

EcoTwin aims to explore how intelligent traffic signal control strategies can help improve traffic flow and reduce emission levels in a simulated urban environment.

## 3. Proposed Methodology

The project methodology is divided into the following stages:

### Stage 1 – Urban Environment Setup

- Define a mock urban road network.
- Identify roads, intersections, and traffic signals.
- Prepare the environment for traffic simulation.

### Stage 2 – Traffic Simulation

- Use SUMO as the planned traffic simulation engine.
- Generate vehicle routes and traffic demand.
- Observe vehicle movement, waiting times, and traffic conditions.

### Stage 3 – Data Collection

Collect relevant simulation information, including:

- Vehicle positions and movement.
- Traffic signal states.
- Vehicle waiting times.
- Estimated carbon emission levels.

### Stage 4 – Reinforcement Learning

The proposed RL approach involves:

- Observing the current traffic environment.
- Selecting suitable traffic signal actions.
- Receiving feedback through a reward mechanism.
- Improving future decisions based on the learning process.

The exact state representation, action space, reward function, and RL algorithm will be documented once finalized in the implementation.

### Stage 5 – Performance Evaluation

The approach can be evaluated using indicators such as:

- Average vehicle waiting time.
- Traffic congestion.
- Vehicle throughput.
- Estimated carbon emissions.

### Stage 6 – Dashboard Visualization

The processed information is intended to be presented through the EcoTwin dashboard to help users understand traffic conditions and system performance.

## 4. Overall Workflow

1. Prepare the urban road network.
2. Configure the traffic simulation.
3. Generate traffic and collect simulation data.
4. Provide relevant information to the RL environment.
5. Evaluate traffic signal decisions.
6. Analyse traffic and emission-related performance.
7. Present results through the dashboard.

## 5. Expected Outcome

The proposed methodology aims to establish a simulation-based framework for exploring intelligent traffic signal control and understanding its potential impact on congestion and urban carbon emissions.

## 6. Current Development Status

This document describes the proposed project methodology. Details such as the selected RL algorithm, reward function, environment configuration, and experimental results should be updated according to the actual implementation.
