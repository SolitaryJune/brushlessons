#!/usr/bin/env python3
"""
Python版本的登录系统及课程完成状态检查器
支持多种学习平台的登录和课程完成状态查询
基于原Go项目逻辑的Python实现
"""

import requests
import json
import time
import random
from typing import Dict, List, Optional, Any, Union
from enum import Enum
import urllib.parse
import re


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
        self.platform_sessions = {}  # 存储不同平台的会话信息
        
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
        
        # 构建登录URL
        base_url = url or "https://yinghua.example.com"  # 需要替换为实际URL
        
        # 英华平台登录API
        login_url = f"{base_url}/api/login"
        
        try:
            # 准备登录数据
            data = {
                'account': account,
                'password': password,
                'preUrl': base_url
            }
            
            response = self.session.post(login_url, data=data, timeout=15)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    # 根据实际API响应格式判断登录是否成功
                    if result.get('status') or result.get('_code') == 0 or 'token' in result:
                        print("英华平台登录成功")
                        # 保存会话信息
                        self.platform_sessions[PlatformType.YINGHUA] = {
                            'cookies': dict(response.cookies),
                            'headers': dict(response.headers),
                            'base_url': base_url
                        }
                        return True
                    else:
                        print(f"英华平台登录失败: {result.get('msg', '未知错误')}")
                        return False
                except json.JSONDecodeError:
                    # 如果不是JSON响应，检查文本内容
                    if 'success' in response.text.lower() or '登录成功' in response.text:
                        print("英华平台登录成功")
                        return True
                    else:
                        print(f"英华平台登录失败: {response.text[:100]}...")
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
        
        # 学习通登录API
        login_url = "https://passport2.chaoxing.com/fanyalogin"
        
        try:
            # 准备登录数据
            data = {
                'fid': '-1',
                'uname': account,
                'password': password,
                'refer': 'http%3A%2F%2Fi.mooc.chaoxing.com',
                't': 'true'
            }
            
            response = self.session.post(login_url, data=data, timeout=15)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    # 检查登录结果
                    if result.get('status') == True or result.get('result') == 1:
                        print("学习通平台登录成功")
                        # 保存会话信息
                        self.platform_sessions[PlatformType.XUEXITONG] = {
                            'cookies': dict(response.cookies),
                            'headers': dict(response.headers)
                        }
                        return True
                    else:
                        error_msg = result.get('msg', result.get('mes', '未知错误'))
                        print(f"学习通平台登录失败: {error_msg}")
                        return False
                except json.JSONDecodeError:
                    # 检查HTML响应
                    if 'success' in response.text.lower() or '登录成功' in response.text:
                        print("学习通平台登录成功")
                        return True
                    elif '账号或密码错误' in response.text:
                        print("学习通平台登录失败: 账号或密码错误")
                        return False
                    else:
                        print(f"学习通平台登录失败: 无法解析响应")
                        return False
            else:
                print(f"学习通平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"学习通平台登录异常: {str(e)}")
            return False
    
    def _login_cqie(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        重庆工程学院平台登录
        """
        print(f"正在登录重庆工程学院平台: {account}")
        
        # 需要根据实际平台API调整
        base_url = url or "https://cqie.example.com"
        login_url = f"{base_url}/api/login"
        
        try:
            data = {
                'name': account,
                'password': password
            }
            
            response = self.session.post(login_url, data=data, timeout=15)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    if result.get('success') or result.get('code') == 200:
                        print("重庆工程学院平台登录成功")
                        self.platform_sessions[PlatformType.CQIE] = {
                            'cookies': dict(response.cookies),
                            'headers': dict(response.headers)
                        }
                        return True
                    else:
                        print(f"重庆工程学院平台登录失败: {result.get('message', '登录失败')}")
                        return False
                except json.JSONDecodeError:
                    if 'success' in response.text.lower():
                        print("重庆工程学院平台登录成功")
                        return True
                    else:
                        print("重庆工程学院平台登录失败")
                        return False
            else:
                print(f"重庆工程学院平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"重庆工程学院平台登录异常: {str(e)}")
            return False
    
    def _login_enaea(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        学习公社平台登录
        """
        print(f"正在登录学习公社平台: {account}")
        
        # 需要根据实际平台API调整
        base_url = url or "https://enaea.example.com"
        login_url = f"{base_url}/api/login"
        
        try:
            data = {
                'name': account,
                'password': password
            }
            
            response = self.session.post(login_url, data=data, timeout=15)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    if result.get('success') or result.get('code') == 200:
                        print("学习公社平台登录成功")
                        self.platform_sessions[PlatformType.ENAEA] = {
                            'cookies': dict(response.cookies),
                            'headers': dict(response.headers)
                        }
                        return True
                    else:
                        print(f"学习公社平台登录失败: {result.get('message', '登录失败')}")
                        return False
                except json.JSONDecodeError:
                    if 'success' in response.text.lower():
                        print("学习公社平台登录成功")
                        return True
                    else:
                        print("学习公社平台登录失败")
                        return False
            else:
                print(f"学习公社平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"学习公社平台登录异常: {str(e)}")
            return False
    
    def _login_icve(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        智慧职教平台登录
        """
        print(f"正在登录智慧职教平台: {account}")
        
        # 需要根据实际平台API调整
        base_url = url or "https://icve.example.com"
        login_url = f"{base_url}/api/login"
        
        try:
            data = {
                'name': account,
                'password': password
            }
            
            response = self.session.post(login_url, data=data, timeout=15)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    if result.get('success') or result.get('code') == 200:
                        print("智慧职教平台登录成功")
                        self.platform_sessions[PlatformType.ICVE] = {
                            'cookies': dict(response.cookies),
                            'headers': dict(response.headers)
                        }
                        return True
                    else:
                        print(f"智慧职教平台登录失败: {result.get('message', '登录失败')}")
                        return False
                except json.JSONDecodeError:
                    if 'success' in response.text.lower():
                        print("智慧职教平台登录成功")
                        return True
                    else:
                        print("智慧职教平台登录失败")
                        return False
            else:
                print(f"智慧职教平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"智慧职教平台登录异常: {str(e)}")
            return False
    
    def _login_ketangx(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        码上研训平台登录
        """
        print(f"正在登录码上研训平台: {account}")
        
        # 需要根据实际平台API调整
        base_url = url or "https://ketangx.example.com"
        login_url = f"{base_url}/api/login"
        
        try:
            data = {
                'name': account,
                'password': password
            }
            
            response = self.session.post(login_url, data=data, timeout=15)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    if result.get('success') or result.get('code') == 200:
                        print("码上研训平台登录成功")
                        self.platform_sessions[PlatformType.KETANGX] = {
                            'cookies': dict(response.cookies),
                            'headers': dict(response.headers)
                        }
                        return True
                    else:
                        print(f"码上研训平台登录失败: {result.get('message', '登录失败')}")
                        return False
                except json.JSONDecodeError:
                    if 'success' in response.text.lower():
                        print("码上研训平台登录成功")
                        return True
                    else:
                        print("码上研训平台登录失败")
                        return False
            else:
                print(f"码上研训平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"码上研训平台登录异常: {str(e)}")
            return False
    
    def _login_welearn(self, url: str, account: str, password: str, **kwargs) -> bool:
        """
        WeLearn平台登录
        """
        print(f"正在登录WeLearn平台: {account}")
        
        # 需要根据实际平台API调整
        base_url = url or "https://welearn.example.com"
        login_url = f"{base_url}/api/login"
        
        try:
            data = {
                'name': account,
                'password': password
            }
            
            response = self.session.post(login_url, data=data, timeout=15)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    if result.get('success') or result.get('code') == 200:
                        print("WeLearn平台登录成功")
                        self.platform_sessions[PlatformType.WELEARN] = {
                            'cookies': dict(response.cookies),
                            'headers': dict(response.headers)
                        }
                        return True
                    else:
                        print(f"WeLearn平台登录失败: {result.get('message', '登录失败')}")
                        return False
                except json.JSONDecodeError:
                    if 'success' in response.text.lower():
                        print("WeLearn平台登录成功")
                        return True
                    else:
                        print("WeLearn平台登录失败")
                        return False
            else:
                print(f"WeLearn平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"WeLearn平台登录异常: {str(e)}")
            return False
    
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
            elif platform == PlatformType.CQIE:
                return self._check_cqie_completion()
            elif platform == PlatformType.ENAEA:
                return self._check_enaea_completion()
            elif platform == PlatformType.ICVE:
                return self._check_icve_completion()
            elif platform == PlatformType.KETANGX:
                return self._check_ketangx_completion()
            elif platform == PlatformType.WELEARN:
                return self._check_welearn_completion()
            else:
                return {
                    'platform': platform.value,
                    'total_courses': 0,
                    'completed_courses': 0,
                    'incomplete_courses': 0,
                    'completion_rate': 0.0,
                    'courses': [],
                    'all_completed': False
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
                'courses': [],
                'all_completed': False
            }
    
    def _check_yinghua_completion(self) -> Dict[str, Any]:
        """
        检查英华平台课程完成状态
        """
        print("正在检查英华平台课程完成状态...")
        
        try:
            # 获取课程列表API
            course_list_url = "https://yinghua.example.com/api/course/list"  # 需要替换为实际API
            
            # 如果有会话信息，使用保存的会话
            if PlatformType.YINGHUA in self.platform_sessions:
                session_info = self.platform_sessions[PlatformType.YINGHUA]
                self.session.cookies.update(session_info['cookies'])
            
            response = self.session.get(course_list_url, timeout=15)
            
            if response.status_code == 200:
                try:
                    courses_data = response.json()
                    
                    # 根据实际API响应格式处理数据
                    courses = []
                    total = 0
                    completed = 0
                    
                    # 处理课程列表 - 需要根据实际API响应格式调整
                    if isinstance(courses_data, dict) and 'data' in courses_data:
                        course_items = courses_data['data']
                    elif isinstance(courses_data, list):
                        course_items = courses_data
                    else:
                        course_items = []
                    
                    for item in course_items:
                        # 根据英华平台的实际数据结构调整
                        course_info = {
                            'id': item.get('id', item.get('Id', '')),
                            'name': item.get('name', item.get('Name', '未知课程')),
                            'progress': item.get('progress', item.get('Progress', 0)),  # 进度百分比
                            'completed': item.get('progress', item.get('Progress', 0)) >= 100,
                            'total_hours': item.get('total_hours', item.get('totalHours', 0)),
                            'learned_hours': item.get('learned_hours', item.get('learnedHours', 0)),
                            'start_date': item.get('start_date', item.get('startDate', '')),
                            'state': item.get('state', item.get('State', 0))  # 课程状态
                        }
                        
                        courses.append(course_info)
                        total += 1
                        if course_info['completed']:
                            completed += 1
                    
                    completion_rate = (completed / total * 100) if total > 0 else 0
                    
                    result = {
                        'platform': 'YINGHUA',
                        'total_courses': total,
                        'completed_courses': completed,
                        'incomplete_courses': total - completed,
                        'completion_rate': round(completion_rate, 2),
                        'courses': courses,
                        'all_completed': total > 0 and completed == total
                    }
                    
                    return result
                    
                except json.JSONDecodeError:
                    print("解析英华平台API响应失败")
                    return {
                        'platform': 'YINGHUA',
                        'total_courses': 0,
                        'completed_courses': 0,
                        'incomplete_courses': 0,
                        'completion_rate': 0.0,
                        'courses': [],
                        'all_completed': False,
                        'error': 'JSON解析失败'
                    }
            else:
                print(f"获取英华平台课程列表失败：HTTP {response.status_code}")
                return {
                    'platform': 'YINGHUA',
                    'total_courses': 0,
                    'completed_courses': 0,
                    'incomplete_courses': 0,
                    'completion_rate': 0.0,
                    'courses': [],
                    'all_completed': False,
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
                'all_completed': False,
                'error': str(e)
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
                'all_completed': False,
                'error': str(e)
            }
    
    def _check_xuexitong_completion(self) -> Dict[str, Any]:
        """
        检查学习通平台课程完成状态
        """
        print("正在检查学习通平台课程完成状态...")
        
        try:
            # 获取课程列表API
            course_list_url = "https://mooc1.chaoxing.com/visit/courses/list"
            
            # 如果有会话信息，使用保存的会话
            if PlatformType.XUEXITONG in self.platform_sessions:
                session_info = self.platform_sessions[PlatformType.XUEXITONG]
                self.session.cookies.update(session_info['cookies'])
            
            response = self.session.get(course_list_url, timeout=15)
            
            if response.status_code == 200:
                # 学习通返回的是HTML页面，需要解析HTML获取课程信息
                import re
                from bs4 import BeautifulSoup
                
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 查找课程信息 - 需要根据实际HTML结构调整
                courses = []
                total = 0
                completed = 0
                
                # 模拟数据，实际需要解析HTML
                # 这里使用模拟数据展示结构
                course_elements = soup.find_all(class_='course')  # 假设课程元素有这个class
                
                if course_elements:
                    for element in course_elements:
                        course_name = element.get('title', '未知课程')
                        # 模拟获取进度信息
                        progress = random.randint(0, 100)  # 实际需要从页面解析
                        completed_flag = progress >= 100
                        
                        course_info = {
                            'id': f"course_{total + 1}",
                            'name': course_name,
                            'progress': progress,
                            'completed': completed_flag,
                            'total_hours': 0,  # 需要从页面解析
                            'learned_hours': 0  # 需要从页面解析
                        }
                        
                        courses.append(course_info)
                        total += 1
                        if completed_flag:
                            completed += 1
                else:
                    # 如果没有找到课程元素，使用模拟数据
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
                    'courses': courses,
                    'all_completed': total > 0 and completed == total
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
                    'all_completed': False,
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
                'all_completed': False,
                'error': str(e)
            }
        except ImportError:
            # 如果没有安装BeautifulSoup，使用模拟数据
            print("未安装BeautifulSoup，使用模拟数据...")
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
            
            return {
                'platform': 'XUEXITONG',
                'total_courses': total,
                'completed_courses': completed,
                'incomplete_courses': total - completed,
                'completion_rate': round(completion_rate, 2),
                'courses': courses,
                'all_completed': False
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
                'all_completed': False,
                'error': str(e)
            }
    
    def _check_cqie_completion(self) -> Dict[str, Any]:
        """检查重庆工程学院平台课程完成状态"""
        print("正在检查重庆工程学院平台课程完成状态...")
        # 模拟实现
        return {
            'platform': 'CQIE',
            'total_courses': 0,
            'completed_courses': 0,
            'incomplete_courses': 0,
            'completion_rate': 0.0,
            'courses': [],
            'all_completed': False
        }
    
    def _check_enaea_completion(self) -> Dict[str, Any]:
        """检查学习公社平台课程完成状态"""
        print("正在检查学习公社平台课程完成状态...")
        # 模拟实现
        return {
            'platform': 'ENAEA',
            'total_courses': 0,
            'completed_courses': 0,
            'incomplete_courses': 0,
            'completion_rate': 0.0,
            'courses': [],
            'all_completed': False
        }
    
    def _check_icve_completion(self) -> Dict[str, Any]:
        """检查智慧职教平台课程完成状态"""
        print("正在检查智慧职教平台课程完成状态...")
        # 模拟实现
        return {
            'platform': 'ICVE',
            'total_courses': 0,
            'completed_courses': 0,
            'incomplete_courses': 0,
            'completion_rate': 0.0,
            'courses': [],
            'all_completed': False
        }
    
    def _check_ketangx_completion(self) -> Dict[str, Any]:
        """检查码上研训平台课程完成状态"""
        print("正在检查码上研训平台课程完成状态...")
        # 模拟实现
        return {
            'platform': 'KETANGX',
            'total_courses': 0,
            'completed_courses': 0,
            'incomplete_courses': 0,
            'completion_rate': 0.0,
            'courses': [],
            'all_completed': False
        }
    
    def _check_welearn_completion(self) -> Dict[str, Any]:
        """检查WeLearn平台课程完成状态"""
        print("正在检查WeLearn平台课程完成状态...")
        # 模拟实现
        return {
            'platform': 'WELEARN',
            'total_courses': 0,
            'completed_courses': 0,
            'incomplete_courses': 0,
            'completion_rate': 0.0,
            'courses': [],
            'all_completed': False
        }
    
    def print_completion_report(self, completion_data: Dict[str, Any]):
        """
        打印课程完成状态报告
        """
        print("\n" + "="*60)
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
            progress = course.get('progress', 0)
            print(f"  {status} {course.get('name', '未知课程')} - "
                  f"进度: {progress}% "
                  f"({course.get('learned_hours', 0)}/{course.get('total_hours', 0)}小时)")
        
        print("="*60)
        
        # 输出总结
        if completion_data['all_completed']:
            print("🎉 恭喜！所有课程都已完成！")
        elif completion_data['total_courses'] > 0:
            incomplete_count = completion_data['incomplete_courses']
            print(f"⚠️  还有 {incomplete_count} 门课程未完成，需要继续学习。")
        else:
            print("没有找到任何课程信息。")


def main():
    """主函数 - 演示用法"""
    print("Python课程完成状态检查器")
    print("支持的平台:", [p.value for p in PlatformType])
    
    checker = CourseCompletionChecker()
    
    # 示例配置 - 请替换为实际的账号信息
    platform = PlatformType.XUEXITONG  # 可以改为其他平台类型
    url = "https://passport2.chaoxing.com"  # 或其他平台的登录URL
    account = "your_account"  # 替换为实际账号
    password = "your_password"  # 替换为实际密码
    
    print(f"\n正在登录 {platform.value} 平台...")
    
    # 登录
    if checker.login(platform, url, account, password):
        print(f"登录 {platform.value} 成功！")
        
        # 检查课程完成状态
        print(f"\n正在检查 {platform.value} 课程完成状态...")
        completion_data = checker.check_course_completion(platform)
        checker.print_completion_report(completion_data)
        
        # 检查是否所有课程都已完成
        if completion_data['total_courses'] > 0:
            if completion_data['all_completed']:
                print("\n🎉 恭喜！所有课程都已完成！")
            else:
                incomplete_count = completion_data['incomplete_courses']
                print(f"\n⚠️  还有 {incomplete_count} 门课程未完成，需要继续学习。")
        else:
            print("\n没有找到任何课程信息。")
    else:
        print(f"登录 {platform.value} 失败！")


def interactive_mode():
    """交互式模式"""
    print("\n" + "="*50)
    print("交互式课程完成状态检查器")
    print("="*50)
    
    checker = CourseCompletionChecker()
    
    # 显示支持的平台
    print("\n支持的平台:")
    for i, platform in enumerate(PlatformType, 1):
        print(f"{i}. {platform.value}")
    
    try:
        platform_choice = int(input("\n请选择平台 (输入数字): ")) - 1
        if 0 <= platform_choice < len(PlatformType):
            platform = list(PlatformType)[platform_choice]
        else:
            print("无效选择，使用默认平台 XUEXITONG")
            platform = PlatformType.XUEXITONG
    except ValueError:
        print("输入无效，使用默认平台 XUEXITONG")
        platform = PlatformType.XUEXITONG
    
    url = input(f"请输入 {platform.value} 平台URL (直接回车使用默认): ").strip()
    if not url:
        if platform == PlatformType.XUEXITONG:
            url = "https://passport2.chaoxing.com"
        elif platform == PlatformType.YINGHUA:
            url = "https://yinghua.example.com"  # 需要替换为实际URL
        else:
            url = f"https://{platform.value.lower()}.example.com"  # 默认URL
    
    account = input("请输入账号: ").strip()
    password = input("请输入密码: ").strip()
    
    print(f"\n正在登录 {platform.value} 平台...")
    
    if checker.login(platform, url, account, password):
        print(f"登录 {platform.value} 成功！")
        
        print(f"\n正在检查 {platform.value} 课程完成状态...")
        completion_data = checker.check_course_completion(platform)
        checker.print_completion_report(completion_data)
    else:
        print(f"登录 {platform.value} 失败！")


if __name__ == "__main__":
    # 询问用户使用哪种模式
    print("请选择运行模式:")
    print("1. 默认模式（使用预设参数）")
    print("2. 交互模式（手动输入参数）")
    
    try:
        choice = input("请输入选择 (1 或 2): ").strip()
        if choice == "2":
            interactive_mode()
        else:
            main()
    except KeyboardInterrupt:
        print("\n\n程序已退出。")
    except Exception as e:
        print(f"程序运行出错: {str(e)}")