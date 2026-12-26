import os
import numpy as np
import gymnasium as gym
from gymnasium import spaces
import libsumo as traci
from sumolib import checkBinary

CFG = os.path.join(os.path.dirname(__file__), "..", "sumo", "grid.sumocfg")


class EcoTwinEnv(gym.Env):
    """SUMO grid where the agent controls traffic lights.

    Per light the observation is: halting cars, waiting time, CO2, phase.
    Per light the action is: 0 = keep the phase, 1 = go to the next phase.
    Reward = -(total waiting time) - lam * (total CO2).
    """

    def __init__(self, cfg=CFG, lam=0.0005, step_len=10, max_steps=360):
        super().__init__()
        self.cfg = cfg
        self.lam = lam
        self.step_len = step_len
        self.max_steps = max_steps
        self.t = 0
        self.running = False

        # Start SUMO once to discover the traffic lights, then close it.
        self._start()
        self.tls = list(traci.trafficlight.getIDList())
        self.lanes = {
            tl: sorted(set(traci.trafficlight.getControlledLanes(tl)))
            for tl in self.tls
        }
        self._close()

        n = len(self.tls)
        self.observation_space = spaces.Box(0, np.inf, shape=(n * 4,), dtype=np.float32)
        self.action_space = spaces.MultiDiscrete([2] * n)

    def _start(self):
        traci.start([checkBinary("sumo"), "-c", self.cfg, "--no-warnings", "--no-step-log"])
        self.running = True

    def _close(self):
        if self.running:
            traci.close()
            self.running = False

    def _observe(self):
        obs = []
        for tl in self.tls:
            lanes = self.lanes[tl]
            halt = sum(traci.lane.getLastStepHaltingNumber(l) for l in lanes)
            wait = sum(traci.lane.getWaitingTime(l) for l in lanes)
            co2 = sum(traci.lane.getCO2Emission(l) for l in lanes)
            phase = traci.trafficlight.getPhase(tl)
            obs += [halt, wait, co2, phase]
        return np.array(obs, dtype=np.float32)

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self._close()
        self._start()
        self.t = 0
        return self._observe(), {}

    def step(self, action):
        for tl, a in zip(self.tls, action):
            if a == 1:
                n_phases = len(traci.trafficlight.getAllProgramLogics(tl)[0].phases)
                nxt = (traci.trafficlight.getPhase(tl) + 1) % n_phases
                traci.trafficlight.setPhase(tl, nxt)
        for _ in range(self.step_len):
            traci.simulationStep()
        self.t += 1

        obs = self._observe()
        wait = obs[1::4].sum()
        co2 = obs[2::4].sum()
        reward = -float(wait) - self.lam * float(co2)
        truncated = self.t >= self.max_steps
        return obs, reward, False, truncated, {"wait": float(wait), "co2": float(co2)}

    def close(self):
        self._close()
