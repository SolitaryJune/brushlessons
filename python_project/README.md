# Yatori Python Console

这是一个从Go版本转换而来的Python课程自动化工具。该项目用于自动化学习任务，支持多个在线学习平台。

## 功能特性

- 支持多个在线学习平台（英华、学习公社、重庆工程学院、学习通、码上研训、WeLearn、ICVE等）
- 配置化管理，支持YAML格式配置文件
- 多线程并行执行任务
- 支持代理IP池
- 日志记录功能

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

```bash
python main.py
```

程序将自动检查是否存在配置文件，如果不存在则会引导用户创建配置文件。

## 项目结构

```
python_project/
├── main.py                 # 主程序入口
├── requirements.txt        # 依赖包列表
├── README.md              # 项目说明
├── config/                # 配置相关模块
│   ├── __init__.py
│   ├── config_manager.py  # 配置管理
│   └── logo.py           # Logo显示
├── logic/                 # 业务逻辑模块
│   ├── __init__.py
│   └── lunch.py          # 主执行逻辑
└── utils/                 # 工具函数
    ├── __init__.py
    ├── console_init.py   # 控制台初始化
    ├── announcement.py   # 公告功能
    └── log.py           # 日志功能（待实现）
```

## 配置文件

程序支持YAML格式的配置文件，位于项目根目录的`config.yaml`。

## 注意事项

仅用于学习交流，请勿用于违法和商业用途！！！