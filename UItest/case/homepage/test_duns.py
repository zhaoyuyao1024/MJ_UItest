from UItest.utils.commom import *


def test_search_entry(driver):
    if driver.current_url != r'https://dfmj.jsjfsz.com/index#/globalEnterpriseInfo':
        driver.get(r'https://dfmj.jsjfsz.com/index#/globalEnterpriseInfo')
    enterprise_name = r'/html/body/div[1]/div/div[2]/div[1]/div/form/div[1]/div/div[1]/div/input'
    driver.find_element(By.XPATH, enterprise_name).send_keys('valve')
    time.sleep(1)
    country_code = r'/html/body/div[1]/div/div[2]/div[1]/div/form/div[2]/div/div[1]/div/div[1]/div[1]/input'
    driver.find_element(By.XPATH, country_code).send_keys('美国')
    time.sleep(2)
    driver.find_element(By.XPATH, r'/html/body/div[2]/div[5]/div/div/div[1]/ul/li[213]/span').click()

    search_button = r'/html/body/div[1]/div/div[2]/div[1]/div/div[3]/button/span'
    driver.find_element(By.XPATH, search_button).click()
    time.sleep(2)
    assert driver.current_url.endswith(r'/globalEnterpriseInfo/search')
    print('--------------跳转查询结果页面正常--------------')

def test_search_result(driver):
    if driver.current_url != r'https://dfmj.jsjfsz.com/index#/globalEnterpriseInfo/search':
        driver.get(r'https://dfmj.jsjfsz.com/index#/globalEnterpriseInfo/search')
    count_xpath = driver.find_element(By.XPATH, r'/html/body/div[1]/div/div[2]/div[1]/div/div[1]/div/div[2]/div[2]/font')
    assert count_xpath.text is not None
    print('--------------剩余查询次数展示正常--------------')

    company_name_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div/div[2]/div[2]/div[1]/div/div[2]/div[1]/h3'
    driver.find_element(By.XPATH, company_name_xpath).click()
    time.sleep(2)
    if driver.current_url != r'https://dfmj.jsjfsz.com/index#/globalEnterpriseInfo/detail':
        confirm_window = driver.find_element(By.XPATH, r'/html/body/div[5]/div/div/div[2]/div[1]/div/p')
        assert confirm_window.text is not None
        print('--------------唤起查询请求正常--------------')
    else:
        print('--------------查询企业详情正常--------------')


if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.log_in(role=3)
    init.driver.get(r'https://dfmj.jsjfsz.com/index#/globalEnterpriseInfo')

    test_search_entry(init.driver)
    time.sleep(3)
    test_search_result(init.driver)
    init.driver.quit()