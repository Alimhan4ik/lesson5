import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Инициализация драйвера Chrome
driver = webdriver.Chrome()

# Переход на страницу
driver.get("http://uitestingplayground.com/classattr")

# Находим синюю кнопку и кликаем
blue_button = driver.find_element(By.CSS_SELECTOR, ".btn.btn-primary")
blue_button.click()

# Ждём появления окна Alert
alert = WebDriverWait(driver, 10).until(EC.alert_is_present())

# Работаем с Alert: принимаем его (нажимаем "ОК")
alert.accept()

# Пауза для проверки нажатие Ok
time.sleep(5)

# Завершаем сессию драйвера
driver.quit()
