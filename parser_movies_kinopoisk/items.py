# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class ParserMoviesKinopoiskItem(scrapy.Item):
    название = scrapy.Field()
    год = scrapy.Field()
    страна = scrapy.Field()
    жанр = scrapy.Field()
    режиссёр = scrapy.Field()
    рейтинг = scrapy.Field()
    возможно_смотреть_на_кинопоиске = scrapy.Field()
