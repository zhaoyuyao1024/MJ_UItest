from UItest.utils.commom import *

config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'config.yaml'))
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

def finance_apply(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/finance':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/finance')
    scroll_page_by_percent(driver, 30).scroll()
    apply_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[3]'
    driver.find_element(By.XPATH, apply_xpath).click()
    time.sleep(2)

    windows = driver.window_handles
    driver.switch_to.window(windows[-1])
    time.sleep(5)
    assert driver.current_url.startswith(r'https://dfmjtest-admin.jsjfsz.com/#/enterprise/financing/create?')
    print('--------------跳转融资申请页面正常--------------')
    driver.close()
    time.sleep(2)

    # 调用close方法后，需要重新switch_to才能请求scroll
    driver.switch_to.window(windows[0])
    scroll_page_by_percent(driver, 90).scroll()
    product_button_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[4]/div[3]'
    driver.find_element(By.XPATH, product_button_xpath).click()
    time.sleep(2)
    windows = driver.window_handles
    driver.switch_to.window(windows[-1])
    time.sleep(2)
    assert driver.current_url== r'https://dfmjtest.jsjfsz.com/index#/finance/product'
    print('--------------跳转融资产品页面正常--------------')
    driver.close()

if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.driver.get(r'https://dfmjtest.jsjfsz.com/index#/finance')
    init.log_in(role=2)
    finance_apply(init.driver)