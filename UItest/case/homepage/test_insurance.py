from UItest.utils.commom import *

config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'config.yaml'))
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

def insurance_product(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/insurance':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/insurance')
    scroll_page_by_percent(driver, 100).scroll()
    product_button = r'/html/body/div[1]/div/div[2]/div[1]/div/div[3]/div[2]/div/div/div[2]/div[2]/div'
    driver.find_element(By.XPATH, product_button).click()
    time.sleep(2)

    windows = driver.window_handles
    driver.switch_to.window(windows[-1])
    time.sleep(5)
    assert driver.current_url.startswith(r'https://dfmjtest-admin.jsjfsz.com/#/enterprise/insurance?')
    print('--------------跳转保险申请页面正常--------------')
    driver.quit()


if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.driver.get(r'https://dfmjtest.jsjfsz.com/index#/insurance')
    init.log_in(role=2)
    insurance_product(init.driver)