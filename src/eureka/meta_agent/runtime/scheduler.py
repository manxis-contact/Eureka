def ready_watermark(executor_capacity):
    w=max(1,int(executor_capacity))
    return int(1.5*w), int(3*w)

def should_expand(ready,executor_capacity):
    low,high=ready_watermark(executor_capacity)
    if ready<low: return "EXPAND"
    if ready>high: return "SLEEP"
    return "MAINTAIN"
