import scrapy
from scrapy.crawler import CrawlerProcess

class TagsSpider(scrapy.Spider):
    name = "tags"
    start_urls = ['https://quotes.toscrape.com/']

    def parse(self, response):
        all_tags = response.xpath('//div[@class="tags"]/a[@class="tag"]/text()').getall()
        for tag in all_tags:
            yield {'Tag': tag}

# 运行爬虫并导出为CSV
if __name__ == '__main__':
    process = CrawlerProcess(settings={
        'FEEDS': {
            'tags_output.csv': {'format': 'csv'},
        },
    })
    process.crawl(TagsSpider)
    process.start()
