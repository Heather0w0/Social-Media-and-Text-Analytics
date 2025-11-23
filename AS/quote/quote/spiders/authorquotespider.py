import scrapy

class AuthorQuoteSpider(scrapy.Spider):
    name = "authorquote"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        quotes = response.xpath('//div[@class="quote"]')
        for quote in quotes:
            text = quote.xpath('span[@class="text"]/text()').get().strip('“”')
            author = quote.xpath('span/small[@class="author"]/text()').get()
            first_tag = quote.xpath('div[@class="tags"]/a[@class="tag"]/text()').get()
            author_link = quote.xpath('span/a/@href').get()

    
            yield response.follow(author_link, callback=self.parse_author, meta={
                'text': text,
                'author': author,
                'first_tag': first_tag
            })

      
        next_page = response.xpath('//li[@class="next"]/a/@href').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_author(self, response):
        birthday = response.xpath('//span[@class="author-born-date"]/text()').get()
        bio = response.xpath('//div[@class="author-description"]/text()').get().strip()

        yield {
            'quote': response.meta['text'],
            'author': response.meta['author'],
            'first_tag': response.meta['first_tag'],
            'birthday': birthday,
            'bio': bio
        }
