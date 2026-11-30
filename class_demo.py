class Device:
    def __init__(self, name, price, status):
        self.name = name
        self.price = price
        self.status = status

    def info(self):
        return f"{self.name} / {self.price} 元 / {self.status}"

    def stop(self):
        self.status = "已停机"


pump = Device("离心泵", 12000, "运行中")
motor = Device("电机", 3500, "运行中")

print("第一次：")
print(pump.info())
print(motor.info())

pump.stop()

print("\n停机之后：")
print(pump.info())
print(motor.info())

print(type(pump))
print(pump.name, pump.price, pump.status)
