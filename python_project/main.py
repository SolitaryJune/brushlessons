#!/usr/bin/env python3
"""
Yatori Python Console - A course automation tool
Main entry point for the application
"""

from config.config_manager import JSONDataForConfig, read_config
from logic.lunch import Lunch
from utils.console_init import YatoriConsoleInit
from config.logo import YaotirLogo
from utils.announcement import show_announcement


def cctest():
    """CCTEST function equivalent to the Go version"""
    YatoriConsoleInit()  # 初始化yatori-console
    print(YaotirLogo())  # 打印LOGO
    show_announcement()  # 用于显示公告
    Lunch()  # 启动yatori-console


def main():
    """Main function"""
    YatoriConsoleInit()  # 初始化yatori-console
    print(YaotirLogo())  # 打印LOGO
    show_announcement()  # 用于显示公告
    Lunch()  # 启动yatori-console


if __name__ == "__main__":
    main()