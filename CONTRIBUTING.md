# Вклад в NetLens

Спасибо за интерес к проекту. NetLens — инструмент для авторизованного аудита сетей, поэтому любые изменения должны сохранять эту границу.

> EN: Bug reports and pull requests are welcome. Keep changes focused, tested and scoped to authorized network auditing.

## Как сообщить о баге

1. Проверьте, что проблема воспроизводится на актуальной версии.
2. Откройте issue по шаблону **Bug report** и приложите:
   - версию Windows, Python и NetLens (`venv\Scripts\python.exe __main__.py --version`);
   - выбранный сетевой интерфейс и подсеть/цель;
   - шаги воспроизведения и ожидаемый результат;
   - вывод консоли или traceback, если приложение упало.

Не публикуйте в issue реальные MAC-адреса, внутренние IP и данные трафика, если это не критично для воспроизведения.

## Как предложить идею

Используйте шаблон **Feature request**. Опишите задачу, которую нужно решить, а не только желаемую реализацию. Уточните, для какого сценария аудита это полезно.

## Разработка

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Проверки перед PR:

```powershell
venv\Scripts\python.exe -m compileall -q core ui __main__.py
venv\Scripts\python.exe __main__.py --version
venv\Scripts\python.exe __main__.py --help
git diff --check
```

Правила:

- одну тему на PR — так изменения проще проверять;
- публичный интерфейс и строки UI локализуются в `ui/i18n.py`;
- тема и палитра задаются в `ui/theme.py`, граф обновляется через `applyTheme()` в `ui/assets/graph.html`;
- версия меняется только в `core/version.py`;
- новые зависимости добавляются в `requirements.txt` с обоснованием;
- воркеры не должны ронять приложение при отсутствии nmap или битом XML.

## Pull request

- Короткое описание: что изменилось и зачем.
- Свяжите PR с issue, если он есть.
- Добавьте скриншот, если меняется интерфейс.
- Убедитесь, что `git status` не содержит временных файлов, логов и личных настроек.

## Безопасность

Уязвимости не публикуются в обычных issue. Следуйте инструкции в [SECURITY.md](SECURITY.md).
