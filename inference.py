import random
import time

# Logging functions (IMPORTANT FORMAT)

def log_start(task, env, model):
    print(f"[START] task={task} env={env} model={model}", flush=True)

def log_step(step, action, reward, done, error):
    print(f"[STEP] step={step} action={action} reward={reward} done={done} error={error}", flush=True)

def log_end(success, steps, score, rewards):
    print(f"[END] success={success} steps={steps} score={score} rewards={rewards}", flush=True)


# Dummy environment (simple simulation)

class SimpleEnv:
    def __init__(self):
        self.step_count = 0
        self.max_steps = 5

    def reset(self):
        self.step_count = 0
        return {"message": "start"}, False

    def step(self, action):
        self.step_count += 1
        
        # simple reward logic
        reward = random.uniform(0.0, 1.0)
        done = self.step_count >= self.max_steps
        
        return {"message": action}, reward, done


# Main function

def main():
    TASK_NAME = "text_task"
    ENV_NAME = "simple_env"
    MODEL_NAME = "dummy_model"

    env = SimpleEnv()

    rewards = []
    steps_taken = 0

    log_start(task=TASK_NAME, env=ENV_NAME, model=MODEL_NAME)

    state, done = env.reset()
    last_message = state["message"]

    for step in range(1, 6):
        if done:
            break

        # dummy action (you can change)
        action = f"action_{step}"

        state, reward, done = env.step(action)

        rewards.append(reward)
        steps_taken = step

        log_step(
            step=step,
            action=action,
            reward=round(reward, 2),
            done=done,
            error=None
        )

        time.sleep(0.2)  # small delay

    # calculate score
    score = sum(rewards) / len(rewards) if rewards else 0.0
    success = score > 0.5

    log_end(
        success=success,
        steps=steps_taken,
        score=round(score, 2),
        rewards=[round(r, 2) for r in rewards]
    )


if __name__ == "__main__":
    main()