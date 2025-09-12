import gymnasium as gym
import pandas as pd
from enum import Enum


def run_episode(agent_function, max_steps=1000):
    """Run one episode in the LunarLander-v3 environment using the provided agent."""

    # Initialize the environment
    env = gym.make("LunarLander-v3", render_mode="human")

    # Reset the environment to generate the first observation (use seed=42 in reset to get reproducible results)
    observation, info = env.reset()

    log_data = []

    for step in range(max_steps):
        action = agent_function(observation)
        observation, reward, terminated,truncated, info = env.step(action)

        log_data.append(
           {"step": step,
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
            "truncated": truncated}
        )

    # run one episode
    for _ in range(max_steps):
        # call the agent function to select an action
        action = agent_function(observation)

        print(f"Obs: {observation} -> Action: {action}")

        # step: execute an action in the environment
        observation, reward, terminated, truncated, info = env.step(action)

        env.render()

        if terminated:
            print(f"Final Reward: {reward}")
            break

    env.close()
    return reward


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

    # run the main thruster, if the lander is falling too fast
    # if observation[Obs.VY.value] < -1.3:
    #     return Act.MAIN.value

    # return Act.NO_OP.value


run_episode(rocket_agent_function)
