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

from vetlog_buddy.shared.stats_analyzer import StatsAnalyzer

import csv
from pathlib import Path

TMP_PATH = "/tmp/"


def test_get_vaccine_max_count():
    # Create a temporary CSV file with test data
    csv_content = [
        ["Vaccine", "Count"],
        ["Vaccine A", "10"],
        ["Vaccine B", "20"],
        ["Vaccine C", "15"],
    ]

    path = Path(f"{TMP_PATH}test_vaccine.csv")
    with path.open("x", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(csv_content)

    analyzer = StatsAnalyzer()
    max_count = analyzer.get_vaccine_max_count(str(path))
    assert max_count == 20
