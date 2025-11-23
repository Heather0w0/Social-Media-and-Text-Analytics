import scrapy

class QuoteSpider(scrapy.Spider):
    name = "quote_spider"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["http://quotes.toscrape.com/"]

    def parse(self, response):
        print("Parsing page!")

        quotes = response.xpath('//div[@class="quote"]')
        for quote in quotes:
            yield {
                'Quote': quote.xpath('span[@class="text"]/text()').get(),
                'Author': quote.xpath('span/small[@class="author"]/text()').get(),
                'Tag': quote.xpath('div[@class="tags"]/a[1]/text()').get()
            }

        next_page = response.xpath('//li[@class="next"]/a/@href').get()
        if next_page:
            next_page = response.urljoin(next_page)
            yield scrapy.Request(next_page, callback=self.parse)

