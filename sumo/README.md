# EcoTwin: SUMO Simulation Setup

Week 1 setup of the SUMO traffic simulation used for the EcoTwin
reinforcement learning project (urban carbon dispersal).

## What is here

| File | Purpose |
|---|---|
| grid.net.xml | 5x5 city grid with traffic-light junctions |
| routes.rou.xml | Base traffic demand (1800 vehicles over 1 hour) |
| rush.rou.xml | Extra rush-hour demand (only if you ran the rush step) |
| grid.sumocfg | SUMO config that ties network and routes together |
| run_test.py | TraCI script that prints live vehicle counts |
| co2_test.py | TraCI script that prints total CO2 emission per step |

## Setup (Windows, Git Bash)

    pip install eclipse-sumo traci sumolib
    export SUMO_HOME=$(python -c "import sumo; print(sumo.SUMO_HOME.replace('\\\\','/'))")
    export PATH="$PATH:<your Python Scripts folder>"

The Python Scripts folder is printed in the pip install warning
("installed in ... which is not on PATH").

## Regenerate the network and traffic

    cd sumo
    netgenerate --grid --grid.number=5 --grid.length=150 \
      --default-junction-type traffic_light -o grid.net.xml
    python "$SUMO_HOME/tools/randomTrips.py" -n grid.net.xml \
      -r routes.rou.xml -e 3600 -p 2 --validate

## Run

    sumo -c grid.sumocfg        # full headless run
    python run_test.py          # vehicle counts through TraCI
    python co2_test.py          # CO2 emission through TraCI

## Sample results

- Vehicles on the grid: 24 at step 50, 61 at step 250
- Total CO2: about 2,059 mg/s at step 0, about 138,450 mg/s at step 200

## Next (Week 2)

- Wrap SUMO in a custom Gym environment (reset, step, spaces)
- Reward function penalizing wait time and local CO2
