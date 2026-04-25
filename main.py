# main.py

import sys
import asyncio
from twisted.internet import asyncioreactor


if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

# Instala el reactor compatible con scrapy-playwright
asyncioreactor.install()

from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
from drop.spiders.aliexpress import SpiderAliexpress  # ajusta el import si es necesario

if __name__ == "__main__":
    process = CrawlerProcess(get_project_settings())
    process.crawl(SpiderAliexpress)
    process.start()