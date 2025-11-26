# Yatori Python Console - 项目结构文档

## 项目概述

这是一个从Go语言转换为Python语言的课程自动化工具。该项目支持多个在线学习平台的自动化操作，包括登录、课程学习、考试等功能。

## 目录结构

```
python_project/
├── main.py                    # 主程序入口点
├── setup.py                   # 项目安装脚本
├── requirements.txt           # Python依赖包列表
├── README.md                  # 项目说明文档
├── PROJECT_STRUCTURE.md       # 本项目结构文档
├── config/                    # 配置相关模块
│   ├── __init__.py            # 包初始化文件
│   ├── config_manager.py      # 配置管理，处理JSON/YAML配置文件读写
│   └── logo.py                # Logo显示功能
├── logic/                     # 业务逻辑模块
│   ├── __init__.py            # 包初始化文件
│   ├── lunch.py               # 主执行逻辑，协调各平台操作
│   ├── yinghua.py             # 英华平台业务逻辑
│   ├── enaea.py               # 学习公社平台业务逻辑
│   ├── cqie.py                # 重庆工程学院平台业务逻辑
│   ├── xuexitong.py           # 学习通平台业务逻辑
│   ├── ketangx.py             # 码上研训平台业务逻辑
│   ├── welearn.py             # WeLearn平台业务逻辑
│   └── icve.py                # ICVE平台业务逻辑
└── utils/                     # 工具函数模块
    ├── __init__.py            # 包初始化文件
    ├── console_init.py        # 控制台初始化和颜色输出
    ├── announcement.py        # 公告功能
    ├── log.py                 # 日志系统
    └── proxy.py               # 代理IP功能
```

## 主要模块说明

### main.py
- 项目的主入口点
- 包含`main()`和`cctest()`两个主要函数
- 负责初始化控制台、显示Logo、公告和启动主逻辑

### config/config_manager.py
- 使用dataclass定义配置数据结构
- 提供JSON和YAML格式配置文件的读写功能
- 包含各种配置项的数据类定义

### logic/lunch.py
- 主执行逻辑模块
- 负责协调各平台的登录和刷课操作
- 使用多线程并行处理不同平台的任务

### utils模块
- 包含控制台初始化、日志记录、代理IP检查等工具函数
- 提供颜色输出、文件检查等辅助功能

## 与原Go项目的主要差异

1. **语言差异**：从Go转换为Python，使用了Python的语法和特性
2. **并发模型**：从Go的goroutine转换为Python的threading模块
3. **数据结构**：使用Python的dataclass替代Go的struct
4. **配置管理**：使用PyYAML库处理YAML配置文件
5. **错误处理**：使用Python的异常处理机制替代Go的错误返回值

## 使用方法

1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

2. 运行程序：
   ```bash
   python main.py
   ```

3. 程序将自动检查配置文件，如不存在会引导用户创建

## 注意事项

- 仅用于学习交流，请勿用于违法和商业用途
- 部分功能（如具体的登录和刷课逻辑）需要根据实际平台API进行实现
- 项目保留了原Go项目的功能结构和命名约定

## 扩展性

- 易于添加新的在线学习平台支持
- 配置化管理，支持灵活的参数设置
- 模块化设计，便于功能扩展和维护