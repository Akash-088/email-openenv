# # from fastapi import FastAPI,Query
# # from pydantic import BaseModel
# # from env.environment import EmailEnv
# # from env.models import Action

# # app = FastAPI()

# # # Initialize environment (global instance)
# # env = EmailEnv(data_path="data/emails.json", task_name="easy")


# # # -------------------------------
# # # Request Models
# # # -------------------------------
# # class StepRequest(BaseModel):
# #     category: str
# #     priority: str
# #     response: str


# # # -------------------------------
# # # API Endpoints
# # # -------------------------------

# # # @app.post("/reset")
# # # def reset():
# # #     obs = env.reset()
# # #     return {
# # #         "email": obs.email
# # #     }

# # @app.post("/reset")
# # def reset(task: str = Query("easy")):
# #     global env
# #     env = EmailEnv(data_path="data/emails.json", task_name=task)
# #     obs = env.reset()
# #     return {
# #         "email": obs.email
# #     }

# # @app.post("/step")
# # def step(req: StepRequest):
# #     action = Action(
# #         category=req.category,
# #         priority=req.priority,
# #         response=req.response
# #     )

# #     obs, reward, done, _ = env.step(action)

# #     return {
# #         "email": obs.email,
# #         "reward": reward.score,
# #         "done": done,
# #         "info":{}
# #     }


# # @app.get("/state")
# # def state():
# #     obs = env.state()
# #     return {
# #         "email": obs.email
# #     }




# from fastapi import FastAPI
# from env.environment import EmailEnv
# from env.models import Action

# app = FastAPI()

# env = EmailEnv("data/emails.json", task_name="easy")


# @app.post("/reset")
# def reset():
#     obs = env.reset()
#     return {
#         "observation": {
#             "email": obs.email
#         }
#     }


# @app.get("/state")
# def state():
#     obs = env.state()
#     return {
#         "observation": {
#             "email": obs.email
#         }
#     }


# # @app.post("/step")
# # def step(action: Action):
# #     obs, reward, done, info = env.step(action)

# #     return {
# #         "observation": {
# #             "email": obs.email
# #         },
# #         "reward": {
# #             "score": reward.score
# #         },
# #         "done": done,
# #         "info": info
# #     }

# @app.post("/step")
# def step(action: Action):
#     try:
#         obs, reward, done, info = env.step(action)

#         return {
#             "observation": {
#                 "email": obs.email
#             },
#             "reward": {
#                 "score": float(reward.score)  # ensure JSON serializable
#             },
#             "done": bool(done),
#             "info": info if info else {}
#         }

#     except Exception as e:
#         return {
#             "error": str(e)
#         }




from fastapi import FastAPI, Query
from env.environment import EmailEnv
from env.models import Action

app = FastAPI()

# Global environment
env = EmailEnv("data/emails.json", task_name="easy")


# ---------------------------
# RESET
# ---------------------------
@app.post("/reset")
def reset(task: str = Query("easy")):
    global env
    env = EmailEnv("data/emails.json", task_name=task)
    obs = env.reset()

    return {
        "observation": {
            "email": obs.email
        }
    }


# ---------------------------
# STATE
# ---------------------------
@app.get("/state")
def state():
    obs = env.state()

    return {
        "observation": {
            "email": obs.email
        }
    }


# ---------------------------
# STEP
# ---------------------------
@app.post("/step")
def step(action: Action):
    try:
        obs, reward, done, info = env.step(action)

        return {
            "observation": {
                "email": obs.email
            },
            "reward": {
                "score": float(reward.score)
            },
            "done": bool(done),
            "info": info if info else {}
        }

    except Exception as e:
        return {
            "error": str(e)
        }