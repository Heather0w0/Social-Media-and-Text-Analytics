import scrapy

class QuoteDetailSpider(scrapy.Spider):
    name = "quote_detail_spider"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["http://quotes.toscrape.com/"]

    def parse(self, response):
        print("Parsing main page!")

        quotes = response.xpath('//div[@class="quote"]')
        for quote in quotes:
            quote_text = quote.xpath('span[@class="text"]/text()').get()
            author = quote.xpath('span/small[@class="author"]/text()').get()
            tag = quote.xpath('div[@class="tags"]/a[1]/text()').get()


            author_page = quote.xpath('span/a/@href').get()
            author_page = response.urljoin(author_page)


            yield scrapy.Request(
                url=author_page,
                callback=self.parse_author,
                meta={'Quote': quote_text, 'Author': author, 'Tag': tag}
            )


        next_page = response.xpath('//li[@class="next"]/a/@href').get()
        if next_page:
            next_page = response.urljoin(next_page)
            yield scrapy.Request(url=next_page, callback=self.parse)

    def parse_author(self, response):
        print("Parsing author page!")


        quote = response.meta['Quote']
        author = response.meta['Author']
        tag = response.meta['Tag']


        birth_date = response.xpath('//span[@class="author-born-date"]/text()').get()
        bio = response.xpath('//div[@class="author-description"]/text()').get()

        yield {
            'Quote': quote,
            'Author': author,
            'Tag': tag,
            'Birthdate': birth_date,
            'Bio': bio.strip() if bio else None
        }

