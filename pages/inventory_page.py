"""
商品列表页面 Page Object

封装登录成功后的商品列表页面元素和操作。
目标站点: https://www.saucedemo.com/inventory.html
"""

import allure
from playwright.sync_api import Page

from pages.base_page import BasePage
from utils.logger import logger


class InventoryPage(BasePage):
    """
    商品列表页面对象

    登录成功后的主页面，展示商品列表。
    """

    # ==================== 页面 URL ====================
    URL = "/inventory.html"

    # ==================== 元素选择器 ====================
    TITLE = "[data-test='title']"
    INVENTORY_LIST = "[data-test='inventory-list']"
    INVENTORY_ITEM = "[data-test='inventory-item']"
    ITEM_NAME = "[data-test='inventory-item-name']"
    ITEM_PRICE = "[data-test='inventory-item-price']"
    ADD_TO_CART_BTN = "button[data-test^='add-to-cart']"
    REMOVE_BTN = "button[data-test^='remove']"
    CART_BADGE = "[data-test='shopping-cart-badge']"
    CART_LINK = "[data-test='shopping-cart-link']"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    BURGER_MENU = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def __init__(self, page: Page) -> None:
        """初始化商品列表页面"""
        super().__init__(page)

    # ==================== 页面操作 ====================

    @allure.step("打开商品列表页面")
    def open(self) -> "InventoryPage":
        """
        直接打开商品列表页面

        Returns:
            self，支持链式调用
        """
        self.navigate(self.URL)
        self.wait_for_visible(self.INVENTORY_LIST)
        return self

    @allure.step("获取页面标题文本")
    def get_page_title(self) -> str:
        """
        获取页面标题文本

        Returns:
            页面标题文本（如 "Products"）
        """
        return self.get_text(self.TITLE)

    @allure.step("获取商品数量")
    def get_item_count(self) -> int:
        """
        获取商品列表中的商品数量

        Returns:
            商品数量
        """
        return self.page.locator(self.INVENTORY_ITEM).count()

    @allure.step("获取所有商品名称")
    def get_all_item_names(self) -> list[str]:
        """
        获取所有商品名称

        Returns:
            商品名称列表
        """
        items = self.page.locator(self.ITEM_NAME).all_text_contents()
        logger.info(f"获取到 {len(items)} 个商品名称")
        return items

    @allure.step("获取所有商品价格")
    def get_all_item_prices(self) -> list[float]:
        """
        获取所有商品价格

        Returns:
            商品价格列表（浮点数）
        """
        price_texts = self.page.locator(self.ITEM_PRICE).all_text_contents()
        # 去掉 "$" 符号并转换为浮点数
        prices = [float(p.replace("$", "")) for p in price_texts]
        return prices

    @allure.step("添加第 {index} 个商品到购物车")
    def add_item_to_cart(self, index: int = 0) -> None:
        """
        将指定索引的商品添加到购物车

        Args:
            index: 商品索引（从0开始）
        """
        buttons = self.page.locator(self.ADD_TO_CART_BTN)
        if buttons.count() > index:
            buttons.nth(index).click()
            logger.info(f"已将第 {index + 1} 个商品添加到购物车")
        else:
            logger.warning(f"索引 {index} 超出范围，可添加按钮数量: {buttons.count()}")

    @allure.step("获取购物车商品数量")
    def get_cart_count(self) -> int:
        """
        获取购物车角标数字

        Returns:
            购物车中的商品数量，无角标时返回 0
        """
        if self.is_visible(self.CART_BADGE):
            text = self.get_text(self.CART_BADGE)
            return int(text) if text else 0
        return 0

    @allure.step("按条件排序: {sort_option}")
    def sort_items(self, sort_option: str) -> None:
        """
        按条件对商品排序

        Args:
            sort_option: 排序选项值
                - "az": 名称升序
                - "za": 名称降序
                - "lohi": 价格低到高
                - "hilo": 价格高到低
        """
        logger.info(f"商品排序: {sort_option}")
        self.select_option(self.SORT_DROPDOWN, sort_option)

    @allure.step("执行退出登录")
    def logout(self) -> None:
        """退出登录"""
        self.click(self.BURGER_MENU)
        self.wait_for_visible(self.LOGOUT_LINK)
        self.click(self.LOGOUT_LINK)
        logger.info("已退出登录")

    # ==================== 页面断言 ====================

    def is_page_loaded(self) -> bool:
        """
        检查商品列表页面是否加载完成

        Returns:
            页面是否加载完成
        """
        return self.is_visible(self.INVENTORY_LIST)
