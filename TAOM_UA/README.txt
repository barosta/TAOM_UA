TAOM — Українською (All-in-One) v1.1.0
========================================

Що це
------
Єдиний український мовний модуль для TAOM. Він містить:
- український переклад TAOM та TAOM_Map;
- базовий український текст для Native / SandBox / SandBoxCore / StoryMode /
  CustomBattle та допоміжних модулів;
- обробник українського тексту UkrainianTextProcessor.dll.

Окремий мод «Ukrainization by Kovalskiy» / Ukrainian.K більше НЕ потрібен.

Встановлення
------------
1. Розпакуйте папку TAOM_UA у:
   ...\Mount & Blade II Bannerlord\Modules\
   Повинно вийти:
   ...\Modules\TAOM_UA\SubModule.xml
   ...\Modules\TAOM_UA\ModuleData\...
   ...\Modules\TAOM_UA\bin\Win64_Shipping_Client\UkrainianTextProcessor.dll

2. У лаунчері увімкніть:
   - TAOM.Dependencies
   - TAOM
   - TAOM_Map
   - TAOM_UA
   (LOTRLOME_Armory — за бажанням, якщо він у вас встановлений.)

3. Вимкніть або видаліть старий мод Ukrainian.K
   («Ukrainization by Kovalskiy»), інакше український текст може дублюватися
   або конфліктувати.

4. Запускайте гру. Мова гри — українська.

Важливо
-------
- Мод не потребує окремих Bannerlord.Harmony / ButterLib / UIExtenderEx /
  MBOptionScreen: TAOM.Dependencies уже містить потрібні бібліотеки.
- Якщо у вас оновлювався TAOM, переконайтеся, що версії TAOM і TAOM_UA
  сумісні. Цей переклад зібрано для TAOM v2.0.42.2.
- Перед оновленням модуля зробіть резервну копію папки TAOM_UA.

Автори та подяки
----------------
- TAOM та TAOM_Map — команда TAOM.
- Базова українізація та UkrainianTextProcessor — Kovalskyi.
- Український переклад TAOM, вичитка й пакування All-in-One — TAOM_UA.

Перевірка цілісності
--------------------
SHA-256 усіх файлів — у SHA256SUMS.txt на сторінці релізу або в репозиторії.
DLL не має цифрового підпису; звіряйте хеш і завантажуйте модуль лише
з офіційної сторінки Releases.

Права та ліцензія
-----------------
Це неофіційна похідна збірка. Права на TAOM, TAOM_Map, базову українізацію
та UkrainianTextProcessor.dll належать їхнім авторам. Докладно — NOTICE.md
у репозиторії.
