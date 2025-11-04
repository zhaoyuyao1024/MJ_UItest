from UItest.utils.commom import *

config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'config.yaml'))
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

def paykka_register(driver):
    register_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[1]/div/div[2]/div[1]/div/div/input'
    driver.find_element(By.XPATH, register_xpath).send_keys(data['USERINFO']['NAME'])
    register_button_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[1]/div/div[2]/div[2]/button/span'
    driver.find_element(By.XPATH, register_button_xpath).click()
    time.sleep(2)
    # 切换句柄到新打开的页面
    windows = driver.window_handles
    driver.switch_to.window(windows[-1])
    time.sleep(2)

    # 跳转注册页时带上输入的手机号码
    assert driver.current_url == 'https://merchant.cb.paykka.com/register?phone=' + str(data['USERINFO']['NAME'])
    print('--------------跳转paykka注册页面正常--------------')
    driver.close()
    time.sleep(2)

def paykka_tab_switch(driver):
    windows = driver.window_handles
    driver.switch_to.window(windows[0])
    # 下滑页面20%
    scroll_page_by_percent(driver, 20).scroll()
    # 点击tab
    tab2_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[3]/div/div[1]/div/div/div/div[2]/div/div'
    driver.find_element(By.XPATH, tab2_xpath).click()
    time.sleep(2)
    # 验证点击后展示的内容
    image = driver.find_element(By.CSS_SELECTOR, r'#pane-2 > div > img')
    img_src = image.get_attribute('src')
    assert img_src.startswith('https://mjptfile.oss-cn-shanghai.aliyuncs.com/v2.0/payment/')
    print('--------------tab2图片切换正常--------------')

    # 点击tab
    tab3_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[3]/div/div[1]/div/div/div/div[3]/div/div'
    driver.find_element(By.XPATH, tab3_xpath).click()
    time.sleep(2)
    # 验证点击后展示的内容
    image = driver.find_element(By.CSS_SELECTOR, r'#pane-3 > div > img')
    img_src = image.get_attribute('src')
    assert img_src.startswith('https://mjptfile.oss-cn-shanghai.aliyuncs.com/v2.0/payment/')
    print('--------------tab3图片切换正常--------------')

    # 点击tab
    tab4_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[3]/div/div[1]/div/div/div/div[4]/div/div'
    driver.find_element(By.XPATH, tab4_xpath).click()
    time.sleep(2)
    # 验证点击后展示的内容
    image = driver.find_element(By.CSS_SELECTOR, r'#pane-4 > div > img')
    img_src = image.get_attribute('src')
    assert img_src.startswith('https://mjptfile.oss-cn-shanghai.aliyuncs.com/v2.0/payment/')
    print('--------------tab4图片切换正常--------------')

    # 点击tab
    tab5_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[3]/div/div[1]/div/div/div/div[5]/div/div'
    driver.find_element(By.XPATH, tab5_xpath).click()
    time.sleep(2)
    # 验证点击后展示的内容
    image = driver.find_element(By.CSS_SELECTOR, r'#pane-5 > div > img')
    img_src = image.get_attribute('src')
    assert img_src.startswith('https://mjptfile.oss-cn-shanghai.aliyuncs.com/v2.0/payment/')
    print('--------------tab5图片切换正常--------------')

    driver.quit()

if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.driver.get(r'https://dfmjtest.jsjfsz.com/index#/payment')
    paykka_register(init.driver)
    paykka_tab_switch(init.driver)