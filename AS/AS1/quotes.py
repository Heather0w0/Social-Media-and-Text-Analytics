import scrapy
from scrapy.crawler import CrawlerProcess

class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = ['https://quotes.toscrape.com/']

    def parse(self, response):
        for wrapper in response.xpath('//div[@class="quote"]'):
            quote = wrapper.xpath('span[@class="text"]/text()').get()
            yield {'Quote': quote}

# 运行爬虫并导出为CSV
if __name__ == '__main__':
    process = CrawlerProcess(settings={
        'FEEDS': {
            'quotes_output.csv': {'format': 'csv'},
        },
    })
    process.crawl(QuotesSpider)
    process.start()
