import sys
from stable_baselines3 import PPO
from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize
from ecotwin_env import EcoTwinEnv

LAM = float(sys.argv[1]) if len(sys.argv) > 1 else 0.002
STEPS = int(sys.argv[2]) if len(sys.argv) > 2 else 3600

venv = VecNormalize(
    DummyVecEnv([lambda: EcoTwinEnv(lam=LAM)]),
    norm_obs=True, norm_reward=True, clip_obs=10.0,
)
model = PPO("MlpPolicy", venv, n_steps=360, batch_size=60, verbose=1)
model.learn(total_timesteps=STEPS)
model.save(f"ppo_lam{LAM}")
venv.save(f"vecnorm_lam{LAM}.pkl")

# evaluation: 60 steps with the trained policy, raw (unnormalized) rewards
venv.training = False
venv.norm_reward = False
obs = venv.reset()
total_reward = total_wait = total_co2 = 0.0
for _ in range(60):
    action, _ = model.predict(obs, deterministic=True)
    obs, r, done, info = venv.step(action)
    total_reward += float(r[0])
    total_wait += info[0]["wait"]
    total_co2 += info[0]["co2"]
print(f"PPO lam={LAM}: reward={total_reward:.0f} wait={total_wait:.0f} co2={total_co2:.0f}")
venv.close()
