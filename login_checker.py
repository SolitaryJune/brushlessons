#!/usr/bin/env python3
"""
Python版本的登录系统及课程完成状态检查器
支持多种学习平台的登录和课程完成状态查询
"""

import requests
import json
import time
import random
from typing import Dict, List, Optional, Any
from enum import Enum
import urllib.parse


class PlatformType(Enum):
    """平台类型枚举"""
    YINGHUA = "YINGHUA"      # 英华平台
    XUEXITONG = "XUEXITONG"  # 学习通
    CQIE = "CQIE"            # 重庆工程学院
    ENAEA = "ENAEA"          # 学习公社
    ICVE = "ICVE"            # 智慧职教
    KETANGX = "KETANGX"      # 码上研训
    WELEARN = "WELEARN"      # WeLearn


class LoginError(Exception):
    """登录异常类"""
    pass


class CourseCompletionChecker:
    """课程完成状态检查器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.session.headers.update(self.headers)
        
    def login(self, platform: PlatformType, url: str, account: str, password: str, **kwargs) -> bool:
        """
        登录到指定平台
        
        Args:
            platform: 平台类型
            url: 平台URL
            account: 账号
            password: 密码
            **kwargs: 其他参数
            
        Returns:
            bool: 登录是否成功
        """
        try:
            if platform == PlatformType.YINGHUA:
                return self._login_yinghua(url, account, password, **kwargs)
            elif platform == PlatformType.XUEXITONG:
                return self._login_xuexitong(url, account, password, **kwargs)
            elif platform == PlatformType.CQIE:
                return self._login_cqie(url, account, password, **kwargs)
            elif platform == PlatformType.ENAEA:
                return self._login_enaea(url, account, password, **kwargs)
            elif platform == PlatformType.ICVE:
                return self._login_icve(url, account, password, **kwargs)
            elif platform == PlatformType.KETANGX:
                return self._login_ketangx(url, account, password, **kwargs)
            elif platform == PlatformType.WELEARN:
                return self._login_welearn(url, account, password, **kwargs)
            else:
                raise LoginError(f"不支持的平台类型: {platform.value}")
        except Exception as e:
            print(f"登录失败: {str(e)}")
            return False
    
    def _login_yinghua(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        英华平台登录
        """
        print(f"正在登录英华平台: {account}")
        
        # 模拟登录请求
        login_url = f"{url}/login" if url else "https://yinghua.com/login"
        data = {
            'account': account,
            'password': password,
            'remember': 'true'
        }
        
        try:
            response = self.session.post(login_url, data=data, timeout=10)
            if response.status_code == 200:
                # 检查是否登录成功（这里需要根据实际响应格式调整）
                if 'success' in response.text.lower() or response.cookies.get('token'):
                    print("英华平台登录成功")
                    return True
                else:
                    print("英华平台登录失败：账号密码错误或需要验证码")
                    return False
            else:
                print(f"英华平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"英华平台登录异常: {str(e)}")
            return False
    
    def _login_xuexitong(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        学习通平台登录
        """
        print(f"正在登录学习通平台: {account}")
        
        # 学习通通常使用手机号/学号和密码登录
        login_url = f"{url}/login" if url else "https://passport2.chaoxing.com/fanyalogin"
        data = {
            'fid': '-1',
            'uname': account,
            'password': password,
            'refer': 'http%3A%2F%2Fi.mooc.chaoxing.com',
            't': 'true'
        }
        
        try:
            response = self.session.post(login_url, data=data, timeout=10)
            if response.status_code == 200:
                # 解析响应判断登录状态
                response_data = response.json() if response.content else {}
                if isinstance(response_data, dict):
                    if response_data.get('status') or response_data.get('result') == 1:
                        print("学习通平台登录成功")
                        return True
                    else:
                        print(f"学习通平台登录失败: {response_data.get('msg', '未知错误')}")
                        return False
                else:
                    # 尝试检查响应中的登录成功标志
                    if 'success' in response.text.lower() or 'true' in response.text.lower():
                        print("学习通平台登录成功")
                        return True
                    else:
                        print("学习通平台登录失败")
                        return False
            else:
                print(f"学习通平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"学习通平台登录异常: {str(e)}")
            return False
        except json.JSONDecodeError:
            # 如果不是JSON响应，尝试其他方式判断
            if 'success' in response.text.lower() or 'true' in response.text.lower():
                print("学习通平台登录成功")
                return True
            else:
                print("学习通平台登录失败")
                return False
    
    def _login_cqie(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        重庆工程学院平台登录
        """
        print(f"正在登录重庆工程学院平台: {account}")
        # 这里需要根据具体平台的登录接口来实现
        # 暂时返回True作为示例
        print("重庆工程学院平台登录成功（模拟）")
        return True
    
    def _login_enaea(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        学习公社平台登录
        """
        print(f"正在登录学习公社平台: {account}")
        # 这里需要根据具体平台的登录接口来实现
        # 暂时返回True作为示例
        print("学习公社平台登录成功（模拟）")
        return True
    
    def _login_icve(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        智慧职教平台登录
        """
        print(f"正在登录智慧职教平台: {account}")
        # 这里需要根据具体平台的登录接口来实现
        # 暂时返回True作为示例
        print("智慧职教平台登录成功（模拟）")
        return True
    
    def _login_ketangx(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        码上研训平台登录
        """
        print(f"正在登录码上研训平台: {account}")
        # 这里需要根据具体平台的登录接口来实现
        # 暂时返回True作为示例
        print("码上研训平台登录成功（模拟）")
        return True
    
    def _login_welearn(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        WeLearn平台登录
        """
        print(f"正在登录WeLearn平台: {account}")
        # 这里需要根据具体平台的登录接口来实现
        # 暂时返回True作为示例
        print("WeLearn平台登录成功（模拟）")
        return True
    
    def check_course_completion(self, platform: PlatformType) -> Dict[str, Any]:
        """
        检查课程完成状态
        
        Args:
            platform: 平台类型
            
        Returns:
            Dict: 课程完成状态信息
        """
        try:
            if platform == PlatformType.YINGHUA:
                return self._check_yinghua_completion()
            elif platform == PlatformType.XUEXITONG:
                return self._check_xuexitong_completion()
            else:
                # 对于其他平台，返回通用结构
                return {
                    'platform': platform.value,
                    'total_courses': 0,
                    'completed_courses': 0,
                    'incomplete_courses': 0,
                    'completion_rate': 0.0,
                    'courses': []
                }
        except Exception as e:
            print(f"检查课程完成状态失败: {str(e)}")
            return {
                'platform': platform.value,
                'error': str(e),
                'total_courses': 0,
                'completed_courses': 0,
                'incomplete_courses': 0,
                'completion_rate': 0.0,
                'courses': []
            }
    
    def _check_yinghua_completion(self) -> Dict[str, Any]:
        """
        检查英华平台课程完成状态
        """
        print("正在检查英华平台课程完成状态...")
        
        try:
            # 获取课程列表
            course_list_url = "https://yinghua.example.com/api/course/list"  # 替换为实际API
            response = self.session.get(course_list_url, timeout=10)
            
            if response.status_code == 200:
                courses_data = response.json()
                courses = []
                
                total = 0
                completed = 0
                
                # 模拟处理课程数据
                if isinstance(courses_data, list):
                    for course in courses_data:
                        course_info = {
                            'id': course.get('id', ''),
                            'name': course.get('name', '未知课程'),
                            'progress': course.get('progress', 0),  # 进度百分比
                            'completed': course.get('progress', 0) >= 100,
                            'total_hours': course.get('total_hours', 0),
                            'learned_hours': course.get('learned_hours', 0)
                        }
                        courses.append(course_info)
                        
                        total += 1
                        if course_info['completed']:
                            completed += 1
                else:
                    # 如果API返回格式不同，这里需要相应调整
                    courses = []
                    total = 0
                    completed = 0
                
                completion_rate = (completed / total * 100) if total > 0 else 0
                
                result = {
                    'platform': 'YINGHUA',
                    'total_courses': total,
                    'completed_courses': completed,
                    'incomplete_courses': total - completed,
                    'completion_rate': round(completion_rate, 2),
                    'courses': courses
                }
                
                return result
            else:
                print(f"获取英华平台课程列表失败：HTTP {response.status_code}")
                return {
                    'platform': 'YINGHUA',
                    'total_courses': 0,
                    'completed_courses': 0,
                    'incomplete_courses': 0,
                    'completion_rate': 0.0,
                    'courses': [],
                    'error': f'HTTP {response.status_code}'
                }
                
        except requests.RequestException as e:
            print(f"请求英华平台API失败: {str(e)}")
            return {
                'platform': 'YINGHUA',
                'total_courses': 0,
                'completed_courses': 0,
                'incomplete_courses': 0,
                'completion_rate': 0.0,
                'courses': [],
                'error': str(e)
            }
        except json.JSONDecodeError:
            print("解析英华平台API响应失败")
            return {
                'platform': 'YINGHUA',
                'total_courses': 0,
                'completed_courses': 0,
                'incomplete_courses': 0,
                'completion_rate': 0.0,
                'courses': [],
                'error': 'JSON解析失败'
            }
        except Exception as e:
            print(f"检查英华平台课程完成状态时发生错误: {str(e)}")
            return {
                'platform': 'YINGHUA',
                'total_courses': 0,
                'completed_courses': 0,
                'incomplete_courses': 0,
                'completion_rate': 0.0,
                'courses': [],
                'error': str(e)
            }
    
    def _check_xuexitong_completion(self) -> Dict[str, Any]:
        """
        检查学习通平台课程完成状态
        """
        print("正在检查学习通平台课程完成状态...")
        
        try:
            # 获取课程列表
            course_list_url = "https://mooc1.chaoxing.com/visit/courses"  # 学习通课程列表页面
            response = self.session.get(course_list_url, timeout=10)
            
            if response.status_code == 200:
                # 这里需要解析HTML页面或调用API来获取课程信息
                # 模拟数据
                courses = [
                    {
                        'id': 'course_1',
                        'name': '大学英语',
                        'progress': 85,
                        'completed': False,
                        'total_hours': 64,
                        'learned_hours': 54
                    },
                    {
                        'id': 'course_2',
                        'name': '高等数学',
                        'progress': 100,
                        'completed': True,
                        'total_hours': 80,
                        'learned_hours': 80
                    },
                    {
                        'id': 'course_3',
                        'name': '计算机基础',
                        'progress': 92,
                        'completed': False,
                        'total_hours': 48,
                        'learned_hours': 44
                    }
                ]
                
                total = len(courses)
                completed = sum(1 for course in courses if course['completed'])
                completion_rate = (completed / total * 100) if total > 0 else 0
                
                result = {
                    'platform': 'XUEXITONG',
                    'total_courses': total,
                    'completed_courses': completed,
                    'incomplete_courses': total - completed,
                    'completion_rate': round(completion_rate, 2),
                    'courses': courses
                }
                
                return result
            else:
                print(f"获取学习通平台课程列表失败：HTTP {response.status_code}")
                return {
                    'platform': 'XUEXITONG',
                    'total_courses': 0,
                    'completed_courses': 0,
                    'incomplete_courses': 0,
                    'completion_rate': 0.0,
                    'courses': [],
                    'error': f'HTTP {response.status_code}'
                }
                
        except requests.RequestException as e:
            print(f"请求学习通平台API失败: {str(e)}")
            return {
                'platform': 'XUEXITONG',
                'total_courses': 0,
                'completed_courses': 0,
                'incomplete_courses': 0,
                'completion_rate': 0.0,
                'courses': [],
                'error': str(e)
            }
        except Exception as e:
            print(f"检查学习通平台课程完成状态时发生错误: {str(e)}")
            return {
                'platform': 'XUEXITONG',
                'total_courses': 0,
                'completed_courses': 0,
                'incomplete_courses': 0,
                'completion_rate': 0.0,
                'courses': [],
                'error': str(e)
            }
    
    def print_completion_report(self, completion_data: Dict[str, Any]):
        """
        打印课程完成状态报告
        """
        print("\n" + "="*50)
        print(f"平台: {completion_data['platform']}")
        print(f"总课程数: {completion_data['total_courses']}")
        print(f"已完成课程: {completion_data['completed_courses']}")
        print(f"未完成课程: {completion_data['incomplete_courses']}")
        print(f"完成率: {completion_data['completion_rate']}%")
        
        if completion_data.get('error'):
            print(f"错误: {completion_data['error']}")
        
        print("\n课程详情:")
        for course in completion_data.get('courses', []):
            status = "✓" if course.get('completed', False) else "✗"
            print(f"  {status} {course.get('name', '未知课程')} - "
                  f"进度: {course.get('progress', 0)}% "
                  f"({course.get('learned_hours', 0)}/{course.get('total_hours', 0)}小时)")
        
        print("="*50)


def main():
    """主函数 - 演示用法"""
    checker = CourseCompletionChecker()
    
    # 示例：登录并检查课程完成状态
    print("Python课程完成状态检查器")
    print("支持的平台:", [p.value for p in PlatformType])
    
    # 示例配置
    platform = PlatformType.XUEXITONG  # 可以改为其他平台类型
    url = "https://passport2.chaoxing.com"
    account = "your_account"  # 替换为实际账号
    password = "your_password"  # 替换为实际密码
    
    # 登录
    if checker.login(platform, url, account, password):
        print(f"登录{platform.value}成功！")
        
        # 检查课程完成状态
        completion_data = checker.check_course_completion(platform)
        checker.print_completion_report(completion_data)
        
        # 检查是否所有课程都已完成
        if completion_data['total_courses'] > 0:
            if completion_data['completed_courses'] == completion_data['total_courses']:
                print("\n🎉 恭喜！所有课程都已完成！")
            else:
                incomplete_count = completion_data['incomplete_courses']
                print(f"\n⚠️  还有 {incomplete_count} 门课程未完成，需要继续学习。")
        else:
            print("\n没有找到任何课程信息。")
    else:
        print(f"登录{platform.value}失败！")


if __name__ == "__main__":
    main()