Тесты на:
1) создание заказа в Яндекс.Самокат с помощью API Яндекс.Самокат
2) запрос на получение заказа по треку заказа в Яндекс.Самокат с помощью API Яндекс.Самокат
Для запуска тестов должны быть установлены пакеты 
pytest (pip install pytest)
requests (pip install requests)
allure (pip install allure-pytest)

Запуск всех тестов выполняется командой pytest
Просмотреть можно через allure (на ПК должен быть установлен allure):
1. pytest --alluredir=allure-results - запуск тестов через pytest, созранение результатов в папку "allure-results"
2. allure serve allure-results - сохранение результатов прохода тестов и просмотр через браузер систему отчетов allure