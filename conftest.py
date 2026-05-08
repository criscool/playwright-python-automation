"""
Pytest 全局 Fixture 配置

管理浏览器生命周期、页面实例、截图、日志等公共 fixture。
采用 pytest-playwright 插件，并在此基础上扩展自定义配置。
"""

from typing import Generator

import allure
import pytest
from playwright.sync_api import Page

from config.settings import settings
from utils.logger import logger


# ============================================================
# 浏览器与上下文 Fixture
# ============================================================


@pytest.fixture(scope="session")
def browser_type_launch_args() -> dict:
    """
    pytest-playwright 内置 fixture 的覆盖。
    配置浏览器启动参数。
    """
    return {
        "headless": settings.HEADLESS,
        "slow_mo": settings.SLOW_MO,
    }


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    """
    pytest-playwright 内置 fixture 的覆盖。
    配置浏览器上下文参数（视口、录屏等）。
    """
    # 确保视频目录存在
    settings.VIDEO_DIR.mkdir(parents=True, exist_ok=True)

    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "base_url": settings.BASE_URL,
        "record_video_dir": str(settings.VIDEO_DIR),
        "record_video_size": {"width": 1920, "height": 1080},
    }


# ============================================================
# 页面级 Fixture
# ============================================================


@pytest.fixture
def page(page: Page) -> Page:
    """
    覆盖 pytest-playwright 的 page fixture。
    添加默认超时配置。
    """
    page.set_default_timeout(settings.DEFAULT_TIMEOUT)
    page.set_default_navigation_timeout(settings.NAVIGATION_TIMEOUT)
    logger.info(f"页面已初始化 | 超时: {settings.DEFAULT_TIMEOUT}ms")
    yield page


# ============================================================
# 测试生命周期钩子
# ============================================================


@pytest.fixture(autouse=True)
def test_lifecycle(request, page: Page) -> Generator:
    """
    自动应用的 fixture，管理每个测试用例的生命周期：
    - 测试开始前：记录日志
    - 测试结束后：失败时自动截图并附加到 Allure 报告
    """
    test_name = request.node.name
    logger.info(f"{'='*60}")
    logger.info(f"开始执行测试: {test_name}")
    logger.info(f"{'='*60}")

    yield

    # 测试结束后处理
    if request.node.rep_call and request.node.rep_call.failed:
        # 测试失败时自动截图
        _attach_screenshot_on_failure(page, test_name)
        logger.error(f"测试失败: {test_name}")
    else:
        logger.info(f"测试通过: {test_name}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest 钩子：将测试结果存储到 request.node 中，
    供 test_lifecycle fixture 判断测试是否失败。
    """
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# ============================================================
# 辅助函数
# ============================================================


def _attach_screenshot_on_failure(page: Page, test_name: str) -> None:
    """
    测试失败时截图并附加到 Allure 报告。

    Args:
        page: Playwright 页面实例
        test_name: 测试用例名称
    """
    try:
        # 确保截图目录存在
        settings.SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

        # 生成截图文件路径
        screenshot_path = settings.SCREENSHOT_DIR / f"{test_name}.png"
        page.screenshot(path=str(screenshot_path), full_page=True)

        # 附加到 Allure 报告
        allure.attach.file(
            str(screenshot_path),
            name=f"失败截图_{test_name}",
            attachment_type=allure.attachment_type.PNG,
        )
        logger.info(f"失败截图已保存: {screenshot_path}")
    except Exception as e:
        logger.warning(f"截图失败: {e}")
