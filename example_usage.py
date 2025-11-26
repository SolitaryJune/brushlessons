#!/usr/bin/env python3
"""
Python登录和课程完成状态检查器 - 使用示例
展示如何在实际项目中使用该工具
"""

import json
import os
from simple_login_checker import SimpleCourseChecker, PlatformType


def load_config(config_path: str = "config.json"):
    """
    从配置文件加载设置
    """
    default_config = {
        "platforms": [
            {
                "type": "XUEXITONG",
                "url": "",
                "account": "your_chaoxing_account",
                "password": "your_chaoxing_password"
            },
            {
                "type": "YINGHUA",
                "url": "https://yinghua.example.com",
                "account": "your_yinghua_account",
                "password": "your_yinghua_password"
            }
        ]
    }
    
    if os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        # 如果配置文件不存在，创建一个示例配置
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(default_config, f, ensure_ascii=False, indent=2)
        print(f"已创建示例配置文件: {config_path}")
        return default_config


def check_single_platform(platform_config: dict):
    """
    检查单个平台的课程完成状态
    """
    checker = SimpleCourseChecker()
    
    platform_type = PlatformType(platform_config['type'])
    url = platform_config.get('url', '')
    account = platform_config['account']
    password = platform_config['password']
    
    print(f"正在处理平台: {platform_type.value}")
    print("-" * 40)
    
    # 登录
    login_success = checker.login(platform_type, url, account, password)
    
    if not login_success:
        print(f"登录 {platform_type.value} 失败\n")
        return None
    
    # 检查课程完成状态
    result = checker.check_all_courses_completed()
    
    if result['success']:
        print(f"平台: {result['platform']}")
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
    else:
        print(f"检查课程状态失败: {result['message']}")
    
    print("\n")
    return result


def check_all_platforms(config_path: str = "config.json"):
    """
    检查所有配置平台的课程完成状态
    """
    config = load_config(config_path)
    
    print("开始检查所有平台的课程完成状态...")
    print("=" * 50)
    
    results = []
    
    for platform_config in config.get('platforms', []):
        result = check_single_platform(platform_config)
        if result:
            results.append(result)
    
    # 汇总报告
    print("=" * 50)
    print("汇总报告:")
    total_platforms = len(results)
    fully_completed_platforms = sum(1 for r in results if r['all_completed'])
    
    print(f"已检查平台数: {total_platforms}")
    print(f"所有课程完成的平台数: {fully_completed_platforms}")
    print(f"仍有课程未完成的平台数: {total_platforms - fully_completed_platforms}")
    
    if fully_completed_platforms == total_platforms and total_platforms > 0:
        print("\n🎉 恭喜！所有平台的所有课程都已完成！")
    elif total_platforms > 0:
        print(f"\n⚠️  还有 {total_platforms - fully_completed_platforms} 个平台存在未完成的课程")
    else:
        print("\n没有配置任何平台或检查失败")


def main():
    """
    主函数
    """
    print("Python登录和课程完成状态检查器")
    print("用于检查多个学习平台的课程完成情况")
    print()
    
    # 检查所有平台
    check_all_platforms()


if __name__ == "__main__":
    main()