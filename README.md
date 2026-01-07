# NumTrade

股票数据交易系统

## 环境配置

### 必需的环境变量

在运行程序之前，需要设置以下环境变量：

```bash
# API配置
export MAIRUI_LICENCE='your_licence_key_here'

# 数据库配置
export DB_HOST='localhost'
export DB_PORT='3306'
export DB_USER='root'
export DB_PASSWORD='your_password_here'
export DB_NAME='numtrade'
export DB_CHARSET='utf8mb4'
```

### 使用 .env 文件（推荐）

1. 在项目根目录创建 `.env` 文件
2. 添加以下内容：

```
MAIRUI_LICENCE=your_licence_key_here
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password_here
DB_NAME=numtrade
DB_CHARSET=utf8mb4
```

3. 使用 `python-dotenv` 加载环境变量（可选，需要安装 `pip install python-dotenv`）

**注意：** `.env` 文件包含敏感信息，已添加到 `.gitignore`，不会被提交到版本控制。

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 直接运行（单次执行）

```bash
python src/stock_list.py
```

### 定时运行（持续运行）

```bash
python src/scheduler.py
```

## 数据库初始化

执行 `sql/mysql_init.sql` 创建数据库表结构。
