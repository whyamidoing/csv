import pytest
from src.models import Table, ReportFactory, StudentsAvgReport

TITLE = ['student_name','subject','teacher_name','date','grade']
DATA = [
    ['Семенова Елена','Английский язык','Ковалева Анна','2023-10-10','5'],
    ['Титов Владислав','География','Орлов Сергей','2023-10-12','4'],
    ['Титов Владислав','Алгебра','Орлов Сергей','2023-10-12','3'],
    ['Максимов Кирилл','География','Орлов Сергей','2023-10-25','3'],
    ['Савельева Анастасия','Физика','Сидоров Иван','2023-11-01','4']
]
FULL_TABLE = [TITLE] + DATA

class TestTable:
    @pytest.mark.parametrize(
        "lst, result",
        [
            ([], []),
            ([TITLE], TITLE),
            (FULL_TABLE, TITLE),
        ]
    )
    def test_titles(self, lst, result):
        table = Table(lst)
        assert table.get_titles == result


    @pytest.mark.parametrize(
        "lst, result",
        [
            ([], []),
            ([TITLE], []),
            (FULL_TABLE, DATA),
        ]
    )
    def test_data(self, lst, result):
        table = Table(lst)
        assert table.get_data == result


class TestReportFactory:
    def test_register_report(self):
        factory = ReportFactory()
        factory.register_report('student-performance', StudentsAvgReport)
        assert factory.reports == {'student-performance': StudentsAvgReport}

    def test_get_report(self):
        factory = ReportFactory()
        factory.register_report('student-performance', StudentsAvgReport)
        assert isinstance(factory.get_report('student-performance'), StudentsAvgReport)

    def test_get_report_exception(self):
        factory = ReportFactory()
        with pytest.raises(SystemExit):
            factory.get_report('test')

class TestStudentsAvgReport:
    title = ['student_name', 'grade']
    table1, result1 = Table([]), (title, [])
    table2 = Table(FULL_TABLE)
    result2 = (title,
               [
                   ('Семенова Елена', 5.0),
                   ('Савельева Анастасия', 4.0),
                   ('Титов Владислав', 3.5),
                   ('Максимов Кирилл', 3.0)
               ]
            )
    @pytest.mark.parametrize(
         'table, result',
        [
            (table1, result1),
            (table2, result2)
        ]
    )
    def test_generate_report(self, table, result):
        report = StudentsAvgReport()
        assert report.generate_report(table) == result