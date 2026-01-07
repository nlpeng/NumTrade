-- 创建数据库
-- 说明: mysql 数据库基础表
-- 创建表

-- 股票列表表
CREATE TABLE `stock_list` (
  `dm` varchar(255) NOT NULL COMMENT '股票代码，如：000001.SZ',
  `code` varchar(10) DEFAULT NULL COMMENT '6位股票代码，如：000001',
  `mc` varchar(255) NOT NULL COMMENT '股票名称，如：平安银行',
  `jys` varchar(255) NOT NULL COMMENT '"sh"表示上证，"sz"表示深证',
  PRIMARY KEY (`dm`),
  KEY `idx_code` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='股票列表';
