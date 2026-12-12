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
import pytest
from datetime import date
import os

from unittest.mock import MagicMock, patch
from vetlog_buddy.shared.config import Settings
from vetlog_buddy.stats.service import StatsService

TMP_PATH = "/tmp/"

data = [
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


@pytest.fixture
def mock_env_vars():
    with patch.dict(
        os.environ,
        {
            "DB_HOST": "localhost",
            "DB_NAME": "vetlog",
            "DB_USER": "vetlogUser",
            "DB_PASSWORD": "vetlogDB",
            "FACTOR": "0.5",
            "STATS_PATH": "/tmp/",
        },
    ):
        yield


def test_create_vaccines_report(mock_env_vars):
    """Test creating a vaccines report"""

    settings = Settings()
    service = StatsService()
    service.logger = MagicMock()
    service.create_vaccines_report("rabies", data)

    # Check if the file was created
    today = date.today()
    report_file = settings.STATS_PATH + f"rabies-{today.strftime('%Y%m%d')}.csv"
    assert os.path.exists(report_file)

    # Check the content of the file
    with open(report_file, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = list(reader)
        assert rows == [["Month", "Count"]] + data

    # Check if the logger was called
    service.logger.info.assert_called_once_with(
        "Creating vaccines report with %d rows", len(data)
    )


def test_create_stock_report(mock_env_vars):
    """Test creating a stock report"""

    settings = Settings()
    service = StatsService()
    service.logger = MagicMock()

    # Mock the get_vaccine_max_count method to return a fixed value
    service.stats_analyzer.get_vaccine_max_count = MagicMock(return_value=10)

    stock = service.create_stock_report()

    # Check if the file was created
    today = date.today()
    report_file = settings.STATS_PATH + f"Stock-{today.strftime('%Y%m%d')}.csv"
    assert os.path.exists(report_file)

    # Check the content of the file
    with open(report_file, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        rows = list(reader)
        expected_rows = [["Vaccine", "Count"]] + [
            [vaccine, "10"] for vaccine in ["Puppy", "C4CV", "C6CV", "Rabies", "TRICAT"]
        ]
        assert rows == expected_rows

    # Check if the returned stock matches the expected values
    assert stock == [
        [vaccine, 10] for vaccine in ["Puppy", "C4CV", "C6CV", "Rabies", "TRICAT"]
    ]
