from ecotwin_env import EcoTwinEnv

env = EcoTwinEnv()
env.reset()
n = len(env.tls)

waits, co2s = [], []
for _ in range(40):
    _, _, _, _, info = env.step([0] * n)  # fixed-time baseline
    waits.append(info["wait"])
    co2s.append(info["co2"])
env.close()

avg_wait = sum(waits) / len(waits)
avg_co2 = sum(co2s) / len(co2s)
print(f"avg wait per step: {avg_wait:.1f}")
print(f"avg co2 per step:  {avg_co2:.1f}")
print(f"lam for equal weight: {avg_wait / avg_co2:.6f}")
for lam in (0.0001, 0.0005, 0.002):
    print(f"lam={lam}: wait term={avg_wait:.1f}, co2 term={lam * avg_co2:.1f}")
