import csv
import sys

from models import Report, ReportFactory


def csv_data_collection(paths:list) -> list | None:
    data = []
    title_added = False
    for path in paths:
        try:
            with open(path, newline='', encoding='UTF-8') as csvfile:
                reader = csv.reader(csvfile, delimiter=',')
                rows = list(reader)
                if not rows:
                    continue
                if not title_added:
                    data.extend(rows)
                    title_added = True
                else:
                    data.extend(rows[1:])
        except FileNotFoundError:
            sys.exit(f'FileNotFoundError: Incorrect filepath {path}')
    return data



def create_report_factory_and_registrate_reports(allowed_reports: tuple[tuple[str, type(Report)]]) -> ReportFactory:
    report_factory = ReportFactory()
    for el in allowed_reports:
        report_factory.register_report(*el)
    return report_factory
