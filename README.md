Task Automation Environment using OpenEnv (Meta OpenEnv Hackathon)
1. Overview
This project implements a real-world task simulation environment using the OpenEnv framework.
The environment focuses on common human tasks such as text cleaning, sentiment classification, and summarization.
The goal is to evaluate how well an AI agent can perform these tasks using reinforcement-style interaction.
2. Motivation
In real-world applications, AI systems are required to:
* Clean messy text data
* Understand user sentiment
* Summarize information efficiently
This environment simulates such practical scenarios instead of using toy problems or games.
3. Environment Design
Observation Space
The observation is a text input given to the agent.
Example:
* "Clean this text: HELLO WORLD"
* "Classify: I love this product"
* "Summarize: AI is transforming the world"
Action Space
The agent must return a text response based on the input.
Example:
* "hello world"
* "positive"
* "ai transforms world"
Reward Function
The reward is calculated based on correctness:
* Correct response ? 1.0
* Incorrect response ? 0.0
The reward is deterministic and reproducible.
4. Tasks
The environment includes three tasks with increasing difficulty:
5. Easy Task
* Text Cleaning
* Example: Convert "HELLO WORLD" ? "hello world"
6. Medium Task
* Sentiment Classification
* Example: "I love this product" ? "positive"

7. Hard Task
* Text Summarization
* Example: "AI is transforming the world" ? "ai transforms world"

8. Implementation Details
* Language: Python
* Framework: OpenEnv-compatible structure
* Libraries Used:
o openai (for LLM inference)
o pydantic (for typed models)

9. How to Run
1. Install dependencies:
2. pip install -r requirements.txt
3. Set environment variable:
4. set HF_TOKEN=your_api_key
5. Run inference:
6. python inference.py

10. Output Format
The script produces output in the required format:
[START] task=text_tasks env=openenv model=…
[STEP] step=1 action=... reward=... done=false error=null
[END] success=true steps=3 rewards=1.00,1.00,1.00

11. Baseline Performance
The baseline uses a simple LLM-based approach.
Performance depends on the model used but is reproducible across runs.

12. Deployment
The environment is designed to be deployed on Hugging Face Spaces using containerization.

13. Conclusion
This project demonstrates how reinforcement learning environments can be adapted to real-world tasks such as text processing.
It follows OpenEnv standards and provides a simple, scalable framework for evaluating AI agents.


