from UItest.utils.commom import *

config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'config.yaml'))
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

tab_xpath = r'/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[2]/div/div'
sub_tab_xpath = r'/html/body/div[2]/div[1]/div/div[2]'

def local_exhibition_search(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/exhibitionRegistration':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/exhibitionRegistration')
    search_button = r'/html/body/div[1]/div/div[2]/div[1]/div[1]/div[2]/div'
    driver.find_element(By.XPATH, search_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/projects/list?keyword=')
    print('--------------跳转展会搜索页面正常--------------')

def exhibition_hall(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/exhibitionRegistration':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/exhibitionRegistration')
    scroll_page_by_percent(driver, 20).scroll()
    hall_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[2]/div[2]/div[1]/div[1]'
    driver.find_element(By.XPATH, hall_xpath).click()
    time.sleep(2)
    print('--------------跳转展馆详情页面正常--------------')

def exhibition_project(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/exhibitionRegistration':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/exhibitionRegistration')
    scroll_page_by_percent(driver, 55).scroll()
    project_button = r'/html/body/div[1]/div/div[2]/div[1]/div[4]/div/div[1]/div[3]'
    driver.find_element(By.XPATH, project_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/projects/list')
    print('--------------跳转会展项目列表页面正常--------------')

def related_regulations(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/exhibitionRegistration':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/exhibitionRegistration')
    scroll_page_by_percent(driver, 90).scroll()
    regulations_button = r'/html/body/div[1]/div/div[2]/div[1]/div[5]/div[1]/div[1]/div[3]'
    driver.find_element(By.XPATH, regulations_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/regulation/list')
    print('--------------跳转相关法规列表页面正常--------------')

if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    # 进入办展备案页面
    init.driver.get(r'https://dfmjtest.jsjfsz.com/')
    time.sleep(2)
    init.driver.find_element(By.XPATH, tab_xpath).click()
    time.sleep(2)
    init.driver.find_element(By.XPATH, sub_tab_xpath).click()
    time.sleep(2)

    local_exhibition_search(init.driver)
    exhibition_hall(init.driver)
    exhibition_project(init.driver)
    related_regulations(init.driver)

    init.driver.quit()