# Отчёт по лабораторной работе: Selenium Grid
## Цель работы
Изучить архитектуру Selenium Grid, настроить распределённую тестовую среду и выполнить кроссбраузерное тестирование с удалённым запуском тестов.
## Конфигурация тестовой среды

ОС: Windows
IDE: Visual Studio Code
Язык: Python 3.12
Фреймворк тестирования: pytest
Selenium Grid: 4.20.0
Способ запуска Grid: Docker
Браузеры:
Chrome (node)
Firefox (node)
Hub: Selenium Hub (Docker контейнер)
## Архитектура Selenium Grid

Selenium Grid состоит из:

Hub — центральный сервер, принимающий тестовые запросы
Nodes — удалённые машины с браузерами
Session — отдельное выполнение теста в браузере
В данной работе использовалась схема:
Hub → Chrome Node + Firefox Node
## Тестовые сценарии

Были разработаны следующие тесты:

1. Проверка заголовка сайта Google
2. Проверка заголовка сайта Python.org

## Результаты выполнения тестов

Все тесты выполнены успешно:

|        Тест        |  Браузер | Результат |
|                    |          |           |
| test_google_title  | Chrome   |   Passed  |
| test_google_title  | Firefox  |   Passed  |
| test_python_site   | Chrome   |   Passed  |
| test_python_site   | Firefox  |   Passed  |

Итого: 4/4 тестов пройдено успешно

## Лог выполнения

Тесты выполнялись удалённо через Selenium Grid
Создавались отдельные session для Chrome и Firefox
Node автоматически распределял тесты

Пример логов:
Session created by Distributor
Node Chrome / Firefox allocated successfully

## Особенности выполнения

Тесты выполнялись параллельно на разных браузерах
Selenium Grid автоматически распределяет нагрузку между node
Время выполнения увеличено из-за удалённого запуска (Docker)

## Вывод

В ходе работы была настроена распределённая тестовая среда Selenium Grid.
Были выполнены кроссбраузерные тесты с удалённым запуском через Hub и Nodes.
