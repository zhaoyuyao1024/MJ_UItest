from webdriver_manager.core import driver
from UItest.utils.commom import *


config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'config.yaml'))
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

def click_without_login(driver):
    driver.get(data['URL'])
    time.sleep(2)
    entrance_xpath = r'/html/body/div[1]/div/div[2]/div[3]/div/div[1]/img'
    driver.find_element(By.XPATH, entrance_xpath).click()
    time.sleep(2)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/login'
    print('--------------跳转登录页正常--------------')
    # driver.quit()


def click_and_login(driver):
    entrance_xpath = r'/html/body/div[1]/div/div[2]/div[3]/div/div[1]/img'
    driver.find_element(By.XPATH, entrance_xpath).click()
    time.sleep(5)
    assert '/robot?token' in driver.current_url
    print('--------------跳转智能客服聊天页正常--------------')
    driver.quit()

if __name__ == '__main__':
    # webdriver的保存路径
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    click_without_login(init.driver)
    init.log_in()
    click_and_login(init.driver)

