import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By

# Автоустановка драйвера Geckodriver для Firefox
service = Service(GeckoDriverManager().install())

# Инициализация браузера Firefox
driver = webdriver.Firefox(service=service)

# Переход на страницу
driver.get("http://the-internet.herokuapp.com/inputs")

# Нахождение поля ввода (используется селектор по тегу input)
input_field = driver.find_element(By.TAG_NAME, "input")

# Ввод текста "Sky"
input_field.send_keys("Sky")

# Пауза для контроля результата
time.sleep(3)

# Очистка поля ввода
input_field.clear()

# Ввод нового текста "Pro"
input_field.send_keys("Pro")

# Пауза для контроля результата
time.sleep(3)

# Закрытие браузера
driver.quit()
