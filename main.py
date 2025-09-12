import gymnasium as gym
import pandas as pd
from enum import Enum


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
            "truncated": truncated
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


class Act(Enum):
    LEFT = 1
    RIGHT = 3
    MAIN = 2
    NO_OP = 0


class Obs(Enum):
    X = 0
    Y = 1
    VX = 2
    VY = 3
    ANGLE = 4
    ANGULAR_VELOCITY = 5
    LEFT_LEG_CONTACT = 6
    RIGHT_LEG_CONTACT = 7


def rocket_agent_function(observation):
    """A simple agent function."""
    if observation[Obs.VY.value] < -0.5:
        return Act.MAIN.value
    elif observation[Obs.ANGLE.value] > -0.1:
        return Act.RIGHT.value
    elif observation[Obs.ANGLE.value] < 0.1:
        return Act.LEFT.value
    elif observation[Obs.ANGULAR_VELOCITY.value] > -0.1:
        return Act.RIGHT.value
    elif observation[Obs.ANGULAR_VELOCITY.value] < 0.1:
        return Act.LEFT.value
    else:
        return Act.NO_OP.value


# Run and save to Excel
run_episode(rocket_agent_function, save_path="episode_log.xlsx")
