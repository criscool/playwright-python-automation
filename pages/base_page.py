"""
Page Object 基类

所有页面对象的父类，封装通用的页面操作方法。
遵循 Page Object Model (POM) 设计模式。
"""

import allure
from playwright.sync_api import Page, Locator, expect

from utils.logger import logger


class BasePage:
    """
    页面对象基类

    提供通用的页面交互方法，所有页面类应继承此类。
    封装了常用的元素操作、等待、断言等方法。
    """

    def __init__(self, page: Page) -> None:
        """
        初始化基类

        Args:
            page: Playwright Page 实例
        """
        self.page = page

    # ==================== 导航方法 ====================

    @allure.step("导航到: {url}")
    def navigate(self, url: str) -> None:
        """
        导航到指定 URL

        Args:
            url: 目标地址（相对路径或绝对路径）
        """
        logger.info(f"导航到: {url}")
        self.page.goto(url)

    @allure.step("获取当前页面 URL")
    def get_current_url(self) -> str:
        """获取当前页面的 URL"""
        return self.page.url

    @allure.step("获取页面标题")
    def get_title(self) -> str:
        """获取页面标题"""
        return self.page.title()

    # ==================== 元素操作方法 ====================

    @allure.step("点击元素: {selector}")
    def click(self, selector: str) -> None:
        """
        点击元素

        Args:
            selector: 元素选择器
        """
        logger.debug(f"点击元素: {selector}")
        self.page.click(selector)

    @allure.step("输入文本到: {selector}")
    def fill(self, selector: str, text: str) -> None:
        """
        向输入框填充文本

        Args:
            selector: 输入框选择器
            text: 要填充的文本
        """
        logger.debug(f"输入文本到 [{selector}]: {text}")
        self.page.fill(selector, text)

    @allure.step("获取元素文本: {selector}")
    def get_text(self, selector: str) -> str:
        """
        获取元素的文本内容

        Args:
            selector: 元素选择器

        Returns:
            元素的文本内容
        """
        return self.page.text_content(selector) or ""

    @allure.step("获取元素的内部文本: {selector}")
    def get_inner_text(self, selector: str) -> str:
        """
        获取元素的内部文本

        Args:
            selector: 元素选择器

        Returns:
            元素的内部文本
        """
        return self.page.inner_text(selector)

    # ==================== 等待方法 ====================

    @allure.step("等待元素可见: {selector}")
    def wait_for_visible(self, selector: str, timeout: int = 10000) -> None:
        """
        等待元素变为可见

        Args:
            selector: 元素选择器
            timeout: 超时时间（毫秒）
        """
        logger.debug(f"等待元素可见: {selector}")
        self.page.wait_for_selector(selector, state="visible", timeout=timeout)

    @allure.step("等待元素隐藏: {selector}")
    def wait_for_hidden(self, selector: str, timeout: int = 10000) -> None:
        """
        等待元素变为隐藏

        Args:
            selector: 元素选择器
            timeout: 超时时间（毫秒）
        """
        logger.debug(f"等待元素隐藏: {selector}")
        self.page.wait_for_selector(selector, state="hidden", timeout=timeout)

    def wait_for_load_state(self, state: str = "networkidle") -> None:
        """
        等待页面加载状态

        Args:
            state: 加载状态 (load / domcontentloaded / networkidle)
        """
        self.page.wait_for_load_state(state)

    # ==================== 元素状态检查 ====================

    def is_visible(self, selector: str) -> bool:
        """
        检查元素是否可见

        Args:
            selector: 元素选择器

        Returns:
            元素是否可见
        """
        return self.page.is_visible(selector)

    def is_enabled(self, selector: str) -> bool:
        """
        检查元素是否可用

        Args:
            selector: 元素选择器

        Returns:
            元素是否可用（非禁用状态）
        """
        return self.page.is_enabled(selector)

    # ==================== 高级操作 ====================

    @allure.step("截图: {name}")
    def take_screenshot(self, name: str) -> bytes:
        """
        页面截图

        Args:
            name: 截图名称

        Returns:
            截图的字节数据
        """
        screenshot = self.page.screenshot(full_page=True)
        allure.attach(
            screenshot,
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )
        return screenshot

    @allure.step("选择下拉框: {selector} = {value}")
    def select_option(self, selector: str, value: str) -> None:
        """
        选择下拉框选项

        Args:
            selector: 下拉框选择器
            value: 选项的 value 值
        """
        logger.debug(f"选择下拉框 [{selector}]: {value}")
        self.page.select_option(selector, value)

    def locator(self, selector: str) -> Locator:
        """
        获取 Locator 对象（支持链式操作）

        Args:
            selector: 元素选择器

        Returns:
            Playwright Locator 实例
        """
        return self.page.locator(selector)
