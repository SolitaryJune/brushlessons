"""
Log utility for Yatori Python Console
"""

import os
from datetime import datetime
from enum import Enum
from .console_init import lg


class LOGLEVEL(Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"


def LogInit(log_level: LOGLEVEL, log_out_file_sw: bool, color_log: int, log_dir: str):
    """初始化日志系统"""
    # 创建日志目录
    if log_out_file_sw:
        os.makedirs(log_dir, exist_ok=True)
    
    # 在实际应用中，这里会初始化日志记录器
    print(f"日志系统初始化完成 - 等级: {log_level.value}, 输出文件: {log_out_file_sw}")


def print_log(level: LOGLEVEL, color, *args):
    """打印日志"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = " ".join(str(arg) for arg in args)
    
    if color:
        print(f"[{timestamp}] {level.value} {color}{message}{lg.reset_color()}")
    else:
        print(f"[{timestamp}] {level.value} {message}")