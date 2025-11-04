from UItest.utils.commom import *

config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'config.yaml'))
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

def bridge_apply(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/bridge':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/bridge')
    scroll_page_by_percent(driver, 60).scroll()
    apply_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[4]/div[3]'
    driver.find_element(By.XPATH, apply_xpath).click()
    time.sleep(2)

    windows = driver.window_handles
    driver.switch_to.window(windows[-1])
    time.sleep(5)
    assert driver.current_url.startswith(r'https://dfmjtest-admin.jsjfsz.com/#/enterprise/digital/mBridge/create')
    print('--------------跳转双边模式申请页面正常--------------')
    driver.quit()


if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.driver.get(r'https://dfmjtest.jsjfsz.com/index#/bridge')
    init.log_in(role=2)
    bridge_apply(init.driver)