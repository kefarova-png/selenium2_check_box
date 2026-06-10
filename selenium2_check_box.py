#  Импортируем необходимые библиотеки и модули
#  import datetime
import time
#  from trio import current_time
#  from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
#  from selenium.webdriver.common.action_chains import ActionChains
#  import pyautogui


#  Chrome. Создаём переменную для опций браузера
options = webdriver.ChromeOptions()
#  Пишем в опции: detach, True -- чтобы Chrome не закрывал окно браузера после завершения работы кода
options.add_experimental_option("detach",True)
#  Создаём вебдрайвер Chrome, с автоматической проверкой/установкой драйвера и c настройками, которые в options
driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options
)
#  Открываем вебдрайвером ссылку
driver.get('https://demoqa.com/checkbox')
#  Устанавливаем размер окна
driver.set_window_size(920,1080)
time.sleep(3)

#  Поставим галочку в чек-боксе "Home"
driver.find_element(By.XPATH, "//span[@role='checkbox']").click()
time.sleep(1)
driver.find_element(By.XPATH, "//span[@role='checkbox']").is_selected()
print('Check-box "Home" selected')
time.sleep(5)

#  Раскроем список
driver.find_element(By.XPATH, "/html/body/div/div/div/div/div[2]/div[1]/div[1]/div[3]/div/div/div/div[1]/span[2]").click()
time.sleep(5)
print('List expanded')

#  Проверим проставленность галочек в чек-боксах в раскрывшемся списке
driver.find_element(By.XPATH, "//span[@aria-label='Select Desktop']").is_selected()
print('Check-box "Desktop" selected')
driver.find_element(By.XPATH, "//span[@aria-label='Select Documents']").is_selected()
print('Check-box "Documents" selected')
driver.find_element(By.XPATH, "//span[@aria-label='Select Downloads']").is_selected()
print('Check-box "Downloads" selected')