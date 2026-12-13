# Історія змін

## v1.1.0 — 2026-12-13

- Об'єднано `TAOM_UA` і `Ukrainian.K` / `Ukrainization by Kovalskiy` в один модуль.
- Прибрано жорстку залежність від `Ukrainization by Kovalskiy`.
- Додано `UkrainianTextProcessor.dll` і відповідний `SubModule` у `SubModule.xml`.
- `LOTRLOME_Armory` зроблено необов'язковим через `DependedModuleMetadata`.
- Перенесено базові українські XML для Native / SandBox / SandBoxCore / StoryMode / CustomBattle та допоміжних модулів.
- Разом: 193 XML, 53 655 рядків, 0 російських літер `ы э ъ ё`.
- Додано README, `NOTICE.md`, `SECURITY.md`, `SHA256SUMS.txt` і скрипти перевірки.
- Додано CI-перевірку XML, залежностей, хешів і відсутності секретів.

## v1.0.0 — 2026-11-25

- Перший публічний варіант українського перекладу TAOM.
- Окрема залежність від `Ukrainian.K` / `Ukrainization by Kovalskiy`.
