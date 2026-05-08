"""
登录页面 Page Object

封装登录页面的所有元素定位和操作方法。
目标站点: https://www.saucedemo.com
"""

import allure
from playwright.sync_api import Page

from pages.base_page import BasePage
from utils.logger import logger


class LoginPage(BasePage):
    """
    登录页面对象

    封装登录页面的元素选择器和业务操作。
    """

    # ==================== 页面 URL ====================
    URL = "/"

    # ==================== 元素选择器 ====================
    INPUT_USERNAME = "#user-name"
    INPUT_PASSWORD = "#password"
    BTN_LOGIN = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"
    LOGO = ".login_logo"

    def __init__(self, page: Page) -> None:
        """初始化登录页面"""
        super().__init__(page)

    # ==================== 页面操作 ====================

    @allure.step("打开登录页面")
    def open(self) -> "LoginPage":
        """
        打开登录页面

        Returns:
            self，支持链式调用
        """
        self.navigate(self.URL)
        self.wait_for_visible(self.LOGO)
        logger.info("登录页面已打开")
        return self

    @allure.step("输入用户名: {username}")
    def enter_username(self, username: str) -> "LoginPage":
        """
        输入用户名

        Args:
            username: 用户名

        Returns:
            self，支持链式调用
        """
        self.fill(self.INPUT_USERNAME, username)
        return self

    @allure.step("输入密码")
    def enter_password(self, password: str) -> "LoginPage":
        """
        输入密码

        Args:
            password: 密码

        Returns:
            self，支持链式调用
        """
        self.fill(self.INPUT_PASSWORD, password)
        return self

    @allure.step("点击登录按钮")
    def click_login(self) -> None:
        """点击登录按钮"""
        self.click(self.BTN_LOGIN)

    @allure.step("执行登录操作: 用户={username}")
    def login(self, username: str, password: str) -> None:
        """
        完整的登录操作（组合步骤）

        Args:
            username: 用户名
            password: 密码
        """
        logger.info(f"执行登录操作: 用户={username}")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    # ==================== 页面断言/获取信息 ====================

    def get_error_message(self) -> str:
        """
        获取登录错误提示信息

        Returns:
            错误提示文本
        """
        self.wait_for_visible(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        """
        检查是否显示错误提示

        Returns:
            是否显示错误提示
        """
        return self.is_visible(self.ERROR_MESSAGE)

    def is_login_page_loaded(self) -> bool:
        """
        检查登录页面是否加载完成

        Returns:
            登录页面是否加载完成
        """
        return self.is_visible(self.LOGO) and self.is_visible(self.BTN_LOGIN)
