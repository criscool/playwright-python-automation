"""
通用辅助工具函数

提供测试中常用的辅助方法。
"""

import time
import random
import string
from datetime import datetime
from typing import Optional

from utils.logger import logger


def generate_random_string(length: int = 8, prefix: str = "") -> str:
    """
    生成随机字符串

    Args:
        length: 字符串长度
        prefix: 前缀

    Returns:
        生成的随机字符串
    """
    chars = string.ascii_lowercase + string.digits
    random_part = "".join(random.choices(chars, k=length))
    return f"{prefix}{random_part}"


def generate_random_email(domain: str = "test.com") -> str:
    """
    生成随机邮箱地址

    Args:
        domain: 邮箱域名

    Returns:
        生成的随机邮箱
    """
    username = generate_random_string(10, prefix="user_")
    return f"{username}@{domain}"


def get_timestamp(fmt: str = "%Y%m%d_%H%M%S") -> str:
    """
    获取当前时间戳字符串

    Args:
        fmt: 时间格式

    Returns:
        格式化的时间戳字符串
    """
    return datetime.now().strftime(fmt)


def retry(
    func,
    max_attempts: int = 3,
    delay: float = 1.0,
    exceptions: tuple = (Exception,),
):
    """
    重试装饰器/工具函数

    Args:
        func: 要重试的函数
        max_attempts: 最大重试次数
        delay: 重试间隔（秒）
        exceptions: 需要捕获的异常类型

    Returns:
        函数执行结果

    Raises:
        最后一次异常
    """
    last_exception: Optional[Exception] = None

    for attempt in range(1, max_attempts + 1):
        try:
            return func()
        except exceptions as e:
            last_exception = e
            logger.warning(
                f"第 {attempt}/{max_attempts} 次执行失败: {e}"
            )
            if attempt < max_attempts:
                time.sleep(delay)

    raise last_exception  # type: ignore
