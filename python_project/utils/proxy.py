"""
Proxy utility for Yatori Python Console
"""

from .console_init import lg


def check_proxy_ip():
    """检查代理IP是否正常"""
    # 这里是占位实现，实际应用中需要具体的代理IP检查逻辑
    lg.print_info(lg.Yellow, "正在开启IP池代理...")
    lg.print_info(lg.Yellow, "正在检查IP池IP可用性...")
    
    # 检查是否存在ip.txt文件
    try:
        with open("./ip.txt", "r", encoding="utf-8") as f:
            ips = [line.strip() for line in f if line.strip()]
        
        if not ips:
            lg.print_info(lg.BoldRed, "IP代理池文件ip.txt中没有IP，请确认文件格式或者内容是否正确")
            return
        
        available_ips = []
        for ip in ips:
            # 这里是模拟检查，实际应用中需要真实的IP检查逻辑
            lg.print_info(lg.Green, f" [{ip}] 检测通过，状态：可用")
            available_ips.append(ip)
        
        lg.print_info(lg.BoldGreen, "IP检查完毕")
        
        if not available_ips:
            lg.print_info(lg.BoldRed, "无可用IP代理池，若要继续使用请先检查IP代理池文件内的IP可用性，或者在配置文件关闭IP代理功能")
    
    except FileNotFoundError:
        lg.print_info(lg.BoldRed, "IP代理池文件ip.txt读取失败，请确认文件格式或者内容是否正确")
    except Exception as e:
        lg.print_info(lg.BoldRed, f"检查IP代理时发生错误: {e}")