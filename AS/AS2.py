import scrapy
from scrapy.crawler import CrawlerProcess

class QuotesSpider(scrapy.Spider):
    name = "quotes_mgp_as2"
    start_urls = ['https://quotes.toscrape.com/']

    def parse(self, response):

        wrappers = response.xpath('//div[@class="quote"]')

        for wrapper in wrappers:
            quote = wrapper.xpath('span[@class="text"]/text()').get()
            author = wrapper.xpath('span/small[@class="author"]/text()').get()

            first_tag = wrapper.xpath('div[@class="tags"]/a[@class="tag"]/text()').get()


            print(f"Quote: {quote} | Author: {author} | First Tag: {first_tag}")


            yield {
                'Quote': quote,
                'Author': author,
                'First_Tag': first_tag
            }


if __name__ == "__main__":
    process = CrawlerProcess(settings={
        'FEEDS': {
            'quotes_as2_output.csv': {'format': 'csv'},
        },
    })

    process.crawl(QuotesSpider)
    process.start()
