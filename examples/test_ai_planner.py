from tectonverse.ai.planner import plan_task


user_request = (
    "画100 km深度的温度分布，"
    "突出高温异常，风格偏Nature。"
)


print("\n=== User Request ===")
print(user_request)


task_spec = plan_task(user_request)


print("\n=== AI TaskSpec ===")

for key, value in task_spec.items():
    print(f"{key}: {value}")
