import traci

traci.start(["sumo", "-c", "grid.sumocfg"])
for step in range(300):
    traci.simulationStep()
    if step % 50 == 0:
        print(step, "vehicles:", traci.vehicle.getIDCount())
traci.close()
