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

import argparse

from vetlog_buddy.shared.logger import Logger
from vetlog_buddy.shared.database import get_session
from vetlog_buddy.stats.service import StatsService
from vetlog_buddy.users.repository import UserRepository
from vetlog_buddy.users.services import UserService
from vetlog_buddy.pets.repository import PetRepository
from vetlog_buddy.pets.services import PetService
from vetlog_buddy.vaccinations.repository import VaccinationRepository
from vetlog_buddy.vaccinations.services import VaccinationService

from . import __project__, __version__


logger = Logger("Main")
EXCLUDED_STATUSES = frozenset({"INACTIVE", "DECEASED"})


def remove_invalid_users():
    """Remove invalid users"""
    with get_session() as session:
        repo = UserRepository(session)
        service = UserService(repo)
        service.remove_invalid()


def list_suspicious_users():
    """List suspicious users"""
    with get_session() as session:
        repo = UserRepository(session)
        service = UserService(repo)
        service.list_suspicious()


def vaccines(id: int | None = None):
    with get_session() as session:
        pet_repo = PetRepository(session)
        vacc_repo = VaccinationRepository(session)
        vacc_service = VaccinationService(vacc_repo, pet_repo)
        if id is None:
            logger.info("No pet ID provided, skipping vaccination creation")
            return
        pet = pet_repo.find_by_id(id)
        if not pet:
            logger.info("No pet found with ID: %d", id)
            return
        vacc_service.create_vaccination(pet)


def dewormings():
    with get_session() as session:
        pet_repo = PetRepository(session)
        vacc_repo = VaccinationRepository(session)
        vacc_service = VaccinationService(vacc_repo, pet_repo)
        pet_service = PetService(pet_repo, vacc_service)
        pending_dewormings = vacc_service.get_pending_dewormings(12)
        required_dewormings = list({d.pet_id: d for d in pending_dewormings}.values())
        required_pet_ids = {d.pet_id for d in required_dewormings}
        possible_dewormings = vacc_service.get_pending_dewormings(6)
        for deworming in possible_dewormings:
            if deworming.pet_id not in required_pet_ids:
                pet = pet_repo.find_by_id(deworming.pet_id)
                if pet and pet.going_out_often:
                    required_dewormings.append(deworming)
                    required_pet_ids.add(deworming.pet_id)

        if not required_dewormings:
            logger.info("No pending dewormings found")
            return
        for deworming in required_dewormings:
            pet = pet_service.get_by_id(deworming.pet_id)
            if pet is None or pet.status in EXCLUDED_STATUSES:
                logger.info(
                    f"Pet {pet.name} (ID: {pet.id}) is not eligible for deworming"
                )
                continue
            vacc_service.create_deworming(pet)
            logger.info(f"Pet {pet.name} (ID: {pet.id}) needs deworming")


def groomings():
    with get_session() as session:
        pet_repo = PetRepository(session)
        vacc_repo = VaccinationRepository(session)
        vacc_service = VaccinationService(vacc_repo, pet_repo)
        vacc_service.create_grooming()


def vaccinations_cli():
    """CLI entry point for create vaccinations"""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--id",
        type=int,
        required=True,
        help="Pet ID to create vaccination records for",
    )
    args = parser.parse_args()
    vaccines(id=args.id)


def generate_stats(year: int, vaccine: str):
    """Generate monthly vaccination stats"""
    with get_session() as session:
        vacc_repo = VaccinationRepository(session)
        vacc_service = VaccinationService(vacc_repo)
        stats_service = StatsService()
        stats = vacc_service.get_vaccines_by_month(year, vaccine)
        stats_service.create_vaccines_report(vaccine, stats.items())
        for month, count in stats.items():
            logger.info("Month %s: %d %s vaccines applied", month, count, vaccine)
        return stats


def generate_stock():
    """Generate stock report"""
    stats_service = StatsService()
    stock = stats_service.create_stock_report()
    logger.info("Stock report generated successfully with %d entries", len(stock))
    return stock


def stats_cli():
    """CLI entry point for generating vaccination stats"""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--year",
        type=int,
        required=True,
        help="Year to generate vaccination stats for",
    )
    parser.add_argument(
        "--vaccine",
        type=str,
        required=True,
        help="Vaccine type to generate stats for (e.g., 'Rabies')",
    )
    args = parser.parse_args()
    generate_stats(year=args.year, vaccine=args.vaccine)


def version_check():
    """Print version info"""
    print(f"{__project__} version {__version__}")
