import traci

traci.start(["sumo", "-c", "grid.sumocfg"])
for step in range(300):
    traci.simulationStep()
    if step % 50 == 0:
        total = sum(traci.vehicle.getCO2Emission(v) for v in traci.vehicle.getIDList())
        print(f"step {step}: vehicles={traci.vehicle.getIDCount()} total CO2={total:.1f} mg/s")
traci.close()
