from UItest.utils.commom import *

def topbar_entrance(driver):
    # 点击图标进入消息中心
    bell_xpath = r'/html/body/div/div[1]/div[1]/div[2]/span/span/div'
    driver.find_element(By.XPATH, bell_xpath).click()
    time.sleep(2)

    entrance_xpath = r'/html/body/div[2]/div[2]/div[7]'
    driver.find_element(By.XPATH, entrance_xpath).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest-admin.jsjfsz.com/#/systemnotifymsgmanage?readFlag=0')
    print('--------------跳转消息中心页面正常--------------')

def tab_switch(driver):
    # 先进入消息中心页面
    topbar_entrance(driver)

    sys_notice_xpath = r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[2]/div[1]/div/div/div/div[3]'
    business_notice_xpath = r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[2]/div[1]/div/div/div/div[4]'
    push_notice_xpath = r'/html/body/div[1]/div[1]/div[2]/div[2]/section/div/div[2]/div[1]/div/div/div/div[5]'

    sys_notice = driver.find_element(By.XPATH, sys_notice_xpath)
    sys_notice.click()
    assert "active" in sys_notice.get_attribute("class")
    print('--------------系统通知tab切换正常--------------')
    time.sleep(2)

    business_notice = driver.find_element(By.XPATH, business_notice_xpath)
    business_notice.click()
    assert "active" in business_notice.get_attribute("class")
    print('--------------业务消息tab切换正常--------------')
    time.sleep(2)

    push_notice = driver.find_element(By.XPATH, push_notice_xpath)
    push_notice.click()
    assert "active" in push_notice.get_attribute("class")
    print('--------------消息推送tab切换正常--------------')
    time.sleep(2)



if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.log_in(role=2)
    init.enter_console()

    tab_switch(init.driver)