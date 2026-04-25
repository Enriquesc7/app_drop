import scrapy
from scrapy_playwright.page import PageMethod
from drop.items import DropItem

class SpiderAliexpress(scrapy.Spider):
    name = 'aliexpress'

    def start_requests(self):
        url = 'https://es.aliexpress.com/w/wholesale-Camas-y-muebles.html?isFromCategory=y&categoryUrlParams=%7B%22q%22%3A%22Camas+y+muebles%22%2C%22postCatIds%22%3A%22100006664%22%7D&SearchText=Camas+y+muebles'
        self.logger.info("Enviando solicitud con Playwright")
        yield scrapy.Request(
            url=url,
            callback=self.parse,
            meta={
                'playwright': True,
                'playwright_include_page': True,
                'playwright_page_methods': [
                    PageMethod('wait_for_selector', 'a[class*="search-card-item"]')
                ]
            },
            errback=self.errback
        )

    def parse(self, response):
        self.logger.info("parse() ejecutado")
        links = response.xpath('//a[contains(@class,"search-card-item")]/@href').getall()
        self.logger.info(f"Se encontraron {len(links)} enlaces")

        for link in links:
            item = DropItem()
            if link.startswith("//"):
                item['url'] = "https:" + link
            elif link.startswith("/"):
                item['url'] = "https://es.aliexpress.com" + link
            else:
                item['url'] = link
            yield item

    async def errback(self, failure):
        page = failure.request.meta.get('playwright_page')
        if page:
            await page.close()