from UItest.utils.commom import *

def account_info(driver):
    account_xpath = r'/html/body/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div/ul/div[1]/li/ul/div[6]/a/li/span'
    driver.find_element(By.XPATH, account_xpath).click()
    time.sleep(2)

    user_name_xpath = r'/html/body/div/div[1]/div[2]/div[2]/section/div/div[2]/div[1]'
    user_name = driver.find_element(By.XPATH, user_name_xpath)

    user_mobile_xpath = r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[2]/div[2]'
    user_mobile = driver.find_element(By.XPATH, user_mobile_xpath)

    user_nickname_xpath = r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[2]/div[3]/div/input'
    user_nickname = driver.find_element(By.XPATH, user_nickname_xpath)

    assert user_name.text is not None
    assert user_mobile.text is not None
    assert user_nickname.text is not None
    print('--------------当前账户信息展示正常--------------')

def update_account_info(driver):
    driver.find_element(By.XPATH, r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[2]/div[4]/button[1]/span').click()
    time.sleep(1)
    toast = driver.find_element(By.CLASS_NAME, r'el-message__content')
    assert toast is not None, '--------------修改昵称正常--------------'
    time.sleep(2)

    driver.find_element(By.XPATH, r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[2]/div[4]/button[2]/span').click()
    time.sleep(1)
    window = driver.find_element(By.CLASS_NAME, r'el-dialog__header')
    assert window is not None
    # 点击取消关闭当前窗口
    driver.find_element(By.XPATH, r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[3]/div/div[3]/span/button[1]').click()
    time.sleep(1)

    driver.find_element(By.XPATH, r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[2]/div[4]/button[3]/span').click()
    time.sleep(1)
    tip = driver.find_element(By.CLASS_NAME, r'dialog-title')
    assert tip.text == '提示'
    print('--------------账号信息修改交互正常--------------')


if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.log_in(role=2)
    init.enter_console()

    account_info(init.driver)
    update_account_info(init.driver)

    init.driver.quit()
