from ecotwin_env import EcoTwinEnv

env = EcoTwinEnv()
obs, _ = env.reset()
print("lights:", len(env.tls), "obs size:", obs.shape)
for i in range(20):
    obs, reward, done, trunc, info = env.step(env.action_space.sample())
    print(i, "reward", round(reward, 1), "wait", round(info["wait"], 1), "co2", round(info["co2"], 1))
env.close()
