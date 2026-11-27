"""Lightweight translation layer for NetLens.

English source strings double as keys, so every call site stays readable.
Missing RU entries simply fall back to English.
"""
from __future__ import annotations

from typing import Any

_LANGUAGE = "en"

RU: dict[str, str] = {
    # Splash / brand
    "Nmap was blind. NetLens sees.": "Nmap был слеп. NetLens видит.",
    # Navigation
    "Home": "Главная",
    "Port Scan": "Сканирование портов",
    "Network Graph": "Карта сети",
    "Attack Surface": "Поверхность атаки",
    "Traffic Analyzer": "Анализатор трафика",
    # Toolbar
    "subnet, IP or range": "подсеть, IP или диапазон",
    "[ SCAN ]": "[ СКАНИРОВАТЬ ]",
    "[ PORT SCAN ]": "[ ПОРТЫ ]",
    "Settings": "Настройки",
    "Toggle theme": "Переключить тему",
    "Light theme": "Светлая тема",
    "Dark theme": "Тёмная тема",
    "Open settings (Ctrl+,)": "Открыть настройки (Ctrl+,)",
    "Toggle light / dark theme (Ctrl+D)": "Переключить светлую / тёмную тему (Ctrl+D)",
    "Scan local subnet (F5)": "Сканировать подсеть (F5)",
    # Status / toasts
    "Ready.": "Готово.",
    "No subnet available — select an interface with an IP or enter one manually.":
        "Подсеть не найдена — выберите адаптер с IP или введите адрес вручную.",
    "Scanning...": "Сканирование...",
    "Scanning routed range (traceroute cartography)...":
        "Сканирование маршрутизируемого диапазона (картирование через traceroute)...",
    "{n} device found.": "Найдено устройств: {n}",
    "No subnet available for live scan.": "Нет подсети для живого сканирования.",
    "Live monitoring active — refresh every {interval}":
        "Живой мониторинг активен — обновление каждые {interval}",
    "Live Monitoring Stopped.": "Живой мониторинг остановлен.",
    "Live update — {n} devices — {interval} refresh":
        "Живое обновление — устройств: {n} — каждые {interval}",
    "No subnet available for continuous monitoring.":
        "Нет подсети для непрерывного мониторинга.",
    "Continuous monitoring active — 60s refresh":
        "Непрерывный мониторинг активен — обновление каждые 60 с",
    "Continuous monitoring stopped.": "Непрерывный мониторинг остановлен.",
    "Continuous update — {n} devices": "Непрерывное обновление — устройств: {n}",
    "No scan data to export.": "Нет данных сканирования для экспорта.",
    "Graph (csv) exported in {path}": "Граф (CSV) экспортирован: {path}",
    "Graph (png) exported to {path}": "Граф (PNG) экспортирован: {path}",
    "Traffic exported to {path}": "Трафик экспортирован: {path}",
    "Attack surface exported to {path}": "Поверхность атаки экспортирована: {path}",
    "Settings saved": "Настройки сохранены",
    "Theme switched to {theme}": "Тема переключена: {theme}",
    "Language switched to {language}": "Язык переключён: {language}",
    "// parsing vulnerabilities...": "// разбор уязвимостей...",
    "// scan complete": "// сканирование завершено",
    "// port found: {line}": "// найден порт: {line}",
    "// error: nmap not found — install Nmap and restart NetLens":
        "// ошибка: nmap не найден — установите Nmap и перезапустите NetLens",
    "// error: {message}": "// ошибка: {message}",
    "// error while scanning: {message}": "// ошибка сканирования: {message}",
    # Home
    "DEVICE INFO": "ИНФОРМАЦИЯ ОБ УСТРОЙСТВЕ",
    "ACTIONS": "ДЕЙСТВИЯ",
    "IP: —": "IP: —",
    "MAC: —": "MAC: —",
    "HOSTNAME: —": "ИМЯ: —",
    "VENDOR: —": "ПРОИЗВОДИТЕЛЬ: —",
    "[ PING ]": "[ PING ]",
    "[ TRACEROUTE ]": "[ TRACEROUTE ]",
    "// output here": "// вывод здесь",
    "// ping {ip}": "// ping {ip}",
    "// traceroute {ip}": "// traceroute {ip}",
    "// done.": "// готово.",
    "// interrupted.": "// прервано.",
    "Send to port scan": "Отправить на сканирование портов",
    "Send to Traffic Analyzer": "Отправить в анализатор трафика",
    "Send to Attack Surface": "Отправить в поверхность атаки",
    # Shared table headers
    "IP": "IP", "MAC": "MAC", "VENDOR": "ПРОИЗВОДИТЕЛЬ", "HOSTNAME": "ИМЯ",
    "PORT": "ПОРТ", "PROTO": "ПРОТОКОЛ", "SERVICE": "СЕРВИС", "VERSION": "ВЕРСИЯ",
    "RISK": "РИСК", "CVE ID": "CVE ID", "DETAIL": "ОПИСАНИЕ", "TIME": "ВРЕМЯ",
    "SRC": "ИСТОЧНИК", "DST": "НАЗНАЧЕНИЕ", "SIZE": "РАЗМЕР", "PKTS": "ПАКЕТЫ",
    "TARGET": "ЦЕЛЬ",
    # Scan options
    "TARGET": "ЦЕЛЬ",
    "SCAN TYPE": "ТИП СКАНИРОВАНИЯ",
    "DETECTION": "ОПРЕДЕЛЕНИЕ",
    "SCRIPTS": "СКРИПТЫ",
    "OUTPUT": "ВЫВОД",
    "TIMING": "СКОРОСТЬ",
    "CUSTOM FLAGS": "СВОИ ФЛАГИ",
    "Fast scan": "Быстрое сканирование",
    "SYN scan": "SYN-сканирование",
    "TCP connect": "TCP-подключение",
    "UDP scan": "UDP-сканирование",
    "NULL scan": "NULL-сканирование",
    "Xmas scan": "Xmas-сканирование",
    "All ports": "Все порты",
    "Aggressive": "Агрессивное",
    "No ping": "Без ping",
    "Service version": "Версия сервиса",
    "OS detection": "Определение ОС",
    "OS guess": "Предположение ОС",
    "Default scripts": "Стандартные скрипты",
    "Banner grab": "Захват баннеров",
    "Safe scripts": "Безопасные скрипты",
    "Vuln scan": "Поиск уязвимостей",
    "Vulners CVE": "Vulners CVE",
    "Malware detect": "Поиск вредоносного ПО",
    "Discovery": "Обнаружение",
    "HTTP enum": "Перебор HTTP",
    "HTTP headers": "HTTP-заголовки",
    "HTTP methods": "HTTP-методы",
    "SSL cert": "SSL-сертификат",
    "SSL ciphers": "SSL-шифры",
    "SMB shares": "Общие ресурсы SMB",
    "SMB users": "Пользователи SMB",
    "DNS brute": "Подбор DNS",
    "FTP anon": "Анонимный FTP",
    "SSH auth": "Методы SSH-авторизации",
    "Show open only": "Только открытые",
    "Verbose": "Подробный вывод",
    "Show reason": "Показывать причину",
    "Sneaky (slow)": "Тихий (медленно)",
    "Polite": "Вежливый",
    "Normal": "Обычный",
    "Insane (fast)": "Безумный (быстро)",
    "[ RUN SCAN ]": "[ ЗАПУСТИТЬ ]",
    "[ EXPORT SCAN ]": "[ ЭКСПОРТ ]",
    "// no active scan.": "// нет активного сканирования.",
    "// select options and run scan...": "// выберите опции и запустите сканирование...",
    "// error: no target specified": "// ошибка: цель не указана",
    "// Interrupted.": "// Прервано.",
    "// Done.": "// Готово.",
    # Graph
    "// network topology graph": "// карта топологии сети",
    "EXPORT": "ЭКСПОРТ",
    "CSV": "CSV", "PNG": "PNG",
    "[ LIVE ]": "[ LIVE ]",
    "[ CONTINUOUS ]": "[ НЕПРЕРЫВНО ]",
    # Attack surface
    "[ ANALYZE ]": "[ АНАЛИЗ ]",
    "[ SCANNING... ]": "[ СКАНИРОВАНИЕ... ]",
    "[ EXPORT CSV ]": "[ ЭКСПОРТ CSV ]",
    "HISTORY": "ИСТОРИЯ",
    "OPEN PORTS": "ОТКРЫТЫЕ ПОРТЫ",
    "VULNERABILITIES / CVE": "УЯЗВИМОСТИ / CVE",
    "// attack surface — select a target": "// поверхность атаки — выберите цель",
    "// ready": "// готово",
    "// error: invalid target — use a valid IP, CIDR or hostname":
        "// ошибка: неверная цель — укажите IP, CIDR или имя хоста",
    "// scanning {target}...": "// сканирование {target}...",
    "// scan complete — max risk: {risk}": "// сканирование завершено — максимальный риск: {risk}",
    # Traffic analyzer
    "DEVICES": "УСТРОЙСТВА",
    "[ SHOW ALL ]": "[ ПОКАЗАТЬ ВСЁ ]",
    "// traffic analyzer": "// анализатор трафика",
    "[ START ]": "[ СТАРТ ]",
    "[ CLEAR ]": "[ ОЧИСТИТЬ ]",
    "FILTER:": "ФИЛЬТР:",
    "IP, protocol, port or hostname...": "IP, протокол, порт или имя хоста...",
    "// ready — press [ START ] to begin capture":
        "// готово — нажмите [ СТАРТ ] для начала захвата",
    "// capturing on {iface}...": "// захват на {iface}...",
    "// cleared — press [ START ] to begin capture":
        "// очищено — нажмите [ СТАРТ ] для начала захвата",
    "// {n} packets captured — {elapsed}s": "// захвачено пакетов: {n} — {elapsed} с",
    "// showing {visible} of {total} packets": "// показано {visible} из {total} пакетов",
    "// {n} packets captured": "// захвачено пакетов: {n}",
    # Settings dialog / first run
    "Appearance": "Внешний вид",
    "Behavior": "Поведение",
    "Language": "Язык",
    "About": "О программе",
    "Theme": "Тема",
    "Dark": "Тёмная",
    "Light": "Светлая",
    "System": "Как в Windows",
    "Font size": "Размер шрифта",
    "Density": "Плотность",
    "Comfortable": "Комфортная",
    "Compact": "Компактная",
    "Accent colour": "Акцентный цвет",
    "Red (fixed)": "Красный (фиксированный)",
    "Network interface": "Сетевой адаптер",
    "Auto": "Авто",
    "Default subnet": "Подсеть по умолчанию",
    "Live refresh interval": "Интервал живого обновления",
    "Scan timeout (s)": "Таймаут сканирования (с)",
    "seconds": "секунд",
    "Start scan automatically": "Сканировать при запуске",
    "Desktop notifications": "Уведомления на рабочем столе",
    "Export folder": "Папка экспорта",
    "Browse...": "Обзор...",
    "Interface language": "Язык интерфейса",
    "English": "English",
    "Русский": "Русский",
    "Version": "Версия",
    "Author": "Автор",
    "License": "Лицензия",
    "OK": "ОК",
    "Cancel": "Отмена",
    "Apply": "Применить",
    "First run": "Первый запуск",
    "Get started": "Начать",
    "Choose your language and theme": "Выберите язык и тему",
    "Data is stored in %APPDATA%\\NetLens\\settings.json":
        "Данные хранятся в %APPDATA%\\NetLens\\settings.json",
}


def set_language(language: str) -> None:
    global _LANGUAGE
    _LANGUAGE = "ru" if language == "ru" else "en"


def language() -> str:
    return _LANGUAGE


def tr(text: str, **kwargs: Any) -> str:
    """Translate ``text`` for the active language and format placeholders."""
    translated = RU.get(text, text) if _LANGUAGE == "ru" else text
    if kwargs:
        try:
            return translated.format(**kwargs)
        except (KeyError, ValueError, IndexError):
            return translated
    return translated
