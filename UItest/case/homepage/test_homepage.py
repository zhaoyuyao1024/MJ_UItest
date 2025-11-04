from selenium.webdriver.common.by import By
from UItest.utils.commom import *
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

def tab_switch(driver):
    exhibition_path = '/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[2]'
    driver.find_element(By.XPATH, exhibition_path).click()
    time.sleep(3)
    sub_exhibition_path = r'/html/body/div[2]/div[1]/div/div[1]'
    driver.find_element(By.XPATH, sub_exhibition_path).click()
    time.sleep(3)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/exhibition'
    print('--------------切换展会页成功--------------')

    finance_path = '/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[3]'
    driver.find_element(By.XPATH, finance_path).click()
    time.sleep(3)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/finance'
    print('--------------切换融资页成功--------------')

    payment_path = '/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[4]'
    driver.find_element(By.XPATH, payment_path).click()
    time.sleep(3)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/payment'
    print('--------------切换支付结算页成功--------------')

    bridge_path = '/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[5]'
    driver.find_element(By.XPATH, bridge_path).click()
    time.sleep(3)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/bridge'
    print('--------------切换跨境结算页成功--------------')

    policy_path = '/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[6]'
    driver.find_element(By.XPATH, policy_path).click()
    time.sleep(3)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/policy'
    print('--------------切换智慧政策页成功--------------')

    insurance_path = '/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[7]'
    driver.find_element(By.XPATH, insurance_path).click()
    time.sleep(3)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/insurance'
    print('--------------切换保险页成功--------------')

    legal_path = '/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[8]'
    driver.find_element(By.XPATH, legal_path).click()
    time.sleep(3)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/legalAdvice'
    print('--------------切换法律咨询页成功--------------')

    homepage_path = '/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[1]'
    driver.find_element(By.XPATH, homepage_path).click()
    time.sleep(3)
    assert driver.current_url == r'https://dfmjtest.jsjfsz.com/#/index'
    print('--------------切换首页成功--------------')


def scroll_to_bottom(driver):
    actions = ActionChains(driver)
    actions.send_keys(Keys.END).perform()
    time.sleep(3)
    record_number_path = '/html/body/div[1]/div/div[2]/div[2]/div[2]/div[1]'
    record_number = driver.find_element(By.XPATH, record_number_path).text
    assert record_number.endswith(r'苏ICP备2024069547号-1')
    print('--------------备案号验证成功：{}--------------'.format(record_number))


if __name__ == '__main__':
    # webdriver的保存路径
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    # init.log_in()
    init.open_jsjf()
    tab_switch(init.driver)
    scroll_to_bottom(init.driver)