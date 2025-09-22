import sys
from abc import ABC, abstractmethod


class Table:
    def __init__(self, data:list):
        self.data = data


    @property
    def get_titles(self) -> list:
        return self.data[0] if self.data else []

    @property
    def get_data(self) -> list:
        return self.data[1:]

class ReportFactory:
    def __init__(self):
        self.reports = {}

    def register_report(self, report_tag:str, report_class:type['Report']):
        self.reports[report_tag] = report_class

    def get_report(self, report_tag:str):
        if report_class:= self.reports.get(report_tag):
            return report_class()
        sys.exit(f'ValueError: Method "{report_tag}" not allowed')


class Report(ABC):
    @abstractmethod
    def generate_report(self, data:Table) -> tuple[list, list]:
        ...


class StudentsAvgReport(Report):

    def generate_report(self, table:Table) -> tuple[list[str], list]:
        students_grade = {}
        titles = ['student_name', 'grade']
        for raw_row in table.get_data:
            student = raw_row[0] # ФИО
            grade = int(raw_row[4])
            if not students_grade.get(student):
                students_grade[student] = list()
            students_grade[student].append(grade)

        students_avg = {}
        for student, grades in students_grade.items():
            avg = sum(grades) / len(grades)
            students_avg[student] = avg
        report_result = sorted([(student, avg) for student, avg in students_avg.items()], key=lambda x: x[1], reverse=True)
        return titles, report_result


