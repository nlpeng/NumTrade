# -*- coding: utf-8 -*-
"""
配置文件
包含API接口地址和licence等配置信息
敏感信息从环境变量读取
"""

import os

# API接口配置
API_BASE_URL = "https://api.mairuiapi.com"
API_V_BASE_URL = "https://v.mairuiapi.com"
# 股票列表接口
STOCK_LIST_API = f"{API_BASE_URL}/hslt/list/"
STOCK_LIST_V_API = f"{API_V_BASE_URL}/hslt/list/"

# Licence配置 - 从环境变量读取
LICENCE = os.getenv('MAIRUI_LICENCE')
if not LICENCE:
    raise ValueError(
        "MAIRUI_LICENCE环境变量未设置。"
        "请设置环境变量: export MAIRUI_LICENCE='your_licence_key'"
    )

# 数据库配置 - 敏感信息从环境变量读取
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': int(os.getenv('DB_PORT', '3306')),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD') or os.getenv('MYSQL_PASSWORD'),
    'database': os.getenv('DB_NAME', 'numtrade'),
    'charset': os.getenv('DB_CHARSET', 'utf8mb4')
}

# 验证数据库密码是否设置
if not DB_CONFIG['password']:
    raise ValueError(
        "DB_PASSWORD或MYSQL_PASSWORD环境变量未设置。"
        "请设置环境变量: export DB_PASSWORD='your_password'"
    )

# 定时任务配置
SCHEDULER_CONFIG = {
    'stock_list': {
        'enabled': True,  # 是否启用定时任务
        'trigger': 'cron',  # 定时任务类型：cron表示定时执行
        'hour': 16,  # 每天16点
        'minute': 20,  # 20分执行
        'timezone': 'Asia/Shanghai'  # 时区
    }
}
