from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import WebDriverException
import time
from datetime import datetime
import yaml
from . import ocr
import os

# 读取登录信息
config_path = os.path.join(os.path.dirname(__file__), 'config.yaml')
with open(config_path, 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file)  # 安全加载（防止执行恶意代码）

class initialize:
    def __init__(self, driver_path, url=data['URL']):
        """初始化 Chrome WebDriver。

        Args:
            driver_path: ChromeDriver 可执行文件路径。
            url: 平台首页 URL，默认从配置读取。
        """
        self.driver_path = driver_path
        self.url = url

        now = datetime.now().strftime('%y%m%d')
        self.msgcode = now
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")  # 启动时最大化窗口
        service = Service(executable_path=self.driver_path)
        self.driver = webdriver.Chrome(service=service, options=chrome_options)

    def open_jsjf(self):
        """
        使用Selenium驱动Chrome浏览器打开贸金平台首页
        """
        try:
            print("-----------------------Chrome浏览器启动成功-----------------------")
            self.driver.get(self.url)
            time.sleep(8) # 跳转后等待网页加载
        except WebDriverException as e:
            print("发生错误:", e)  # 捕获异常


    def log_in(self, role=1):
        """
        role: 1-管理员， 2-外贸企业
        """
        # 跳转首页
        self.open_jsjf()

        # 点击登录按钮
        log_in_icon_xpath = r'/html/body/div[1]/div/div[1]/div/div[1]/div[2]/div/div[3]'
        self.driver.find_element(By.XPATH, log_in_icon_xpath).click()
        time.sleep(3)

        # 输入账号密码
        # 管理员
        if role == 1:
            username = data['USERINFO']['NAME']
            password = data['USERINFO']['PASSWORD']
        # 外贸企业
        elif role == 2:
            username = data['ENTERPRISE']['NAME']
            password = data['ENTERPRISE']['PASSWORD']
        # 生产环境外贸企业
        elif role == 3:
            username = data['ENTERPRISE_PROD']['NAME']
            password = data['ENTERPRISE_PROD']['PASSWORD']
        else:
            raise ValueError("Unsupported role: {}".format(role))
        user_enter_xpath = r'/html/body/div[1]/div/div/div/div[2]/div[2]/div[1]/div[2]/div/input'
        self.driver.find_element(By.XPATH, user_enter_xpath).send_keys(username)
        time.sleep(3)
        pwd_enter_xpath = r'/html/body/div[1]/div/div/div/div[2]/div[2]/div[2]/div[2]/div/input'
        self.driver.find_element(By.XPATH, pwd_enter_xpath).send_keys(password)
        time.sleep(2)

        # 输入短信验证码
        msg_code_xpath = r'/html/body/div[1]/div/div/div/div[2]/div[2]/div[3]/div[2]/div[1]/div/input'
        self.driver.find_element(By.XPATH, msg_code_xpath).send_keys(self.msgcode)
        time.sleep(2)
        msg_code_button = r'/html/body/div[1]/div/div/div/div[2]/div[2]/div[3]/div[2]/div[2]'
        self.driver.find_element(By.XPATH, msg_code_button).click()
        time.sleep(2)

        # 输入图片验证码
        current_url = self.driver.current_url
        max_attempts = 5  # 最大重试次数
        
        while current_url == self.driver.current_url and max_attempts > 0:
            time.sleep(2)
            try:
                # 先清空已输入的验证码
                captcha_enter_xpath = r'/html/body/div[1]/div/div/div/div[2]/div[2]/div[4]/div[2]/div/div/input'
                self.driver.find_element(By.XPATH, captcha_enter_xpath).clear()

                # 识别验证码结果
                captcha_img_xpath = r'/html/body/div[1]/div/div/div/div[2]/div[2]/div[4]/div[2]/img'
                captcha_img = self.driver.find_element(By.XPATH, captcha_img_xpath)
                captcha_text = ocr.recognize_math_captcha(captcha_img)
                
                # 检查验证码识别是否成功
                if captcha_text is None:
                    # 识别验证码结果
                    captcha_text = ocr.recognize_math_captcha(captcha_img)
                    time.sleep(3)
                    continue
                
                print("识别到验证码: {}, 剩余重试次数: {}".format(captcha_text, max_attempts -1 ))
                # 输入验证码结果
                self.driver.find_element(By.XPATH, captcha_enter_xpath).send_keys(str(captcha_text))
                time.sleep(2)
                
            except Exception as e:
                print("验证码处理过程中发生错误: {}".format(e))

                if max_attempts > 0:
                    print("剩余重试次数: {}".format(max_attempts))
                    time.sleep(3)
                else:
                    print("验证码识别重试次数已用完，请检查验证码图片或网络连接")
                    break

            finally:
                # 点击登录
                max_attempts -= 1
                log_in_xpath = r'/html/body/div[1]/div/div/div/div[2]/div[3]'
                self.driver.find_element(By.XPATH, log_in_xpath).click()
                time.sleep(3)

    def enter_console(self):
        console_xpath = r'/html/body/div[1]/div/div[1]/div/div[1]/div[2]/div/span[1]'
        self.driver.find_element(By.XPATH, console_xpath).click()
        time.sleep(20)
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[-1])

    # def explicit_wait(self, time, element):
    #     wait = WebDriverWait(self.driver, time)
    #     wait.until(EC.presence_of_element_located((By.XPATH, element)))


class scroll_page_by_percent:
    def __init__(self, driver, percentage):
        self.driver = driver
        self.percentage = percentage

    def scroll(self):
        total_height = self.driver.execute_script("return document.body.scrollHeight")
        scroll_to = total_height * (self.percentage / 100)
        self.driver.execute_script("window.scrollTo(0, {})".format(scroll_to))
        time.sleep(2)

if __name__ == "__main__":
    init = initialize(driver_path=r"D:\webDriver\chromedriver.exe", url=data['URL'])
    init.log_in()