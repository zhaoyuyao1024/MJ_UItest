from UItest.utils.commom import *

config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'utils', 'config.yaml'))
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

def legal_knowledge_base(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/legalAdvice':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/legalAdvice')
    time.sleep(3)
    scroll_page_by_percent(driver, 50).scroll()
    knowledge_button = r'/html/body/div[1]/div/div[2]/div[1]/div[5]/div/div[2]/div[1]/div[2]'
    driver.find_element(By.XPATH, knowledge_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/legalAdvice/legalDetail?')
    print('--------------跳转法律知识库详情页面正常--------------')
    # driver.quit()

def abroad_case(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/legalAdvice':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/legalAdvice')
    time.sleep(3)
    scroll_page_by_percent(driver, 100).scroll()
    case_button = r'/html/body/div[1]/div/div[2]/div[1]/div[5]/div[2]/div[1]'
    driver.find_element(By.XPATH, case_button).click()
    time.sleep(2)
    assert driver.current_url.startswith(r'https://dfmjtest.jsjfsz.com/index#/legalAdvice/casesDetail?')
    print('--------------跳转出海案例详情页面正常--------------')
    # driver.quit()

def consultation(driver):
    if driver.current_url != r'https://dfmjtest.jsjfsz.com/index#/legalAdvice':
        driver.get(r'https://dfmjtest.jsjfsz.com/index#/legalAdvice')
    time.sleep(3)
    scroll_page_by_percent(driver, 30).scroll()
    consult_button = r'/html/body/div[1]/div/div[2]/div[1]/div[3]/div[3]/button'
    driver.find_element(By.XPATH, consult_button).click()
    time.sleep(2)
    scroll_page_by_percent(driver, 40).scroll()

    commit_button = driver.find_element(By.CSS_SELECTOR, '.el-button.el-button--primary.el-button--large.submit-btn')
    assert commit_button is not None
    print('--------------法律咨询表单展开正常--------------')
    # driver.quit()

if __name__ == '__main__':
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe")
    init.driver.get(r'https://dfmjtest.jsjfsz.com/index#/legalAdvice')
    init.log_in(role=2)
    consultation(init.driver)
    legal_knowledge_base(init.driver)
    abroad_case(init.driver)
    init.driver.quit()
