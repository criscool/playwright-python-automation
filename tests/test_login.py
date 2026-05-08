"""
登录功能测试

测试 SauceDemo 站点的登录功能，包含正向和反向测试场景。
使用 Page Object Model + 数据驱动 模式。
"""

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.settings import settings
from utils.data_loader import load_yaml


# 加载测试数据
login_data = load_yaml("login_data.yaml")


@allure.epic("用户认证")
@allure.feature("登录功能")
class TestLogin:
    """登录功能测试套件"""

    @allure.story("正向测试 - 有效用户登录")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_success(self, page: Page) -> None:
        """
        测试: 使用有效凭据成功登录

        步骤:
            1. 打开登录页面
            2. 输入有效的用户名和密码
            3. 点击登录按钮
            4. 验证跳转到商品列表页面
        """
        # Arrange - 初始化页面对象
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        # Act - 执行登录
        login_page.open()
        login_page.login(settings.STANDARD_USER, settings.DEFAULT_PASSWORD)

        # Assert - 验证登录成功
        assert inventory_page.is_page_loaded(), "商品列表页面未加载"
        assert "inventory" in page.url, "URL 未跳转到商品页面"

    @allure.story("反向测试 - 被锁定用户")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.login
    def test_login_locked_user(self, page: Page) -> None:
        """
        测试: 被锁定的用户无法登录

        步骤:
            1. 打开登录页面
            2. 输入被锁定用户的凭据
            3. 点击登录按钮
            4. 验证显示锁定提示信息
        """
        login_page = LoginPage(page)

        login_page.open()
        login_page.login(settings.LOCKED_USER, settings.DEFAULT_PASSWORD)

        # 验证错误信息
        error_msg = login_page.get_error_message()
        assert "locked out" in error_msg.lower(), (
            f"期望包含 'locked out'，实际: {error_msg}"
        )

    @allure.story("反向测试 - 用户名为空")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.login
    def test_login_empty_username(self, page: Page) -> None:
        """
        测试: 用户名为空时显示错误提示

        步骤:
            1. 打开登录页面
            2. 不输入用户名，输入密码
            3. 点击登录
            4. 验证提示 "Username is required"
        """
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("", settings.DEFAULT_PASSWORD)

        error_msg = login_page.get_error_message()
        assert "Username is required" in error_msg, (
            f"期望包含 'Username is required'，实际: {error_msg}"
        )

    @allure.story("反向测试 - 密码为空")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.login
    def test_login_empty_password(self, page: Page) -> None:
        """
        测试: 密码为空时显示错误提示

        步骤:
            1. 打开登录页面
            2. 输入用户名，不输入密码
            3. 点击登录
            4. 验证提示 "Password is required"
        """
        login_page = LoginPage(page)

        login_page.open()
        login_page.login(settings.STANDARD_USER, "")

        error_msg = login_page.get_error_message()
        assert "Password is required" in error_msg, (
            f"期望包含 'Password is required'，实际: {error_msg}"
        )

    @allure.story("反向测试 - 无效凭据")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.login
    def test_login_invalid_credentials(self, page: Page) -> None:
        """
        测试: 使用无效凭据登录失败

        步骤:
            1. 打开登录页面
            2. 输入无效的用户名和密码
            3. 点击登录
            4. 验证显示认证失败的错误信息
        """
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("invalid_user", "wrong_password")

        error_msg = login_page.get_error_message()
        assert "do not match" in error_msg.lower(), (
            f"期望包含 'do not match'，实际: {error_msg}"
        )
