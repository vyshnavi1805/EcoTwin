from ecotwin_env import EcoTwinEnv


def run(env, policy, steps=60):
    env.reset()
    total_reward = total_wait = total_co2 = 0.0
    for _ in range(steps):
        obs, reward, done, trunc, info = env.step(policy())
        total_reward += reward
        total_wait += info["wait"]
        total_co2 += info["co2"]
    return total_reward, total_wait, total_co2


env = EcoTwinEnv()
n = len(env.tls)

keep = lambda: [0] * n                  # never change phases (fixed-time)
rand = lambda: env.action_space.sample()  # random phase changes

for name, policy in [("keep phase", keep), ("random", rand)]:
    r, w, c = run(env, policy)
    print(f"{name:10s} reward={r:.0f} wait={w:.0f} co2={c:.0f}")
env.close()
