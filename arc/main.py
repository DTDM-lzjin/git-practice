"""Git 同步教学示例：将转速换算为角速度。"""

from math import pi


def main():
    speed_rpm = 1200
    angular_speed = speed_rpm * 2 * pi / 60
    print(f"转速：{speed_rpm} rpm")
    print(f"角速度：{angular_speed:.2f} rad/s")


if __name__ == "__main__":
    main()
