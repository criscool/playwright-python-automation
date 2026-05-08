"""
日志配置模块

基于 loguru 封装统一的日志管理器，支持控制台和文件输出。
"""

import sys
from pathlib import Path
from loguru import logger

# 移除默认的日志处理器
logger.remove()

# 项目根目录
ROOT_DIR = Path(__file__).resolve().parent.parent

# 日志目录
LOG_DIR = ROOT_DIR / "reports" / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

# ==================== 控制台输出 ====================
logger.add(
    sys.stdout,
    level="INFO",
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
        "<level>{message}</level>"
    ),
    colorize=True,
)

# ==================== 文件输出 ====================
logger.add(
    LOG_DIR / "test_{time:YYYY-MM-DD}.log",
    level="DEBUG",
    format=(
        "{time:YYYY-MM-DD HH:mm:ss.SSS} | "
        "{level: <8} | "
        "{name}:{function}:{line} - "
        "{message}"
    ),
    rotation="1 day",       # 每天轮转一个新文件
    retention="7 days",     # 保留最近 7 天的日志
    encoding="utf-8",
    enqueue=True,           # 线程安全
)

# 导出 logger 供其他模块使用
__all__ = ["logger"]
