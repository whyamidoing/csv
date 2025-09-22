from tabulate import tabulate

from helpers import csv_data_collection, create_report_factory_and_registrate_reports
from models import Table, StudentsAvgReport
from parser import parser

allowed_reports = (('student-performance', StudentsAvgReport),)


def main():
    args = parser.parse_args()
    table = Table(csv_data_collection(paths=args.files))
    factory = create_report_factory_and_registrate_reports(allowed_reports)
    titles, result = factory.get_report(report_tag=args.report).generate_report(table=table)
    print(tabulate(result, headers=titles, tablefmt='pretty'))

if __name__ == '__main__':
    main()

