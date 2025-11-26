"""
Lunch module for Yatori Python Console
Handles the main execution logic of the application
"""

import os
import sys
from typing import List
from config.config_manager import JSONDataForConfig, read_config, get_user_input, str_to_int
from utils.log import LogInit, LOGLEVEL
from utils.proxy import check_proxy_ip
from logic.yinghua import filter_account as yinghua_filter_account, user_login_operation as yinghua_login_op, run_brush_operation as yinghua_brush
from logic.enaea import filter_account as enaea_filter_account, user_login_operation as enaea_login_op, run_brush_operation as enaea_brush
from logic.cqie import filter_account as cqie_filter_account, user_login_operation as cqie_login_op, run_brush_operation as cqie_brush
from logic.xuexitong import filter_account as xuetong_filter_account, user_login_operation as xuetong_login_op, run_brush_operation as xuetong_brush
from logic.ketangx import filter_account as ketangx_filter_account, user_login_operation as ketangx_login_op, run_brush_operation as ketangx_brush
from logic.welearn import filter_account as welearn_filter_account, user_login_operation as welearn_login_op, run_brush_operation as welearn_brush
from logic.icve import filter_account as icve_filter_account, user_login_operation as icve_login_op, run_brush_operation as icve_brush
from utils.console_init import lg


def file_exists(file_name: str) -> bool:
    """检查文件是否存在"""
    return os.path.exists(file_name) and os.path.isfile(file_name)


def Lunch():
    """主执行函数"""
    # 检查config.yaml是否存在
    if not file_exists("./config.yaml"):
        # 不存在使用生成方式建立
        set_config = JSONDataForConfig()
        
        # 设置基本设置
        set_config.setting.basic_setting.completion_tone = 1
        set_config.setting.basic_setting.color_log = 1
        set_config.setting.basic_setting.log_out_file_sw = 1
        set_config.setting.basic_setting.log_level = "INFO"
        set_config.setting.basic_setting.log_model = 0
        
        set_config.setting.ai_setting.ai_type = "TONGYI"
        set_config.setting.api_que_setting.url = "http://localhost:8083"
        
        account_type = get_user_input("请输入平台类型 (如 YINGHUA)(全大写): ")
        url = get_user_input("请输入平台的URL链接 (可留空): ")
        account = get_user_input("请输入账号: ")
        password = get_user_input("请输入密码: ")
        
        video_model = get_user_input("请输入刷视频模式 (0-不刷, 1-普通模式, 2-暴力模式, 3-去红模式): ")
        auto_exam = get_user_input("是否自动考试? (0-不考试, 1-AI考试, 2-外部题库对接考试): ")
        exam_auto_submit = get_user_input("考完试是否自动提交试卷? (0-否, 1-是): ")
        include_courses = get_user_input("请输入需要包含的课程名称，多个用(英文逗号)分隔(可留空): ")
        exclude_courses = get_user_input("请输入需要排除的课程名称，多个用(英文逗号)分隔(可留空): ")
        
        def clean_string_slice(s: str) -> List[str]:
            if not s:
                return []
            parts = [part.strip() for part in s.split(",") if part.strip()]
            return parts
        
        from config.config_manager import Users, CoursesCustom
        user = Users(
            account_type=account_type,
            url=url,
            account=account,
            password=password,
            courses_custom=CoursesCustom(
                video_model=str_to_int(video_model),
                auto_exam=str_to_int(auto_exam),
                exam_auto_submit=str_to_int(exam_auto_submit),
                include_courses=clean_string_slice(include_courses),
                exclude_courses=clean_string_slice(exclude_courses),
            )
        )
        set_config.users.append(user)
        
        import yaml
        with open("./config.yaml", "w", encoding="utf-8") as f:
            yaml.dump(set_config.__dict__, f, default_flow_style=False, allow_unicode=True)
    
    # 读取配置文件
    config_json = read_config("./config.yaml")
    
    # 初始化日志配置
    LogInit(LOGLEVEL[config_json.setting.basic_setting.log_level], 
            config_json.setting.basic_setting.log_out_file_sw == 1, 
            config_json.setting.basic_setting.color_log, 
            "./assets/log")
    
    # 配置文件检查模块
    config_json_check(config_json)
    
    # 是否开启IP代理池
    check_proxy_ip()
    
    # 执行刷课任务
    brush_block(config_json)
    lg.print_info(lg.Red, "Yatori --- ", "所有任务执行完毕")


def brush_block(config_data: JSONDataForConfig):
    """刷课执行块"""
    # 统一登录模块
    ying_hua_account = yinghua_filter_account(config_data)
    ying_hua_operation = yinghua_login_op(ying_hua_account)
    
    enaea_account = enaea_filter_account(config_data)
    enaea_operation = enaea_login_op(enaea_account)
    
    cqie_account = cqie_filter_account(config_data)
    cqie_operation = cqie_login_op(cqie_account)
    
    xue_xi_tong_account = xuetong_filter_account(config_data)
    xue_xi_tong_operation = xuetong_login_op(xue_xi_tong_account)
    
    ketangx_account = ketangx_filter_account(config_data)
    ketangx_operation = ketangx_login_op(ketangx_account)
    
    welearn_account = welearn_filter_account(config_data)
    welearn_operation = welearn_login_op(welearn_account)
    
    icve_account = icve_filter_account(config_data)
    icve_operation = icve_login_op(icve_account)
    
    # 统一刷课
    import threading
    
    # 英华
    yinghua_thread = threading.Thread(target=yinghua_brush, args=(config_data.setting, ying_hua_account, ying_hua_operation))
    yinghua_thread.start()
    
    # 学习公社
    enaea_thread = threading.Thread(target=enaea_brush, args=(config_data.setting, enaea_account, enaea_operation))
    enaea_thread.start()
    
    # 重庆工程学院CQIE
    cqie_thread = threading.Thread(target=cqie_brush, args=(config_data.setting, cqie_account, cqie_operation))
    cqie_thread.start()
    
    # 学习通
    xuetong_thread = threading.Thread(target=xuetong_brush, args=(config_data.setting, xue_xi_tong_account, xue_xi_tong_operation))
    xuetong_thread.start()
    
    # 码上研训
    ketangx_thread = threading.Thread(target=ketangx_brush, args=(config_data.setting, ketangx_account, ketangx_operation))
    ketangx_thread.start()
    
    # WeLearn
    welearn_thread = threading.Thread(target=welearn_brush, args=(config_data.setting, welearn_account, welearn_operation))
    welearn_thread.start()
    
    # ICVE
    icve_thread = threading.Thread(target=icve_brush, args=(config_data.setting, icve_account, icve_operation))
    icve_thread.start()
    
    # 等待所有线程完成
    yinghua_thread.join()
    enaea_thread.join()
    cqie_thread.join()
    xuetong_thread.join()
    ketangx_thread.join()
    welearn_thread.join()
    icve_thread.join()


def config_json_check(config_data: JSONDataForConfig):
    """配置文件检测检验"""
    if len(config_data.users) == 0:
        lg.print_info(lg.BoldRed, "请先在config文件中配置好相应账号")
        os.exit(0)
    
    # 防止用户填完整url
    for i, v in enumerate(config_data.users):
        if v.account_type == "YINGHUA":
            if not v.url.startswith("http"):
                lg.print_info(lg.BoldRed, "账号", v.account, "未配置正确url，请先在config文件中配置好相应账号信息")
                os.exit(0)
            split = v.url.split("/")
            config_data.users[i].url = split[0] + "/" + split[1] + "/" + split[2]


def check_proxy_ip():
    """检查代理IP是否为正常"""
    # 这里需要根据实际情况实现
    pass