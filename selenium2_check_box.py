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
time.sleep(1)

print('_'*20)
#  Найдем чек-бокс "Home" по CSS-селектору
home_box = driver.find_element(By.CSS_SELECTOR, "span.rc-tree-checkbox")

#  Кликнем в чек-боксе "Home"
home_box.click()
print('Check-box Home" is clicked or declicked')
#  Проверим, что чек-бокс "Home" отмечен (ожидаемый результат)
assert ("rc-tree-checkbox-checked" in home_box.get_attribute("class")) == True, 'Чек-бокс "Home" должен быть отмечен'
print('Check-box "Home" is selected')
time.sleep(3)

#  Кликнем в чек-боксе "Home"
home_box.click()
print('Check-box "Home" is clicked or declicked')
#  Проверим, что чек-бокс "Home" НЕотмечен (ожидаемый результат)
assert ("rc-tree-checkbox-checked" in home_box.get_attribute("class")) == False, 'Чек-бокс "Home" должен быть НЕотмечен'
print('Check-box "Home" is NOT selected')

print('_'*20)
time.sleep(5)
#  Найдем элемент, раскрывающий список/дерево, по CSS-селектору
tree_switcher = driver.find_element(By.CSS_SELECTOR, "span.rc-tree-switcher")

#  Кликнем по элементу, раскрывающему список/дерево
tree_switcher.click()
print('Click to open tree')
#  Проверим, что элемент, раскрывающий список/дерево, находится в режим "open" (ожидаемый результат)
assert ("rc-tree-switcher rc-tree-switcher_open" in tree_switcher.get_attribute("class")) == True, 'Список должен значится открытым'
print('Tree is open')
time.sleep(3)

#  Кликнем по элементу, скрывающему список/дерево
tree_switcher.click()
print('Click to hide tree')

#  Проверим, что элемент, раскрывающий список, находится в режим "close" (ожидаемый результат)
assert ("rc-tree-switcher rc-tree-switcher_close" in tree_switcher.get_attribute("class")) == True, 'Список должен значится cкрытым'
print('Tree is hide')

time.sleep(5)
#  Закрываем браузер
driver.close()