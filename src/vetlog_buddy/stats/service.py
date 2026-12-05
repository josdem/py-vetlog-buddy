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

data = [
    ["Month", "Count"],
    ["01", "5"],
    ["02", "4"],
    ["03", "5"],
    ["04", "8"],
    ["05", "3"],
    ["06", "9"],
    ["07", "12"],
    ["08", "13"],
    ["09", "9"],
    ["10", "5"],
    ["11", "5"],
]

TMP_PATH = "/tmp/"


class StatsService:
    def __init__(self):
        settings = get_settings()
        self.logger = Logger("StatsService")
        self.stats_path = settings.STATS_PATH

    def create_vaccines_report(self, data: list):
        self.logger.info("Creating vaccines report with %d rows", len(data))

        today = date.today()

        with open(
            self.stats_path + f"rabies-{today.strftime('%Y%m%d')}.csv",
            mode="w",
            newline="",
            encoding="utf-8",
        ) as file:
            writer = csv.writer(file)
            writer.writerows(data)
