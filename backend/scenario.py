"""Builds the Week 1 city grid and traffic demand (same seed, same result)."""
import math
import os
import random
import subprocess
from pathlib import Path

import sumo
import sumolib

os.environ["SUMO_HOME"] = sumo.SUMO_HOME

SEED, GRID, BLOCK_M, SIM_END = 42, 4, 200, 3600
ORIGIN_LON, ORIGIN_LAT = 77.5900, 12.9700
OUT = Path(__file__).resolve().parent / "scenario"


def binary(name):
    return os.path.join(sumo.SUMO_HOME, "bin", name)


def build():
    """Returns the path of the SUMO config, creating the files on first use."""
    config = OUT / "ecotwin.sumocfg"
    if config.exists():
        return str(config)
    OUT.mkdir(exist_ok=True)
    net_file = str(OUT / "grid.net.xml")
    subprocess.run([binary("netgenerate"), "--grid", f"--grid.number={GRID}", f"--grid.length={BLOCK_M}",
                    "--grid.attach-length=200", "--default.lanenumber=2", "--default.speed=13.89",
                    "--default-junction-type=traffic_light", "--lefthand", "--no-turnarounds",
                    "--no-warnings", "true", "-o", net_file], check=True, capture_output=True)
    net = sumolib.net.readNet(net_file)

    rng = random.Random(SEED)
    edges = net.getEdges()
    entries = [e for e in edges if not e.getFromNode().getIncoming() or len(e.getFromNode().getOutgoing()) == 1]
    exits = [e for e in edges if len(e.getToNode().getIncoming()) == 1]
    inner = [e for e in edges if e not in entries and e not in exits]
    ymin, ymax = net.getBoundary()[1], net.getBoundary()[3]

    def weight(e):
        return 3.0 if abs(e.getFromNode().getCoord()[1] - (ymin + ymax) / 2) < BLOCK_M else 1.0

    def rate(t):
        return 0.35 + 0.65 * math.exp(-((t - 1800) / 600) ** 2)

    trips, t = [], 0.0
    while True:
        t += rng.expovariate(rate(t))
        if t >= SIM_END:
            break
        pool = entries if rng.random() < 0.85 else inner
        src = rng.choices(pool, [weight(e) for e in pool])[0]
        while True:
            dst = rng.choices(exits, [weight(e) for e in exits])[0]
            if dst.getFromNode() != src.getFromNode() and dst.getToNode() != src.getFromNode():
                break
        vtype = rng.choices(["car", "bus", "truck"], [88, 6, 6])[0]
        trips.append((t, src.getID(), dst.getID(), vtype))

    trips_file = OUT / "trips.trips.xml"
    with open(trips_file, "w") as f:
        f.write('<routes>\n'
                '<vType id="car" vClass="passenger" emissionClass="HBEFA3/PC_G_EU4"/>\n'
                '<vType id="bus" vClass="bus" emissionClass="HBEFA3/Bus"/>\n'
                '<vType id="truck" vClass="truck" emissionClass="HBEFA3/HDV"/>\n')
        for i, (t, a, b, v) in enumerate(trips):
            f.write(f'<trip id="v{i}" type="{v}" depart="{t:.1f}" from="{a}" to="{b}" departLane="best"/>\n')
        f.write('</routes>\n')
    subprocess.run([binary("duarouter"), "-n", net_file, "--route-files", str(trips_file),
                    "-o", str(OUT / "routes.rou.xml"), "--alternatives-output", str(OUT / "routes.alt.xml"),
                    "--seed", str(SEED)], check=True, capture_output=True)
    config.write_text(f"""<configuration>
  <input><net-file value="grid.net.xml"/><route-files value="routes.rou.xml"/></input>
  <time><begin value="0"/><end value="{SIM_END}"/></time>
</configuration>""")
    return str(config)
