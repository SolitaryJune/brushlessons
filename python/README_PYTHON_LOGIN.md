# Python登录和课程完成状态检查器

基于原Go项目逻辑的Python实现，用于登录多个学习平台并检查课程完成状态。

## 功能特性

- 支持多种学习平台（学习通、英华平台等）
- 登录验证功能
- 课程完成状态检查
- 判断是否所有课程都已完成

## 平台支持

- `YINGHUA`: 英华平台
- `XUEXITONG`: 学习通
- `CQIE`: 重庆工程学院
- `ENAEA`: 学习公社
- `ICVE`: 智慧职教
- `KETANGX`: 码上研训
- `WELEARN`: WeLearn

## 使用方法

### 基本用法

```python
from simple_login_checker import SimpleCourseChecker, PlatformType

# 创建检查器实例
checker = SimpleCourseChecker()

# 登录到指定平台
login_success = checker.login(
    platform=PlatformType.XUEXITONG,  # 平台类型
    url="",                          # 平台URL（某些平台需要）
    account="your_account",          # 你的账号
    password="your_password"         # 你的密码
)

if login_success:
    # 检查课程完成状态
    result = checker.check_all_courses_completed()
    
    # 打印结果
    checker.print_completion_summary(result)
    
    # 检查是否所有课程都已完成
    if result['all_completed']:
        print("所有课程都已完成！")
    else:
        print(f"还有 {result['incomplete_courses']} 门课程未完成")
```

### 完整示例

```python
from simple_login_checker import SimpleCourseChecker, PlatformType

def check_course_completion(platform_type, url, account, password):
    checker = SimpleCourseChecker()
    
    # 登录
    if not checker.login(platform_type, url, account, password):
        return {"success": False, "message": "登录失败"}
    
    # 检查课程完成状态
    result = checker.check_all_courses_completed()
    
    return result

# 使用示例
if __name__ == "__main__":
    # 学习通平台示例
    result = check_course_completion(
        platform_type=PlatformType.XUEXITONG,
        url="",
        account="your_chaoxing_account",
        password="your_chaoxing_password"
    )
    
    if result['success']:
        print(f"完成率: {result['completion_rate']}%")
        print(f"所有课程完成: {result['all_completed']}")
    else:
        print(f"错误: {result['message']}")
```

## 返回结果格式

```python
{
    'success': bool,              # 操作是否成功
    'platform': str,              # 平台名称
    'all_completed': bool,        # 是否所有课程都已完成
    'total_courses': int,         # 总课程数
    'completed_courses': int,     # 已完成课程数
    'incomplete_courses': int,    # 未完成课程数
    'completion_rate': float,     # 完成率百分比
    'courses': [                 # 课程列表
        {
            'name': str,         # 课程名称
            'progress': int,     # 进度百分比
            'completed': bool    # 是否已完成
        }
    ]
}
```

## 实际部署注意事项

1. **API端点**: 需要替换示例中的URL为实际平台的API端点
2. **登录参数**: 根据实际平台要求调整登录参数
3. **认证机制**: 某些平台可能需要验证码、二次验证等
4. **请求头**: 可能需要特定的User-Agent或其他请求头
5. **反爬虫机制**: 实际使用时需考虑平台的反爬虫措施

## 依赖

- `requests`: 用于HTTP请求
- `json`: 用于JSON数据处理
- `typing`: 用于类型提示
- `enum`: 用于枚举类型

## 扩展性

该实现具有良好的扩展性：

1. 可以轻松添加新的平台类型
2. 每个平台的登录逻辑独立封装
3. 课程检查逻辑可针对不同平台定制
4. 统一的返回格式便于处理

## 安全性

- 不要在代码中硬编码真实账号密码
- 建议使用配置文件或环境变量存储敏感信息
- 注意遵守各平台的使用条款和API使用规范