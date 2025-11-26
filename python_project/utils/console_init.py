"""
Console initialization for Yatori Python Console
"""

import os


class LogColors:
    """日志颜色定义"""
    Red = '\033[31m'
    Green = '\033[32m'
    Yellow = '\033[33m'
    BoldRed = '\033[1;31m'
    BoldGreen = '\033[1;32m'
    INFO = 'INFO'

    def __init__(self):
        pass

    def reset_color(self):
        return '\033[0m'


lg = LogColors()


def YatoriConsoleInit():
    """初始化yatori-console"""
    # 在Python中，通常不需要特殊的控制台初始化
    # 但我们可以设置一些环境变量或配置
    os.system("")  # Enable ANSI color codes on Windows


def print_info(color, *args):
    """打印带颜色的信息"""
    message = " ".join(str(arg) for arg in args)
    print(f"{color}{message}{lg.reset_color()}")