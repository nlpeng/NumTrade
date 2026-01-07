# -*- coding: utf-8 -*-
"""
股票列表数据获取和更新
支持直接运行和定时运行
"""

import sys
import os
import requests
import pymysql
from typing import List, Dict, Optional
import logging

# 添加项目根目录到路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.common.config import STOCK_LIST_API, LICENCE, DB_CONFIG, SCHEDULER_CONFIG

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('stock_list.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class StockListFetcher:
    """股票列表数据获取和更新类"""
    
    def __init__(self):
        self.api_url = f"{STOCK_LIST_API}{LICENCE}"
        self.db_config = DB_CONFIG
        
    def fetch_stock_list(self) -> Optional[List[Dict]]:
        """
        从API获取股票列表数据
        
        Returns:
            List[Dict]: 股票列表数据，失败返回None
        """
        try:
            # 只记录基础URL，不记录包含敏感信息的完整URL
            logger.info(f"开始请求API: {STOCK_LIST_API}***")
            response = requests.get(self.api_url, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            logger.info(f"成功获取股票列表，共 {len(data)} 条数据")
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API请求失败: {e}")
            return None
        except Exception as e:
            logger.error(f"获取股票列表数据时发生错误: {e}")
            return None
    
    def process_stock_data(self, stock_data: List[Dict]) -> List[Dict]:
        """
        处理股票数据，添加code字段（dm的前六位）
        
        Args:
            stock_data: 原始股票数据列表
            
        Returns:
            List[Dict]: 处理后的股票数据列表
        """
        processed_data = []
        for item in stock_data:
            dm = item.get('dm', '')
            # 提取前六位作为code
            code = dm[:6] if len(dm) >= 6 else dm.split('.')[0] if '.' in dm else dm
            
            processed_item = {
                'dm': dm,
                'code': code,
                'mc': item.get('mc', ''),
                'jys': item.get('jys', '')
            }
            processed_data.append(processed_item)
        
        logger.info(f"数据处理完成，共处理 {len(processed_data)} 条数据")
        return processed_data
    
    def get_db_connection(self):
        """
        获取数据库连接
        
        Returns:
            pymysql.Connection: 数据库连接对象
        """
        try:
            connection = pymysql.connect(
                host=self.db_config['host'],
                port=self.db_config['port'],
                user=self.db_config['user'],
                password=self.db_config['password'],
                database=self.db_config['database'],
                charset=self.db_config['charset'],
                cursorclass=pymysql.cursors.DictCursor
            )
            return connection
        except Exception as e:
            logger.error(f"数据库连接失败: {e}")
            raise
    
    def save_to_database(self, stock_data: List[Dict]) -> bool:
        """
        将股票数据保存到数据库
        如果数据已存在则更新，不存在则插入
        
        Args:
            stock_data: 股票数据列表
            
        Returns:
            bool: 保存成功返回True，失败返回False
        """
        if not stock_data:
            logger.warning("股票数据为空，跳过保存")
            return False
        
        connection = None
        cursor = None
        try:
            connection = self.get_db_connection()
            cursor = connection.cursor()
            
            # 使用INSERT ... ON DUPLICATE KEY UPDATE实现插入或更新
            sql = """
                INSERT INTO stock_list (dm, code, mc, jys)
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    code = VALUES(code),
                    mc = VALUES(mc),
                    jys = VALUES(jys)
            """
            
            success_count = 0
            error_count = 0
            
            for item in stock_data:
                try:
                    cursor.execute(sql, (
                        item['dm'],
                        item['code'],
                        item['mc'],
                        item['jys']
                    ))
                    success_count += 1
                except Exception as e:
                    logger.error(f"保存数据失败 {item.get('dm', '')}: {e}")
                    error_count += 1
            
            connection.commit()
            logger.info(f"数据保存完成: 成功 {success_count} 条, 失败 {error_count} 条")
            return success_count > 0
            
        except Exception as e:
            if connection:
                connection.rollback()
            logger.error(f"保存到数据库时发生错误: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
    
    def run(self) -> bool:
        """
        执行完整的获取和保存流程
        
        Returns:
            bool: 执行成功返回True，失败返回False
        """
        logger.info("=" * 50)
        logger.info("开始执行股票列表数据更新任务")
        logger.info("=" * 50)
        
        # 1. 获取数据
        stock_data = self.fetch_stock_list()
        if not stock_data:
            logger.error("获取股票列表数据失败，任务终止")
            return False
        
        # 2. 处理数据
        processed_data = self.process_stock_data(stock_data)
        if not processed_data:
            logger.error("处理股票数据失败，任务终止")
            return False
        
        # 3. 保存到数据库
        success = self.save_to_database(processed_data)
        if success:
            logger.info("=" * 50)
            logger.info("股票列表数据更新任务完成")
            logger.info("=" * 50)
        else:
            logger.error("股票列表数据更新任务失败")
        
        return success


def main():
    """主函数，支持直接运行"""
    fetcher = StockListFetcher()
    success = fetcher.run()
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
