import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# Инициализация драйвера Chrome
driver = webdriver.Chrome()

# Переход на страницу
driver.get("http://uitestingplayground.com/dynamicid")

# Поиск кнопки внутри определенного div-класса
blue_button = driver.find_element(By.XPATH, "//div[@class='container']/button")

# Клик по кнопке
blue_button.click()

# Пауза для проверки результата
time.sleep(3)

# Завершаем сессию драйвера
driver.quit()
