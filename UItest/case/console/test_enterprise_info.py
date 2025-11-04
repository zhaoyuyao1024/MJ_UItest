from UItest.utils.commom import *

def test_enterprise_info(driver):
    # 导航栏一级入口
    enterprise_manage_xpath = r'/html/body/div/div[1]/div[2]/div[1]/div[1]/div[1]/div/ul/div[1]/li/ul/div[5]/li/div/span'
    driver.find_element(By.XPATH, enterprise_manage_xpath).click()
    time.sleep(2)

    # 导航栏二级入口
    enterprise_info_xpath = r'/html/body/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div/ul/div[1]/li/ul/div[5]/li/ul/div[1]/a/li'
    driver.find_element(By.XPATH, enterprise_info_xpath).click()
    time.sleep(2)

    current_enterprise = driver.find_element(By.XPATH, r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[1]/div[2]/div[2]/table/thead/tr/th[7]/div')
    assert current_enterprise is not None
    print('--------------当前企业展示正常--------------')

    add_button_xpath = r'/html/body/div/div[1]/div[2]/div[2]/section/div/div[1]/div[1]/button'
    driver.find_element(By.XPATH, add_button_xpath).click()
    time.sleep(2)
    assert driver.current_url.endswith(r'/verifyenterprise/edit?isnew=1')
    print('--------------新增企业页面展示正常--------------')

def test_operator_info(driver):
    # 导航栏二级入口
    operator_info_xpath = r'/html/body/div/div[1]/div[2]/div[1]/div[1]/div[1]/div/ul/div[1]/li/ul/div[5]/li/ul/div[2]/a/li/span'
    driver.find_element(By.XPATH, operator_info_xpath).click()
    time.sleep(2)

    # 顶tab身份标识
    role_icon_xpath = r'/html/body/div/div[1]/div[1]/div[2]/div[1]'
    role_icon = driver.find_element(By.XPATH, role_icon_xpath)

    # 当前角色是经办人
    if role_icon.text.startswith("升级管理员"):
        print('当前账号是企业经办人角色')
        identity = driver.find_element(By.XPATH, r'/html/body/div/div[1]/div[2]/div[2]/section/div/div[1]/div[2]/div[3]/table/tbody/tr/td[3]/div/div/div')
        assert identity is not None
        print('--------------经办人信息展示正常--------------')

        upgrade_xpath = r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[1]/div[1]/div/div[2]'
        driver.find_element(By.XPATH, upgrade_xpath).click()
        assert driver.find_element(By.CLASS_NAME, r'el-dialog__header')
        print('--------------升级管理员页面展示正常--------------')

    # 当前角色是管理员
    else:
        print('当前账号是企业管理员角色')
        identity = driver.find_element(By.XPATH, r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[1]/div[2]/div[3]/table/tbody/tr/td[3]/div/div/div')
        assert identity is not None
        print('--------------管理员信息展示正常--------------')

        add_xpath = r'/html/body/div/div[1]/div[2]/div[2]/section/div/div[1]/div[1]/div/button/span'
        driver.find_element(By.XPATH, add_xpath).click()
        assert driver.find_element(By.CLASS_NAME, r'dialog-title')
        print('--------------经办人新增页面展示正常--------------')

if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.log_in(role=2)
    init.enter_console()

    test_enterprise_info(init.driver)
    test_operator_info(init.driver)

    init.driver.quit()