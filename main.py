import gymnasium as gym
import pandas as pd
import numpy as np
from lunar_lander_constant import Act, Obs

def run_episode(agent_function, max_steps=1000, save_path="episode_log.xlsx"):
    """Run one episode in the LunarLander-v3 environment using the provided agent."""

    env = gym.make("LunarLander-v3", render_mode="human")
    observation, info = env.reset()
    log_data = []
  


    for step in range(max_steps):
        action = agent_function(observation)

        print(f"Obs: {observation} -> Action: {action}")

        observation, reward, terminated, truncated, info = env.step(action)

        log_data.append({
            "step": step,
            "x": observation[Obs.X.value],
            "y": observation[Obs.Y.value],
            "vx": observation[Obs.VX.value],
            "vy": observation[Obs.VY.value],
            "angle": observation[Obs.ANGLE.value],
            "angular_velocity": observation[Obs.ANGULAR_VELOCITY.value],
            "left_leg": observation[Obs.LEFT_LEG_CONTACT.value],
            "right_leg": observation[Obs.RIGHT_LEG_CONTACT.value],
            "action": action,
            "reward": reward,
            "terminated": terminated,
            "truncated": truncated,
        })

        env.render()

        if terminated or truncated:
            print(f"Final Reward: {reward}")
            break

    env.close()

    df = pd.DataFrame(log_data)
    df.to_excel(save_path, index=False)
    print(f"Episode log saved to {save_path}")

    return df

def random_agent_function(observation):
    """A random agent that selects actions uniformly at random. It ignores the observation."""
    return np.random.choice([0, 1, 2, 3], p=[0.25, 0.25, 0.25, 0.25])

import numpy as np

def rocket_agent_function(observation):
    """
    observation: array berisi state
        Obs.X                -> posisi horizontal
        Obs.Y                -> posisi vertikal
        Obs.VX               -> kecepatan horizontal
        Obs.VY               -> kecepatan vertikal
        Obs.ANGLE            -> sudut roket
        Obs.ANGULAR_VELOCITY -> kecepatan sudut
        Obs.LEG1_CONTACT     -> kontak kaki 1 (0/1)
        Obs.LEG2_CONTACT     -> kontak kaki 2 (0/1)
    """
    # --- Target sudut agar roket menghadap ke pusat ---
    angle_targ = observation[Obs.X.value] * 0.5 + observation[Obs.VX.value] * 1.0
    angle_targ = np.clip(angle_targ, -0.4, 0.4)

    # --- Target ketinggian tergantung offset horizontal ---
    hover_targ = 0.55 * np.abs(observation[Obs.X.value])

    # --- Kendali sudut dan hover ---
    angle_todo = (angle_targ - observation[Obs.ANGLE.value]) * 0.5 \
                 - (observation[Obs.ANGULAR_VELOCITY.value]) * 1.0
    hover_todo = (hover_targ - observation[Obs.Y.value]) * 0.5 \
                 - (observation[Obs.VY.value]) * 0.5

    # --- Jika kaki sudah kontak, fokus mengurangi kecepatan jatuh ---
    if observation[Obs.LEFT_LEG_CONTACT.value] or observation[Obs.RIGHT_LEG_CONTACT.value]:
        angle_todo = 0
        hover_todo = -(observation[Obs.VY.value]) * 0.5

    # --- Discrete action selection ---
    # Urutkan prioritas: thrust utama untuk melawan gravitasi,
    # kemudian koreksi sudut kiri/kanan.
    if hover_todo > abs(angle_todo) and hover_todo > 0.05:
        return Act.MAIN.value         # Nyalakan mesin utama (ke atas)
    elif angle_todo < -0.05:
        return Act.RIGHT.value        # Miring ke kanan
    elif angle_todo > 0.05:
        return Act.LEFT.value         # Miring ke kiri
    else:
        return Act.NO_OP.value        # Tidak ada aksi

if __name__ == "__main__":

  # Random agent function
  run_episode(random_agent_function, save_path="./log/original_episode_log.xlsx")


  # Run and save to Excel
  run_episode(rocket_agent_function, save_path="./log/improved_epicode_log.xlsx")
