# EcoTwin – Carbon Emission Monitoring Documentation

## 1. Introduction

Carbon emissions are an important environmental concern in urban areas. Vehicles release carbon dioxide (CO₂) and other pollutants during operation.

EcoTwin focuses on understanding the relationship between urban traffic conditions and carbon emissions. It aims to explore how intelligent traffic management can help reduce unnecessary vehicle waiting and improve traffic movement.

## 2. Relationship Between Traffic and Carbon Emissions

Traffic conditions can affect the amount of emissions produced by vehicles.

Some common situations that contribute to traffic-related emissions include:

- Heavy traffic congestion.
- Long vehicle waiting times.
- Frequent stopping and starting.
- Slow vehicle movement.
- Inefficient traffic signal management.

By improving traffic flow, it may be possible to reduce unnecessary fuel consumption and traffic-related emissions.

## 3. Important Emission Indicators

The following indicators can help understand traffic-related emissions:

### 3.1 Carbon Dioxide (CO₂)

CO₂ is a greenhouse gas released when vehicles burn fuel. Monitoring CO₂ emissions helps estimate the environmental impact of road traffic.

### 3.2 Nitrogen Oxides (NOx)

NOx refers to nitrogen oxide gases produced during fuel combustion. These gases contribute to air pollution.

### 3.3 Particulate Matter (PM)

Particulate matter consists of tiny particles released into the air. Vehicle activity can contribute to particulate pollution.

### 3.4 Fuel Consumption

Fuel consumption indicates how much fuel vehicles use during their journeys. It can help in understanding the relationship between vehicle movement and emissions.

## 4. Role of SUMO in Emission Monitoring

SUMO (Simulation of Urban MObility) is an open-source traffic simulation tool.

It can simulate vehicle movement and provide traffic-related information. Depending on the simulation configuration and available emission models, it can also estimate vehicle emissions.

In EcoTwin, SUMO can support:

- Simulating vehicle movement.
- Observing traffic conditions.
- Monitoring vehicle speed and waiting time.
- Estimating traffic-related emissions.
- Comparing different traffic scenarios.

## 5. Carbon Emission Monitoring Workflow

The general emission monitoring workflow can be explained through the following steps:

1. **Traffic Simulation:** Represent vehicle movement in a simulated road network.
2. **Data Collection:** Collect information about vehicle speed, movement, and waiting time.
3. **Emission Estimation:** Use available emission models to estimate vehicle emissions.
4. **Data Analysis:** Analyse the collected information to understand emission patterns.
5. **Result Evaluation:** Compare emission levels under different traffic conditions.

## 6. Integration with Reinforcement Learning

Reinforcement Learning can support emission-aware traffic management in EcoTwin.

The RL agent can observe traffic conditions and select suitable traffic management actions.

The general process includes:

1. The agent receives information about traffic conditions.
2. It selects an available traffic control action.
3. The simulation applies the selected action.
4. Updated traffic and emission information is collected.
5. A reward is provided based on the selected performance objectives.

The reward function can consider traffic congestion, vehicle waiting time, and estimated emissions.

This approach aims to help the agent learn traffic management strategies that balance traffic efficiency and environmental impact.

## 7. Benefits of Carbon Emission Monitoring

Carbon emission monitoring can help:

- Understand the environmental impact of urban traffic.
- Identify traffic conditions associated with higher emissions.
- Compare different traffic management strategies.
- Evaluate emission-related changes in simulation scenarios.
- Support sustainable urban mobility planning.

## 8. Challenges and Limitations

Some challenges related to carbon emission monitoring include:

- Accurate estimation of vehicle emissions.
- Differences in vehicle types and fuel consumption.
- Changes in traffic conditions.
- Availability and quality of simulation data.
- Balancing traffic efficiency and emission reduction.

Simulation-based emission values are estimates and may differ from actual real-world emission measurements.

## 9. Expected Outcomes

The carbon emission monitoring component of EcoTwin is intended to support:

- Understanding traffic-related emission patterns.
- Analysing the impact of congestion on emissions.
- Evaluating emission-aware traffic management strategies.
- Supporting Reinforcement Learning experiments.
- Promoting more sustainable urban transportation.

## 10. Conclusion

Carbon emission monitoring is an important part of EcoTwin's approach to sustainable urban traffic management.

By combining traffic simulation, emission estimation, and Reinforcement Learning, the project aims to explore ways to improve traffic flow while reducing unnecessary traffic-related emissions.

This approach can contribute to the development of smarter and more environmentally friendly urban transportation systems.
