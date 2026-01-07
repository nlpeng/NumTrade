# -*- coding: utf-8 -*-
"""
定时任务调度器
支持配置和运行定时任务
"""

import sys
import os
import logging
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime

# 添加项目根目录到路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.stock_list import StockListFetcher
from src.common.config import SCHEDULER_CONFIG

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scheduler.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def run_stock_list_task():
    """执行股票列表更新任务"""
    logger.info("定时任务触发：开始执行股票列表更新")
    fetcher = StockListFetcher()
    fetcher.run()


def start_scheduler():
    """启动定时任务调度器"""
    scheduler = BlockingScheduler(timezone='Asia/Shanghai')
    
    # 配置股票列表定时任务
    stock_list_config = SCHEDULER_CONFIG.get('stock_list', {})
    if stock_list_config.get('enabled', False):
        trigger = CronTrigger(
            hour=stock_list_config.get('hour', 16),
            minute=stock_list_config.get('minute', 20),
            timezone=stock_list_config.get('timezone', 'Asia/Shanghai')
        )
        scheduler.add_job(
            run_stock_list_task,
            trigger=trigger,
            id='stock_list_update',
            name='股票列表更新任务',
            replace_existing=True
        )
        logger.info(f"已添加股票列表定时任务: 每天 {stock_list_config.get('hour', 16)}:{stock_list_config.get('minute', 20)} 执行")
    else:
        logger.info("股票列表定时任务未启用")
    
    # 启动调度器
    logger.info("定时任务调度器已启动")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("定时任务调度器已停止")


def main():
    """主函数"""
    start_scheduler()


if __name__ == '__main__':
    main()
