# mobile/ — Android-версия

## Требования
- Android Studio Hedgehog (2023.1.1) или новее
- JDK 17
- Android SDK (API 34)

## Как открыть
1. File → Open → выбрать папку `mobile/`
2. Дождаться синхронизации Gradle
3. Запустить на эмуляторе или реальном устройстве

## Где что лежит
- `VERSION` — текущая версия (читается при сборке → BuildConfig.VERSION_NAME)
- `app/src/main/java/com/example/up0114/` — код
  - `MainActivity.kt` — форма и обработчики
  - `Calculator.kt` — расчёт, ставка RATE = 80
  - `HistoryRepository.kt` — файл history.txt
  - `JournalLogger.kt` — файл journal.txt
- `app/src/main/res/layout/activity_main.xml` — вёрстка
- `app/src/main/res/values/` — строки, цвета, темы

## Файлы, создаваемые при запуске
Лежат в /data/data/com.example.up0114/files/:
- history.txt
- journal.txt

## Как сменить версию
Отредактировать `mobile/VERSION`, пересобрать проект.