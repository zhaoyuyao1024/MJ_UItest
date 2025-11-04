from UItest.utils.commom import *
from selenium.webdriver.support.ui import WebDriverWait


config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'config.yaml'))
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

tab_xpath = r'/html/body/div[1]/div/div[1]/div/div[1]/div[1]/div[2]/div/div'
sub_tab_xpath = r'/html/body/div[2]/div[1]/div/div[1]'

def exhibition_search(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/exhibition':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/exhibition')
    time.sleep(2)
    search_button = r'/html/body/div[1]/div/div[2]/div[1]/div[1]/div[3]/div'
    driver.find_element(By.XPATH, search_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/exhibition/list')
    print('--------------跳转展会搜索页面正常--------------')

def time_and_area(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/exhibition':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/exhibition')
    time.sleep(2)
    scroll_page_by_percent(driver, 20).scroll()
    calendar_xpath = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[2]/div[1]/div[2]/img'
    img_src = driver.find_element(By.XPATH, calendar_xpath).get_attribute('src')
    assert img_src == r'https://mjptfile.oss-cn-shanghai.aliyuncs.com/v2.0/exhibition/home6.png'
    print('--------------日历楼层展示正常--------------')
    exhibition_button = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[2]/div[2]/div[2]/div[1]/div/div[5]/div[1]'
    driver.find_element(By.XPATH, exhibition_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/exhibition/list/detail?')
    print('--------------展会详情页跳转正常--------------')

def news_and_information(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/exhibition':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/exhibition')
    scroll_page_by_percent(driver, 35).scroll()
    news_button = r'/html/body/div[1]/div/div[2]/div[1]/div[3]/div[1]/div[3]'
    driver.find_element(By.XPATH, news_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/policy?articleType=0')
    print('--------------展会新闻咨询页跳转正常--------------')

def manual_list(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/exhibition':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/exhibition')
    scroll_page_by_percent(driver, 50).scroll()
    manual_button = r'/html/body/div[1]/div/div[2]/div[1]/div[4]/div/div/div[1]/div[3]'
    driver.find_element(By.XPATH, manual_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/exhibitionManualList')
    print('--------------展会手册列表页跳转正常--------------')

    preview_button = r'/html/body/div[1]/div/div[2]/div[1]/div[2]/div[2]/div[1]/div[2]/button[1]/span'
    driver.find_element(By.XPATH, preview_button).click()
    time.sleep(4)
    windows = driver.window_handles
    driver.switch_to.window(windows[-1])
    assert driver.current_url.startswith('blob:https://dfmjtest.jsjfsz.com/')
    print('--------------展会手册预览正常--------------')


if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    # 进入参展报名页面
    init.driver.get(r'https://dfmjtest.jsjfsz.com/')
    time.sleep(2)
    init.driver.find_element(By.XPATH, tab_xpath).click()
    time.sleep(2)
    init.driver.find_element(By.XPATH, sub_tab_xpath).click()

    exhibition_search(init.driver)
    time_and_area(init.driver)
    news_and_information(init.driver)
    manual_list(init.driver)

    init.driver.quit()