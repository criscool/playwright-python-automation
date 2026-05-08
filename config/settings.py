"""
项目全局配置模块

从 .env 文件和环境变量中读取配置，提供统一的配置访问接口。
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# 项目根目录
ROOT_DIR = Path(__file__).resolve().parent.parent

# 加载 .env 文件
load_dotenv(ROOT_DIR / ".env")


class Settings:
    """全局配置类，集中管理所有配置项"""

    # ==================== 应用配置 ====================
    BASE_URL: str = os.getenv("BASE_URL", "https://www.saucedemo.com")

    # ==================== 浏览器配置 ====================
    BROWSER: str = os.getenv("BROWSER", "chromium")
    HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"
    SLOW_MO: int = int(os.getenv("SLOW_MO", "0"))

    # ==================== 超时配置（毫秒） ====================
    DEFAULT_TIMEOUT: int = int(os.getenv("DEFAULT_TIMEOUT", "30000"))
    NAVIGATION_TIMEOUT: int = int(os.getenv("NAVIGATION_TIMEOUT", "60000"))

    # ==================== 报告目录配置 ====================
    SCREENSHOT_DIR: Path = ROOT_DIR / os.getenv("SCREENSHOT_DIR", "reports/screenshots")
    VIDEO_DIR: Path = ROOT_DIR / os.getenv("VIDEO_DIR", "reports/videos")
    ALLURE_RESULTS_DIR: Path = ROOT_DIR / "reports" / "allure-results"

    # ==================== 测试账号（示例站点） ====================
    STANDARD_USER: str = "standard_user"
    LOCKED_USER: str = "locked_out_user"
    DEFAULT_PASSWORD: str = "secret_sauce"


# 全局配置实例（单例模式）
settings = Settings()
