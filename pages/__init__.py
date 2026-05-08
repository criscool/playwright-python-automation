"""Page Object 模块"""

from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

__all__ = ["BasePage", "LoginPage", "InventoryPage"]
