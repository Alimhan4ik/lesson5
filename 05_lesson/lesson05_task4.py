import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By

# Автоматическая установка драйвера Geckodriver
service = Service(GeckoDriverManager().install())

# Инициализация браузера Firefox
driver = webdriver.Firefox(service=service)

# Переход на страницу авторизации
driver.get("http://the-internet.herokuapp.com/login")

# Заполнение полей username и password
username_input = driver.find_element(By.ID, "username")
password_input = driver.find_element(By.ID, "password")

username_input.send_keys("tomsmith")
password_input.send_keys("SuperSecretPassword!")

# Нажимаем кнопку Login
login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_button.click()

# Чтение текста с зелёной плашки (flash message)
message = driver.find_element(By.ID, "flash").text.strip()

# Пауза для контроля результата
time.sleep(3)

# Выводим текст в консоль
print(message)

# Закрытие браузера
driver.quit()
