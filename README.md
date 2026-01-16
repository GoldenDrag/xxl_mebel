## Запуск

### Шаг 1: Запустить docker

Прогнать команды для запуска контейнеров. Зайди в папку с .yml файлом и набери команды:
docker compose -f docker-compose.yml build
docker compose -f docker-compose.yml up -d

### Шаг 2: Запустить alembic

Прогнать коммандe внутри контейнера xxl_mebel_app:
alembic upgrade head


## Ручки

Документацию ручки можно получить по swagger'у http://localhost:8090

/furniture - GET запрос возварщают все данные по мебели
/furniture/{id:int} - GET возврат конкретной мебели
/orders - POST добавить новый запрос
/orders - GET запрос, работает только через query параметр {email:str}