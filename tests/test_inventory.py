"""
商品列表功能测试

测试 SauceDemo 站点的商品列表页面功能。
包含商品展示、排序、添加购物车等场景。
"""

import allure
import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.settings import settings


@allure.epic("电商功能")
@allure.feature("商品列表")
class TestInventory:
    """商品列表功能测试套件"""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page) -> None:
        """
        测试前置条件：先登录再执行测试

        每个测试方法执行前自动登录。
        """
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(settings.STANDARD_USER, settings.DEFAULT_PASSWORD)

    @allure.story("商品展示")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_inventory_page_displays_products(self, page: Page) -> None:
        """
        测试: 商品列表正确展示商品

        验证:
            - 页面标题为 "Products"
            - 至少显示 1 个商品
        """
        inventory_page = InventoryPage(page)

        # 验证页面标题
        title = inventory_page.get_page_title()
        assert title == "Products", f"期望标题为 'Products'，实际: {title}"

        # 验证商品数量
        count = inventory_page.get_item_count()
        assert count > 0, "商品列表为空"
        assert count == 6, f"期望 6 个商品，实际: {count}"

    @allure.story("添加购物车")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_add_item_to_cart(self, page: Page) -> None:
        """
        测试: 将商品添加到购物车

        步骤:
            1. 点击第一个商品的"添加到购物车"按钮
            2. 验证购物车角标显示 1
        """
        inventory_page = InventoryPage(page)

        # 添加第一个商品
        inventory_page.add_item_to_cart(0)

        # 验证购物车数量
        cart_count = inventory_page.get_cart_count()
        assert cart_count == 1, f"期望购物车数量为 1，实际: {cart_count}"

    @allure.story("添加购物车")
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_multiple_items_to_cart(self, page: Page) -> None:
        """
        测试: 添加多个商品到购物车

        步骤:
            1. 依次添加 3 个商品到购物车
            2. 验证购物车角标显示 3
        """
        inventory_page = InventoryPage(page)

        # 添加 3 个商品
        for i in range(3):
            inventory_page.add_item_to_cart(i)

        # 验证购物车数量
        cart_count = inventory_page.get_cart_count()
        assert cart_count == 3, f"期望购物车数量为 3，实际: {cart_count}"

    @allure.story("商品排序")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_sort_items_by_price_low_to_high(self, page: Page) -> None:
        """
        测试: 商品按价格从低到高排序

        步骤:
            1. 选择"价格低到高"排序
            2. 获取所有商品价格
            3. 验证价格为升序排列
        """
        inventory_page = InventoryPage(page)

        # 按价格低到高排序
        inventory_page.sort_items("lohi")

        # 获取排序后的价格
        prices = inventory_page.get_all_item_prices()

        # 验证升序
        assert prices == sorted(prices), (
            f"价格未按升序排列: {prices}"
        )

    @allure.story("商品排序")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_sort_items_by_name_z_to_a(self, page: Page) -> None:
        """
        测试: 商品按名称从 Z 到 A 排序

        步骤:
            1. 选择"名称 Z-A"排序
            2. 获取所有商品名称
            3. 验证名称为降序排列
        """
        inventory_page = InventoryPage(page)

        # 按名称降序排序
        inventory_page.sort_items("za")

        # 获取排序后的名称
        names = inventory_page.get_all_item_names()

        # 验证降序
        assert names == sorted(names, reverse=True), (
            f"名称未按降序排列: {names}"
        )

    @allure.story("退出登录")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_logout(self, page: Page) -> None:
        """
        测试: 用户退出登录

        步骤:
            1. 点击汉堡菜单
            2. 点击退出登录
            3. 验证返回到登录页面
        """
        inventory_page = InventoryPage(page)

        # 执行退出
        inventory_page.logout()

        # 验证返回登录页
        assert page.url.rstrip("/").endswith("saucedemo.com") or "inventory" not in page.url
