"""
XueXiTong platform logic for Yatori Python Console
"""

from config.config_manager import JSONDataForConfig, Users


def filter_account(config_data: JSONDataForConfig) -> Users:
    """过滤学习通平台账号"""
    for user in config_data.users:
        if user.account_type == "XUEXITONG":
            return user
    return Users()


def user_login_operation(user: Users):
    """学习通平台用户登录操作"""
    # 这里是占位实现，实际应用中需要具体的登录逻辑
    print(f"学习通平台登录: {user.account}")
    return {"status": "success", "session": "session_data"}


def run_brush_operation(setting, user: Users, operation):
    """学习通平台刷课操作"""
    # 这里是占位实现，实际应用中需要具体的刷课逻辑
    print(f"学习通平台刷课: {user.account}")
    print("学习通平台刷课完成")