
## Reward balance (measured, fixed-time baseline)
- Average wait per step: about 250
- Average CO2 per step: about 97,646
- Equal-weight lam: about 0.0026
- Chosen lam: 0.002, so the CO2 penalty counts about as much as waiting time.
- Compare 0.0005 and 0.005 during Week 3 training.

## Baseline vs random policy (60 steps, about 600 simulated seconds)
- keep phase: reward=-28761, wait=16230, co2=6265372
- random: reward=-22124, wait=8817, co2=6653627
- Random switching cuts waiting time by about 46% but raises CO2 by about 6%.
- Week 3 goal: the trained PPO agent should beat keep phase on both wait and CO2.

## Week 3 plan: PPO training
- Install Ray RLlib and write rl/train_ppo.py around EcoTwinEnv.
- Run a short first training to confirm the loop works.
- Compare lam = 0.0005, 0.002 and 0.005 against the keep-phase baseline.
- Save checkpoints and log reward, wait and CO2 per episode.

## PPO first run (Stable-Baselines3, 3600 steps, lam 0.002)
- Training loop works: about 15 steps per second on CPU.
- Raw rewards were about -3e7 and value_loss about 3e12, so the policy barely changed
  (clip_fraction 0, approx_kl about 1e-8).
- Evaluation: reward=-21694, wait=8093, co2=6800417.
  Waiting time is lower than keep-phase (16230), but CO2 is higher than keep-phase (6265372).
- Fix: normalize observations and rewards with VecNormalize, then train longer (20000 steps).

## PPO normalized run (20000 steps, lam 0.002)
- Keep-phase baseline: reward=-28761, wait=16230, co2=6265372

## Week 3 training setup
- Algorithm: PPO from Stable-Baselines3 (RLlib skipped because of Windows and Python 3.13 issues).
- Wrapper: VecNormalize on observations and rewards, because raw CO2 values are about 100000 per step.
- Usage: python train_ppo.py <lam> <total_steps>, for example python train_ppo.py 0.002 20000.
- Output: the trained model, the normalizer stats, and one evaluation line with raw reward, wait and CO2.
- Runs planned: lam 0.0005, 0.002 and 0.005, each compared with the keep-phase baseline.
