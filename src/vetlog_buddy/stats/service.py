#  Copyright 2026 Jose Morales contact@josdem.io
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License

import csv
from datetime import date
from logging import Logger

from vetlog_buddy.shared.config import get_settings
from vetlog_buddy.shared.stats_analyzer import StatsAnalyzer

VACCINES = ["Puppy", "C4CV", "C6CV", "Rabies", "TRICAT"]


class StatsService:
    def __init__(self):
        settings = get_settings()
        self.stats_analyzer = StatsAnalyzer()
        self.logger = Logger("StatsService")
        self.stats_path = settings.STATS_PATH

    def create_vaccines_report(self, name: str, data: list):
        self.logger.info("Creating vaccines report with %d rows", len(data))

        today = date.today()

        with open(
            self.stats_path + f"{name}-{today.strftime('%Y%m%d')}.csv",
            mode="w",
            newline="",
            encoding="utf-8",
        ) as file:
            writer = csv.writer(file)
            writer.writerow((["Month", "Count"]))
            writer.writerows(data)

    def create_stock_report(self) -> list:
        stock = []
        today = date.today().strftime("%Y%m%d")
        for vaccine in VACCINES:
            max_count = self.stats_analyzer.get_vaccine_max_count(
                self.stats_path + f"{vaccine}-{today}.csv"
            )
            stock.append([vaccine, max_count])

        with open(
            self.stats_path + f"Stock-{today}.csv",
            mode="w",
            newline="",
            encoding="utf-8",
        ) as file:
            writer = csv.writer(file)
            writer.writerow((["Vaccine", "Count"]))
            writer.writerows(stock)

        return stock
