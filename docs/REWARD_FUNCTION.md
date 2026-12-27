# EcoTwin – Reward Function Documentation

## 1. Introduction

A reward function is an important part of Reinforcement Learning. It provides feedback to an agent based on the actions it performs in an environment.

In EcoTwin, the reward function is intended to guide the Reinforcement Learning agent towards better urban traffic management decisions.

The main focus is to balance traffic efficiency and environmental sustainability.

## 2. Purpose of the Reward Function

The reward function helps the RL agent understand whether its selected traffic management actions improve or negatively affect traffic conditions.

The main objectives include:

- Reducing vehicle waiting time.
- Minimising traffic congestion.
- Improving traffic flow.
- Reducing estimated carbon emissions.
- Supporting efficient traffic signal management.

## 3. Important Reward Parameters

The reward function may consider the following parameters:

### 3.1 Vehicle Waiting Time

Vehicle waiting time measures how long vehicles remain waiting in traffic.

Actions that reduce unnecessary waiting time can receive a more favourable reward.

### 3.2 Traffic Congestion

Traffic congestion represents the buildup of vehicles on roads.

The reward function can encourage actions that help reduce congestion.

### 3.3 Traffic Flow

Traffic flow represents the movement of vehicles through the road network.

Improved vehicle movement can contribute positively to traffic efficiency.

### 3.4 Carbon Emissions

Carbon emissions represent the environmental impact of vehicle movement.

The reward function can encourage traffic management decisions that reduce estimated vehicle emissions.

## 4. Reward and Penalty Concept

The reward function can provide positive or negative feedback depending on the outcome of an action.

**Positive rewards may be associated with:**

- Reduced vehicle waiting time.
- Improved traffic movement.
- Lower traffic congestion.
- Reduced estimated emissions.

**Penalties may be associated with:**

- Increased vehicle waiting time.
- Higher congestion.
- Poor traffic flow.
- Increased estimated emissions.

The reward design should consider all these factors rather than optimising only one parameter.

## 5. Reward Function Workflow

The general reward evaluation process can be explained through these steps:

1. The RL agent observes the current traffic state.
2. The agent selects a traffic management action.
3. The simulation applies the selected action.
4. Updated traffic information is collected.
5. The reward function evaluates the changes.
6. A reward or penalty is provided to the agent.
7. The agent uses this feedback to improve future decisions.

This process continues over multiple simulation steps.

## 6. Balancing Traffic Efficiency and Emissions

One of the important objectives of EcoTwin is to balance traffic efficiency with environmental impact.

For example, reducing waiting time is useful, but traffic management decisions should also consider vehicle emissions.

The reward function should therefore consider multiple performance indicators together.

This helps explore traffic management strategies that aim to improve vehicle movement while reducing environmental impact.

## 7. Role in Reinforcement Learning Training

The reward function guides the learning process of the RL agent.

Through repeated interactions with the simulation, the agent receives feedback about its actions.

Over time, the agent can learn which traffic management decisions produce better results according to the selected reward objectives.

The quality of the reward function is important because it influences the behaviour learned by the agent.

## 8. Challenges in Reward Design

Some challenges in designing a reward function include:

- Balancing multiple traffic objectives.
- Avoiding excessive focus on a single performance metric.
- Selecting suitable reward values.
- Handling changing traffic conditions.
- Preventing actions that improve one metric while negatively affecting another.

Careful reward design is necessary to support effective traffic management.

## 9. Expected Outcomes

The reward function is intended to support:

- Better traffic management decisions.
- Reduced vehicle waiting time.
- Improved traffic flow.
- Lower traffic congestion.
- Reduced estimated vehicle emissions.
- More balanced traffic and environmental performance.

## 10. Conclusion

The reward function is an important component of the EcoTwin Reinforcement Learning approach.

It provides feedback to the agent based on traffic conditions and environmental performance.

By considering waiting time, congestion, traffic flow, and estimated emissions, EcoTwin aims to explore intelligent traffic management strategies that support efficient and sustainable urban mobility.
