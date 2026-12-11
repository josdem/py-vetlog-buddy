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
from vetlog_buddy.shared.config import get_settings


class StatsAnalyzer:
    def __init__(self):
        settings = get_settings()
        self.stats_path = settings.STATS_PATH

    def get_vaccine_max_count(self, name: str) -> int:
        today = date.today().strftime("%Y%m%d")

        with open(
            self.stats_path + f"{name}-{today}.csv", newline="", encoding="utf-8"
        ) as f:
            reader = csv.DictReader(f)  # each row becomes a dict keyed by header
            for row in reader:
                self.logger.info("Row: %s", row.items())
