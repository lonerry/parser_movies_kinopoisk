# Парсер фильмов Кинопоиска

Скрапер топ-1000 фильмов с Кинопоиска. Собирает название, год, страну, жанр, режиссёра, рейтинг и доступность для просмотра.

## Установка

```bash
pip install -r requirements.txt
```

## Использование

1. **Куки** — Kinopoisk показывает капчу. Пройди её в браузере и экспортируй куки в `parser_movies_kinopoisk/cookies.json`.

2. **Запуск:**
   ```bash
   scrapy crawl movies_kinopoisk
   ```

3. Результат сохраняется в `movies_kinopoisk.json`.

## Структура данных

```json
{
  "название": "Побег из Шоушенка",
  "год": 1994,
  "страна": "США",
  "жанр": "драма",
  "режиссёр": "Фрэнк Дарабонт",
  "рейтинг": 9.1,
  "возможно_смотреть_на_кинопоиске": false
}
```

## Экспорт куки из браузера

В DevTools (F12 → Console):

```javascript
copy(JSON.stringify(
  document.cookie.split('; ')
    .filter(Boolean)
    .map(c => {
      const eq = c.indexOf('=');
      return {
        name: c.slice(0, eq),
        value: decodeURIComponent(c.slice(eq + 1)),
        domain: '.kinopoisk.ru'
      };
    }),
  null,
  2
))
```

> Для полного набора куки (включая HttpOnly) используй расширение Cookie-Editor или EditThisCookie.
