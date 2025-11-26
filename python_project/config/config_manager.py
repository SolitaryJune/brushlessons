"""
Configuration Manager for Yatori Python Console
Handles reading and managing configuration files
"""

import json
import os
import sys
import yaml
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from enum import Enum


class AiType(Enum):
    TONGYI = "TONGYI"
    # Add other AI types as needed


@dataclass
class EmailInform:
    sw: int = 0
    smtp_host: str = ""
    smtp_port: int = 0
    user_name: str = ""
    password: str = ""


@dataclass
class BasicSetting:
    completion_tone: int = 1  # 是否开启刷完提示音，0为关闭，1为开启，默认为1
    color_log: int = 1  # 是否为彩色日志，0为关闭彩色日志，1为开启，默认为1
    log_out_file_sw: int = 1  # 是否输出日志文件0代表不输出，1代表输出，默认为1
    log_level: str = "INFO"  # 日志等级，默认INFO
    log_model: int = 0  # 日志模式，0代表以视频提交学时基准打印日志，1代表以一个课程为基准打印信息，默认为0


@dataclass
class AiSetting:
    ai_type: AiType = AiType.TONGYI
    ai_url: str = ""
    model: str = ""
    api_key: str = ""


@dataclass
class ApiQueSetting:
    url: str = ""


@dataclass
class Setting:
    basic_setting: BasicSetting = field(default_factory=BasicSetting)
    email_inform: EmailInform = field(default_factory=EmailInform)
    ai_setting: AiSetting = field(default_factory=AiSetting)
    api_que_setting: ApiQueSetting = field(default_factory=ApiQueSetting)


@dataclass
class CoursesSettings:
    name: str = ""
    include_exams: List[str] = field(default_factory=list)
    exclude_exams: List[str] = field(default_factory=list)


@dataclass
class CoursesCustom:
    we_learn_time: str = ""  # WeLearn设置刷学时的时候范围
    cx_node: int = 0  # 学习通多任务点模式下设置同时任务点数量
    shuffle_sw: int = 0  # 是否打乱顺序学习，1为打乱顺序，0为不打乱
    video_model: int = 0  # 观看视频模式
    auto_exam: int = 0  # 是否自动考试
    exam_auto_submit: int = 0  # 是否自动提交试卷
    exclude_courses: List[str] = field(default_factory=list)
    include_courses: List[str] = field(default_factory=list)
    courses_settings: List[CoursesSettings] = field(default_factory=list)


@dataclass
class Users:
    account_type: str = ""  # 平台类型
    url: str = ""  # 平台URL
    account: str = ""  # 账号
    password: str = ""  # 密码
    is_proxy: int = 0  # 是否代理IP
    inform_emails: List[str] = field(default_factory=list)
    courses_custom: CoursesCustom = field(default_factory=CoursesCustom)


@dataclass
class JSONDataForConfig:
    setting: Setting = field(default_factory=Setting)
    users: List[Users] = field(default_factory=list)


def read_json_config(file_path: str) -> JSONDataForConfig:
    """读取JSON配置文件"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            data = json.loads(content)
            return _parse_config_data(data)
    except Exception as e:
        print(f"Error reading JSON config: {e}")
        sys.exit(1)


def read_config(file_path: str = "./config.yaml") -> JSONDataForConfig:
    """自动识别读取配置文件"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            config_data = yaml.safe_load(file)
            if config_data is None:
                # 如果配置文件为空，创建默认配置
                config_data = {}
            return _parse_config_data(config_data)
    except FileNotFoundError:
        print("找不到配置文件或配置文件内容书写错误")
        sys.exit(1)
    except Exception as e:
        print(f"配置文件读取失败，请检查配置文件填写是否正确: {e}")
        sys.exit(1)


def _parse_config_data(data: Dict[str, Any]) -> JSONDataForConfig:
    """解析配置数据为对象"""
    config = JSONDataForConfig()
    
    # 解析setting
    if 'setting' in data:
        setting_data = data['setting']
        basic_setting_data = setting_data.get('basicSetting', {})
        email_inform_data = setting_data.get('emailInform', {})
        ai_setting_data = setting_data.get('aiSetting', {})
        api_que_setting_data = setting_data.get('apiQueSetting', {})
        
        config.setting = Setting(
            basic_setting=BasicSetting(
                completion_tone=basic_setting_data.get('completionTone', 1),
                color_log=basic_setting_data.get('colorLog', 1),
                log_out_file_sw=basic_setting_data.get('logOutFileSw', 1),
                log_level=basic_setting_data.get('logLevel', 'INFO'),
                log_model=basic_setting_data.get('logModel', 0)
            ),
            email_inform=EmailInform(
                sw=email_inform_data.get('sw', 0),
                smtp_host=email_inform_data.get('smtpHost', ''),
                smtp_port=email_inform_data.get('smtpPort', 0),
                user_name=email_inform_data.get('userName', ''),
                password=email_inform_data.get('password', '')
            ),
            ai_setting=AiSetting(
                ai_type=AiType(ai_setting_data.get('aiType', 'TONGYI')),
                ai_url=ai_setting_data.get('aiUrl', ''),
                model=ai_setting_data.get('model', ''),
                api_key=ai_setting_data.get('API_KEY', '')
            ),
            api_que_setting=ApiQueSetting(
                url=api_que_setting_data.get('url', '')
            )
        )
    
    # 解析users
    if 'users' in data:
        for user_data in data['users']:
            courses_custom_data = user_data.get('coursesCustom', {})
            courses_settings_data = courses_custom_data.get('coursesSettings', [])
            
            courses_settings_list = []
            for cs_data in courses_settings_data:
                courses_settings_list.append(CoursesSettings(
                    name=cs_data.get('name', ''),
                    include_exams=cs_data.get('includeExams', []),
                    exclude_exams=cs_data.get('excludeExams', [])
                ))
            
            user = Users(
                account_type=user_data.get('accountType', ''),
                url=user_data.get('url', ''),
                account=user_data.get('account', ''),
                password=user_data.get('password', ''),
                is_proxy=user_data.get('isProxy', 0),
                inform_emails=user_data.get('informEmails', []),
                courses_custom=CoursesCustom(
                    we_learn_time=courses_custom_data.get('weLearnTime', ''),
                    cx_node=courses_custom_data.get('cxNode', 0),
                    shuffle_sw=courses_custom_data.get('shuffleSw', 0),
                    video_model=courses_custom_data.get('videoModel', 0),
                    auto_exam=courses_custom_data.get('autoExam', 0),
                    exam_auto_submit=courses_custom_data.get('examAutoSubmit', 0),
                    exclude_courses=courses_custom_data.get('excludeCourses', []),
                    include_courses=courses_custom_data.get('includeCourses', []),
                    courses_settings=courses_settings_list
                )
            )
            config.users.append(user)
    
    return config


def cmp_course(course: str, course_list: List[str]) -> bool:
    """比较是否存在对应课程,匹配上了则true，没有匹配上则是false"""
    return course in course_list


def get_user_input(prompt: str) -> str:
    """获取用户输入"""
    return input(prompt).strip()


def str_to_int(s: str) -> int:
    """字符串转整数"""
    try:
        return int(s)
    except ValueError:
        return 0