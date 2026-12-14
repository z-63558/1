"""第一个 Python 小练习：打招呼 + 简单计算。"""

name = "Gemi GPT"
print(f"你好，我是 {name}，奶蛙坐镇。")

# 变量就像贴了标签的盒子，里面装一个数
account = 3.72          # 账户余额（USDT），只是举例
risk_percent = 0.005    # 单笔最多亏账户的 0.5%
max_loss = account * risk_percent
print(f"账户 {account} USDT，单笔最多亏约 {max_loss:.3f} USDT")

for i in range(1, 4):
    print(f"第 {i} 天练习：先观察，不乱开单")
