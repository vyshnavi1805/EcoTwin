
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
