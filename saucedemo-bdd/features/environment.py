import os
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

def _safe_filename(name: str) -> str:
    name = name.strip().lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_") or "scenario"

def before_all(context):
    context.base_url = os.getenv("BASE_URL", "https://www.saucedemo.com/")
    context.headless = os.getenv("HEADLESS", "0") == "1"
    context.browser_name = os.getenv("BROWSER", "chromium")

    context._pw = sync_playwright().start()
    browser_type = getattr(context._pw, context.browser_name)
    context.browser = browser_type.launch(headless=context.headless)

def before_scenario(context, scenario):
    context.browser_context = context.browser.new_context()
    context.page = context.browser_context.new_page()
    context.page.set_default_timeout(10_000)

def after_scenario(context, scenario):
    if getattr(scenario, "status", "") == "failed":
        out_dir = Path("evidence")
        out_dir.mkdir(exist_ok=True)
        screenshot_path = out_dir / f"{_safe_filename(scenario.name)}.png"
        try:
            context.page.screenshot(path=str(screenshot_path), full_page=True)
        except Exception:
            pass

    context.browser_context.close()

def after_all(context):
    context.browser.close()
    context._pw.stop()
