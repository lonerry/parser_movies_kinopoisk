import scrapy

from parser_movies_kinopoisk.items import ParserMoviesKinopoiskItem


class MoviesKinopoiskSpider(scrapy.Spider):
	name = "movies_kinopoisk"
	start_urls = ["https://www.kinopoisk.ru/lists/movies/top_1000/"]

	def parse(self, response):
		for item in response.css('[data-test-id="movie-list-item"]'):
			yield self._parse_movie(item)

		next_links = response.css('nav > a[data-test-id="next-link"]::attr(href)')
		if next_links:
			yield response.follow(next_links[-1].get(), callback=self.parse)

	def _parse_movie(self, item):
		name = item.css('[class*="desktop-list-main-info_mainTitle"] span::text').get()
		texts = item.css('[class*="desktop-list-main-info_secondaryText"]::text').getall()
		year = int(texts[-1].split(", ")[0]) if texts and texts[-1].strip() else None

		truncated = item.css('[class*="desktop-list-main-info_truncatedText"]::text').get()
		country = genre = director = None
		if truncated:
			parts = truncated.split(" • ")
			country = parts[0] if parts else None
			if len(parts) > 1:
				genre, _, director = parts[1].partition("Режиссёр: ")
				genre, director = genre.strip(), director.strip()

		rating_text = item.css('div[class*="styles_rating"] span[class*="styles_kinopoiskValue"]::text').get()
		rating = float(rating_text) if rating_text else None
		is_available_on_kinopoisk = item.css('[class*="styles_onlineButton"]').get() is not None

		return ParserMoviesKinopoiskItem(
			название=name,
			год=year,
			страна=country,
			жанр=genre,
			режиссёр=director,
			рейтинг=rating,
			возможно_смотреть_на_кинопоиске=is_available_on_kinopoisk,
		)
