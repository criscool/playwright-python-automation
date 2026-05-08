# Playwright Python 自动化测试框架

基于 **Playwright + Python + pytest + Allure** 的 Web 端自动化测试框架，代码规范、结构清晰、注释完整、开箱即用。

## 特性

- **Page Object Model** - 页面对象模式，UI 变更只需修改一处
- **Allure Report** - 美观详细的测试报告，支持步骤追踪和截图
- **数据驱动** - 支持 YAML/JSON 格式的外部测试数据
- **失败自动截图** - 测试失败时自动截屏并附加到报告
- **视频录制** - 自动录制测试执行过程
- **并行执行** - 支持 pytest-xdist 多进程并行加速
- **日志系统** - 基于 loguru 的分级日志（控制台 + 文件）
- **CI/CD 集成** - 内置 GitHub Actions 工作流
- **类型注解** - 完整的 Python 类型提示，支持 mypy 检查

## 项目结构

```
playwright-python-automation/
├── .github/
│   └── workflows/
│       └── test.yml              # GitHub Actions CI 配置
├── config/
│   ├── __init__.py
│   └── settings.py              # 全局配置（从 .env 读取）
├── pages/
│   ├── __init__.py
│   ├── base_page.py             # Page Object 基类
│   ├── login_page.py            # 登录页面对象
│   └── inventory_page.py        # 商品列表页面对象
├── tests/
│   ├── __init__.py
│   ├── data/
│   │   └── login_data.yaml      # 测试数据文件
│   ├── test_login.py            # 登录功能测试
│   └── test_inventory.py        # 商品列表功能测试
├── utils/
│   ├── __init__.py
│   ├── logger.py                # 日志配置
│   ├── data_loader.py           # 测试数据加载器
│   └── helpers.py               # 通用辅助函数
├── reports/                     # 测试报告输出目录（gitignore）
├── .env                         # 环境变量配置
├── .gitignore
├── conftest.py                  # pytest 全局 fixture
├── pyproject.toml               # 项目配置 + pytest 配置
├── requirements.txt             # Python 依赖
└── README.md
```

## 快速开始

### 1. 环境要求

- Python >= 3.10
- pip

### 2. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# 安装 Python 依赖
pip install -r requirements.txt

# 安装 Playwright 浏览器
playwright install chromium
```

### 3. 运行测试

```bash
# 运行全部测试
pytest

# 运行冒烟测试
pytest -m smoke

# 运行登录相关测试
pytest -m login

# 并行运行（4个进程）
pytest -n 4

# 指定浏览器运行
pytest --browser firefox

# 有头模式运行（可视化调试）
pytest --headed
```

### 4. 查看报告

```bash
# 生成并打开 Allure 报告
allure serve reports/allure-results
```

## 配置说明

### 环境变量（.env）

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `BASE_URL` | 被测应用 URL | `https://www.saucedemo.com` |
| `BROWSER` | 浏览器类型 | `chromium` |
| `HEADLESS` | 是否无头模式 | `true` |
| `SLOW_MO` | 慢动作延迟(ms) | `0` |
| `DEFAULT_TIMEOUT` | 默认超时(ms) | `30000` |

### 自定义标记（Markers）

| 标记 | 说明 |
|------|------|
| `@pytest.mark.smoke` | 冒烟测试 |
| `@pytest.mark.regression` | 回归测试 |
| `@pytest.mark.login` | 登录相关 |
| `@pytest.mark.search` | 搜索相关 |

## 编写新测试

### 1. 创建 Page Object

```python
# pages/my_page.py
from pages.base_page import BasePage

class MyPage(BasePage):
    # 元素选择器
    BUTTON = "#my-button"

    def click_button(self):
        self.click(self.BUTTON)
```

### 2. 编写测试用例

```python
# tests/test_my_feature.py
import allure
import pytest
from pages.my_page import MyPage

@allure.feature("我的功能")
class TestMyFeature:
    @pytest.mark.smoke
    def test_example(self, page):
        my_page = MyPage(page)
        my_page.navigate("/my-path")
        my_page.click_button()
        assert my_page.is_visible("#result")
```

## 技术栈

| 组件 | 技术 | 版本 |
|------|------|------|
| 自动化引擎 | Playwright | >= 1.40 |
| 测试框架 | pytest | >= 7.4 |
| 报告 | Allure | >= 2.13 |
| 日志 | loguru | >= 0.7 |
| 数据驱动 | PyYAML | >= 6.0 |
| 并行执行 | pytest-xdist | >= 3.5 |

## License

Apache-2.0
