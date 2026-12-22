# EcoTwin – SUMO Simulation Workflow Documentation

## 1. Introduction

EcoTwin uses SUMO (Simulation of Urban MObility) to represent and study traffic conditions in an urban environment.

SUMO is an open-source traffic simulation tool that allows vehicles, roads, intersections, and traffic signals to be represented in a virtual environment.

It helps understand how traffic behaves under different conditions without requiring experiments on real roads.

## 2. Purpose of SUMO in EcoTwin

The main purpose of using SUMO in EcoTwin is to simulate urban traffic and study the impact of traffic management decisions.

The simulation is intended to help:

- Understand vehicle movement and traffic flow.
- Identify traffic congestion.
- Study vehicle waiting times.
- Observe changes in traffic conditions.
- Estimate traffic-related carbon emissions.
- Support the development of intelligent traffic management strategies.

## 3. Traffic Network

A traffic network represents the road structure used in the simulation.

It may include:

- **Roads:** Paths through which vehicles travel.
- **Intersections:** Points where two or more roads meet.
- **Traffic Signals:** Controls that manage vehicle movement at intersections.
- **Lanes:** Individual paths available for vehicles on a road.

These components help create a virtual representation of an urban traffic system.

## 4. Vehicle Simulation

SUMO represents vehicle movement within the traffic network.

Different vehicle parameters can be considered, such as:

- Vehicle speed.
- Vehicle position.
- Vehicle route.
- Vehicle movement.
- Vehicle waiting time.

By observing these parameters, the simulation can provide information about traffic flow and congestion.

## 5. Important Traffic Parameters

EcoTwin considers several traffic-related parameters for understanding urban traffic conditions.

| Parameter | Description |
|---|---|
| Traffic Density | Number of vehicles in a given road area. |
| Vehicle Speed | Speed at which vehicles move. |
| Waiting Time | Time vehicles spend waiting in traffic. |
| Traffic Flow | Movement of vehicles through roads. |
| Congestion | Level of traffic buildup. |
| Carbon Emissions | Estimated emissions produced by vehicles. |

These parameters can help evaluate traffic conditions and compare different traffic management strategies.

## 6. Simulation Workflow

The general SUMO simulation workflow can be understood through the following steps:

1. **Network Preparation:** Define the roads, lanes, and intersections.
2. **Vehicle Configuration:** Specify vehicle types, routes, and traffic demand.
3. **Simulation Setup:** Configure the simulation parameters.
4. **Simulation Execution:** Run the traffic simulation.
5. **Data Collection:** Observe vehicle movement, speed, waiting time, and traffic conditions.
6. **Result Analysis:** Analyse the collected information to understand traffic behaviour.

## 7. Integration with Reinforcement Learning

SUMO can provide a simulated traffic environment for the Reinforcement Learning (RL) component of EcoTwin.

The general interaction can work as follows:

1. The RL agent receives traffic information from the simulation.
2. The agent selects a traffic management action.
3. The simulation applies the selected action.
4. Traffic conditions change based on the action.
5. Updated information is provided to the agent.

This interaction can help the agent learn traffic management strategies through repeated simulation.

## 8. Role in Urban Carbon Management

Traffic congestion can increase vehicle waiting time and fuel consumption, which may contribute to higher carbon emissions.

EcoTwin aims to study the relationship between traffic conditions and carbon emissions through simulation.

The collected traffic
