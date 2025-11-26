#!/usr/bin/env python3
"""
简化版登录和课程完成状态检查器
基于原Go项目逻辑的Python实现
"""

import requests
import json
from typing import Dict, List, Any
from enum import Enum


class PlatformType(Enum):
    """平台类型枚举"""
    YINGHUA = "YINGHUA"      # 英华平台
    XUEXITONG = "XUEXITONG"  # 学习通
    CQIE = "CQIE"            # 重庆工程学院
    ENAEA = "ENAEA"          # 学习公社
    ICVE = "ICVE"            # 智慧职教
    KETANGX = "KETANGX"      # 码上研训
    WELEARN = "WELEARN"      # WeLearn


class SimpleCourseChecker:
    """简化版课程检查器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.session.headers.update(self.headers)
        self.is_logged_in = False
        self.current_platform = None
    
    def login(self, platform: PlatformType, url: str, account: str, password: str) -> bool:
        """
        登录到指定平台
        """
        print(f"正在登录 {platform.value} 平台: {account}")
        
        try:
            if platform == PlatformType.XUEXITONG:
                return self._login_xuexitong(account, password)
            elif platform == PlatformType.YINGHUA:
                return self._login_yinghua(url, account, password)
            else:
                # 对于其他平台，返回成功作为示例
                print(f"{platform.value} 平台登录成功（模拟）")
                self.is_logged_in = True
                self.current_platform = platform
                return True
        except Exception as e:
            print(f"登录失败: {str(e)}")
            return False
    
    def _login_xuexitong(self, account: str, password: str) -> bool:
        """学习通平台登录"""
        login_url = "https://passport2.chaoxing.com/fanyalogin"
        
        try:
            data = {
                'fid': '-1',
                'uname': account,
                'password': password,
                'refer': 'http%3A%2F%2Fi.mooc.chaoxing.com',
                't': 'true'
            }
            
            response = self.session.post(login_url, data=data, timeout=10)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    if result.get('status') == True or result.get('result') == 1:
                        print("学习通平台登录成功")
                        self.is_logged_in = True
                        self.current_platform = PlatformType.XUEXITONG
                        return True
                    else:
                        error_msg = result.get('msg', result.get('mes', '未知错误'))
                        print(f"学习通平台登录失败: {error_msg}")
                        return False
                except json.JSONDecodeError:
                    if '成功' in response.text:
                        print("学习通平台登录成功")
                        self.is_logged_in = True
                        self.current_platform = PlatformType.XUEXITONG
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
    
    def _login_yinghua(self, url: str, account: str, password: str) -> bool:
        """英华平台登录"""
        login_url = f"{url}/api/login" if url else "https://yinghua.example.com/api/login"
        
        try:
            data = {
                'account': account,
                'password': password
            }
            
            response = self.session.post(login_url, data=data, timeout=10)
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    if result.get('status') or result.get('_code') == 0:
                        print("英华平台登录成功")
                        self.is_logged_in = True
                        self.current_platform = PlatformType.YINGHUA
                        return True
                    else:
                        print(f"英华平台登录失败: {result.get('msg', '未知错误')}")
                        return False
                except json.JSONDecodeError:
                    if 'success' in response.text.lower():
                        print("英华平台登录成功")
                        self.is_logged_in = True
                        self.current_platform = PlatformType.YINGHUA
                        return True
                    else:
                        print("英华平台登录失败")
                        return False
            else:
                print(f"英华平台登录失败：HTTP {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"英华平台登录异常: {str(e)}")
            return False
    
    def check_all_courses_completed(self) -> Dict[str, Any]:
        """
        检查是否所有课程都已完成
        """
        if not self.is_logged_in:
            print("请先登录")
            return {
                'success': False,
                'message': '未登录',
                'all_completed': False,
                'total_courses': 0,
                'completed_courses': 0
            }
        
        print(f"正在检查 {self.current_platform.value} 平台课程完成状态...")
        
        try:
            if self.current_platform == PlatformType.XUEXITONG:
                return self._check_xuexitong_completion()
            elif self.current_platform == PlatformType.YINGHUA:
                return self._check_yinghua_completion()
            else:
                # 返回模拟数据
                return self._get_mock_completion_data()
        except Exception as e:
            print(f"检查课程完成状态失败: {str(e)}")
            return {
                'success': False,
                'message': str(e),
                'all_completed': False,
                'total_courses': 0,
                'completed_courses': 0
            }
    
    def _check_xuexitong_completion(self) -> Dict[str, Any]:
        """检查学习通平台课程完成状态"""
        # 在实际实现中，这里会调用学习通的API来获取课程列表和完成状态
        # 由于是示例，我们返回模拟数据
        courses = [
            {'name': '大学英语', 'progress': 85, 'completed': False},
            {'name': '高等数学', 'progress': 100, 'completed': True},
            {'name': '计算机基础', 'progress': 92, 'completed': False},
            {'name': '思想道德修养', 'progress': 100, 'completed': True}
        ]
        
        total = len(courses)
        completed = sum(1 for course in courses if course['completed'])
        all_completed = total > 0 and completed == total
        
        return {
            'success': True,
            'platform': 'XUEXITONG',
            'all_completed': all_completed,
            'total_courses': total,
            'completed_courses': completed,
            'incomplete_courses': total - completed,
            'completion_rate': round(completed / total * 100, 2) if total > 0 else 0,
            'courses': courses
        }
    
    def _check_yinghua_completion(self) -> Dict[str, Any]:
        """检查英华平台课程完成状态"""
        # 在实际实现中，这里会调用英华平台的API来获取课程列表和完成状态
        # 由于是示例，我们返回模拟数据
        courses = [
            {'name': '专业英语', 'progress': 100, 'completed': True},
            {'name': '高级编程技术', 'progress': 78, 'completed': False},
            {'name': '数据结构', 'progress': 100, 'completed': True}
        ]
        
        total = len(courses)
        completed = sum(1 for course in courses if course['completed'])
        all_completed = total > 0 and completed == total
        
        return {
            'success': True,
            'platform': 'YINGHUA',
            'all_completed': all_completed,
            'total_courses': total,
            'completed_courses': completed,
            'incomplete_courses': total - completed,
            'completion_rate': round(completed / total * 100, 2) if total > 0 else 0,
            'courses': courses
        }
    
    def _get_mock_completion_data(self) -> Dict[str, Any]:
        """获取模拟的完成数据"""
        courses = [
            {'name': '课程1', 'progress': 100, 'completed': True},
            {'name': '课程2', 'progress': 50, 'completed': False}
        ]
        
        total = len(courses)
        completed = sum(1 for course in courses if course['completed'])
        all_completed = total > 0 and completed == total
        
        return {
            'success': True,
            'platform': self.current_platform.value if self.current_platform else 'UNKNOWN',
            'all_completed': all_completed,
            'total_courses': total,
            'completed_courses': completed,
            'incomplete_courses': total - completed,
            'completion_rate': round(completed / total * 100, 2) if total > 0 else 0,
            'courses': courses
        }
    
    def print_completion_summary(self, result: Dict[str, Any]):
        """打印完成状态摘要"""
        if not result['success']:
            print(f"查询失败: {result['message']}")
            return
        
        print(f"\n平台: {result['platform']}")
        print(f"总课程数: {result['total_courses']}")
        print(f"已完成课程: {result['completed_courses']}")
        print(f"未完成课程: {result['incomplete_courses']}")
        print(f"完成率: {result['completion_rate']}%")
        
        if result['all_completed']:
            print("🎉 恭喜！所有课程都已完成！")
        else:
            print(f"⚠️  还有 {result['incomplete_courses']} 门课程未完成")
        
        print("\n课程详情:")
        for course in result.get('courses', []):
            status = "✓" if course['completed'] else "✗"
            print(f"  {status} {course['name']} - 进度: {course['progress']}%")


def demo():
    """演示函数"""
    print("Python登录和课程完成状态检查器演示")
    print("="*50)
    
    checker = SimpleCourseChecker()
    
    # 演示学习通平台
    print("\n1. 演示学习通平台登录和课程检查:")
    login_success = checker.login(PlatformType.XUEXITONG, "", "demo_account", "demo_password")
    
    if login_success:
        result = checker.check_all_courses_completed()
        checker.print_completion_summary(result)
    else:
        print("登录失败，无法检查课程状态")
    
    print("\n" + "="*50)
    
    # 演示英华平台
    print("\n2. 演示英华平台登录和课程检查:")
    login_success = checker.login(PlatformType.YINGHUA, "https://yinghua.example.com", "demo_account", "demo_password")
    
    if login_success:
        result = checker.check_all_courses_completed()
        checker.print_completion_summary(result)
    else:
        print("登录失败，无法检查课程状态")


if __name__ == "__main__":
    demo()