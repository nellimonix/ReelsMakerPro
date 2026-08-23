<div align="center">
  <h1>Настройка загрузки на YouTube</h1>
  <p><a href="instruction.md">English</a> · <strong>Русский</strong></p>
</div>

Для загрузки видео на YouTube ReelsMakerPro требуется собственный OAuth-клиент Google для настольного приложения. Его создание бесплатно. Пароль Google не передаётся ReelsMakerPro: авторизация проходит через OAuth 2.0 в системном браузере.

> [!CAUTION]
> Никогда не публикуйте и не добавляйте в Git скачанный JSON с client secrets, OAuth-токены и файлы из `config/credentials/`. Каталог `config/` уже исключён из Git.

## 1. Создание или выбор проекта Google Cloud

1. Откройте [Google Cloud Console](https://console.cloud.google.com/).
2. Войдите в Google-аккаунт, связанный с вашим YouTube-каналом.
3. Откройте список проектов в верхней части страницы.
4. Выберите существующий проект или нажмите **New project**, укажите имя, например `ReelsMakerPro Uploader`, и создайте проект.

## 2. Включение YouTube Data API v3

1. Убедитесь, что выбран правильный проект.
2. Откройте **APIs & Services → Library**.
3. Найдите **YouTube Data API v3**.
4. Откройте API и нажмите **Enable**.

Актуальное описание этого требования доступно в [руководстве YouTube Data API](https://developers.google.com/youtube/v3/getting-started).

## 3. Настройка экрана согласия OAuth

В зависимости от текущего интерфейса Google Cloud этот раздел может называться **Google Auth Platform** или **APIs & Services → OAuth consent screen**.

1. Откройте **Google Auth Platform** и нажмите **Get started**, если проект ещё не настроен.
2. Укажите название приложения, например `ReelsMakerPro Uploader`.
3. Выберите **User support email** и укажите **Developer contact email**.
4. Выберите аудиторию:
   - **External** для обычного личного Google-аккаунта;
   - **Internal** только для проекта организации Google Workspace, если все пользователи находятся внутри этой организации.
5. Завершите создание конфигурации приложения.
6. Откройте **Data Access**, нажмите **Add or remove scopes** и добавьте используемую ReelsMakerPro область доступа YouTube:

   ```text
   https://www.googleapis.com/auth/youtube
   ```

7. Если приложение находится в режиме **Testing**, откройте **Audience → Test users** и добавьте Google-аккаунт, с которого будут загружаться видео.

Авторизация в режиме Testing может истекать через семь дней. Если Google снова попросит войти, повторите подключение аккаунта в ReelsMakerPro. Подробнее — в [документации Google о тестовых пользователях](https://support.google.com/cloud/answer/15549945).

## 4. Создание OAuth-клиента для настольного приложения

1. Откройте **Google Auth Platform → Clients**. В старом интерфейсе используйте **APIs & Services → Credentials**.
2. Нажмите **Create client** или **Create credentials → OAuth client ID**.
3. В качестве типа приложения выберите **Desktop app**.
4. Укажите понятное имя и создайте клиент.
5. Скачайте JSON-файл. Обычно его имя начинается с `client_secret_`.

Нужен именно OAuth client ID, а не обычный API key. Загрузка видео требует доступа к закрытым пользовательским данным и поэтому использует OAuth. Разница описана в [руководстве Google по учётным данным](https://developers.google.com/youtube/registering_an_application).

## 5. Размещение файла client secrets

Создайте следующую структуру рядом с EXE или в корне репозитория при запуске из исходного кода:

```text
config/
└── client_secrets/
    └── client_secret_....json
```

В `config/client_secrets/` должен находиться только один JSON-файл client secrets.

## 6. Подключение аккаунта

1. Запустите ReelsMakerPro.
2. Откройте раздел **Загрузка на YouTube**.
3. Добавьте аккаунт и завершите авторизацию в открывшемся браузере.
4. Проверьте запрашиваемые разрешения и разрешайте доступ только тогда, когда проект и имя приложения совпадают с созданным клиентом.

После авторизации ReelsMakerPro хранит OAuth-данные локально в `config/credentials/` и может загружать видео, не запрашивая пароль Google.

## Диагностика

- **Доступ заблокирован или приложение не проверено:** убедитесь, что аккаунт добавлен в **Audience → Test users**.
- **YouTube API has not been used:** проверьте, что в выбранном проекте включён **YouTube Data API v3**.
- **Не найден client secrets:** проверьте точную структуру `config/client_secrets/*.json` и запускайте приложение из того же каталога.
- **Выбран неправильный Google-аккаунт:** удалите аккаунт из ReelsMakerPro и авторизуйтесь заново с аккаунтом владельца канала.
- **Авторизация истекла:** подключение в режиме Testing может истечь через семь дней; добавьте аккаунт повторно.

По вопросам работы приложения используйте [раздел поддержки](SUPPORT.md). Не прикладывайте файлы с учётными данными и токены к публичным issues.
