"""EcoTwin data API: runs SUMO and streams the live state over a WebSocket.

Run from the backend folder:  uvicorn server:app --port 8000
"""
import asyncio
import json
import math
from contextlib import asynccontextmanager

import sumolib
import traci
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

import scenario

STEP_S = 0.5          # simulated seconds per step
FRAME_S = 0.1         # real seconds between messages (so 5x real time)
RADIUS_M, TAU_S = 60, 60.0   # pollution pocket size and fade, as in the RL environment

clients = set()
latest = {}


class Simulation:
    def __init__(self):
        config = scenario.build()
        net = sumolib.net.readNet(str(scenario.OUT / "grid.net.xml"))
        x0, y0, x1, y1 = net.getBoundary()
        self.cx, self.cy = (x0 + x1) / 2, (y0 + y1) / 2
        self.m_per_lon = 111320 * math.cos(math.radians(scenario.ORIGIN_LAT))
        self.args = ["-c", config, "--seed", str(scenario.SEED), "--step-length", str(STEP_S),
                     "--no-step-log", "true", "--no-warnings", "true"]
        traci.start([scenario.binary("sumo")] + self.args)
        self.junctions = {j: net.getNode(j).getCoord() for j in sorted(traci.trafficlight.getIDList())}
        self._prepare()

    def _prepare(self):
        """Works out which compass axis each signal's green links belong to."""
        self.links = {}
        for j in self.junctions:
            axes = []
            for link in traci.trafficlight.getControlledLinks(j):
                (ax, ay), (bx, by) = traci.lane.getShape(link[0][0])[-2:]
                axes.append("EW" if abs(bx - ax) > abs(by - ay) else "NS")
            self.links[j] = axes
        self.pocket = {j: 0.0 for j in self.junctions}
        self.total_co2 = 0.0

    def lonlat(self, x, y):
        return [round(scenario.ORIGIN_LON + (x - self.cx) / self.m_per_lon, 7),
                round(scenario.ORIGIN_LAT + (y - self.cy) / 110574, 7)]

    def signal(self, j):
        state = traci.trafficlight.getRedYellowGreenState(j)
        if "y" in state:
            return "Y"
        green = [axis for axis, s in zip(self.links[j], state) if s in "Gg"]
        return max(set(green), key=green.count) if green else "R"

    def step(self):
        if traci.simulation.getTime() >= scenario.SIM_END:    # start the hour again
            traci.load(self.args)
            self._prepare()
        traci.simulationStep()
        emitted = {j: 0.0 for j in self.junctions}
        vehicles = []
        for v in traci.vehicle.getIDList():
            x, y = traci.vehicle.getPosition(v)
            rate = traci.vehicle.getCO2Emission(v) / 1000      # grams per second
            grams = rate * STEP_S
            self.total_co2 += grams
            for j, (jx, jy) in self.junctions.items():
                if (x - jx) ** 2 + (y - jy) ** 2 <= RADIUS_M ** 2:
                    emitted[j] += grams
            vehicles.append({"id": v, "type": traci.vehicle.getTypeID(v), "position": self.lonlat(x, y),
                             "speed": round(traci.vehicle.getSpeed(v), 1), "co2": round(rate, 2)})
        fade = math.exp(-STEP_S / TAU_S)
        for j in self.junctions:
            self.pocket[j] = self.pocket[j] * fade + emitted[j]
        return {"time": traci.simulation.getTime(), "vehicles": vehicles,
                "signals": {j: self.signal(j) for j in self.junctions},
                "pockets_g": {j: round(p, 1) for j, p in self.pocket.items()},
                "total_co2_kg": round(self.total_co2 / 1000, 2),
                "halted": sum(v["speed"] < 0.1 for v in vehicles)}


async def send(ws, message):
    try:
        await asyncio.wait_for(ws.send_text(message), timeout=1)
    except Exception:
        clients.discard(ws)


async def broadcast(sim):
    """One simulation shared by all viewers. It pauses when nobody is connected."""
    global latest
    loop = asyncio.get_running_loop()
    while True:
        started = loop.time()
        if clients:
            latest = sim.step()
            message = json.dumps(latest, separators=(",", ":"))
            await asyncio.gather(*(send(ws, message) for ws in list(clients)))
        await asyncio.sleep(max(0.0, FRAME_S - (loop.time() - started)))


@asynccontextmanager
async def lifespan(app):
    sim = Simulation()
    task = asyncio.create_task(broadcast(sim))
    yield
    task.cancel()
    traci.close()


app = FastAPI(title="EcoTwin Data API", lifespan=lifespan)


@app.get("/state")
def state():
    """The most recent raw snapshot (empty until a viewer has connected)."""
    return latest


@app.websocket("/ws")
async def stream(ws: WebSocket):
    await ws.accept()
    clients.add(ws)
    try:
        while True:
            await ws.receive_text()      # only used to notice the disconnect
    except (WebSocketDisconnect, RuntimeError):
        pass
    finally:
        clients.discard(ws)
