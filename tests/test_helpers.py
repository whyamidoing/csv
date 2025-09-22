import pytest
import csv
from src.helpers import csv_data_collection


class TestCsvDataCollection:
    data = {
        'empty': [],
        'title': [['student_name','subject','teacher_name','date','grade']],
        'full1': [['student_name','subject','teacher_name','date','grade'],
                  ['Семенова Елена', 'Английский язык', 'Ковалева Анна', '2023-10-10', '5'],
                  ['Титов Владислав', 'География', 'Орлов Сергей', '2023-10-12', '4'],
                  ['Титов Владислав', 'Алгебра', 'Орлов Сергей', '2023-10-12', '3'],
                  ['Максимов Кирилл', 'География', 'Орлов Сергей', '2023-10-25', '3'],
                  ['Савельева Анастасия', 'Физика', 'Сидоров Иван', '2023-11-01', '4'],
                  ],
        'full2': [['student_name','subject','teacher_name','date','grade'],
                  ['Егоров Кирилл', 'География', 'Орлов Сергей', '2023-10-25', '5'],
                  ['Сальникова Анастасия', 'Физика', 'Сидоров Иван', '2023-11-01', '3']
                  ]
    }
    cases = [(data['empty'], data['empty'], data['empty']),
             (data['empty'], data['full1'], data['full1']),
             (data['title'], data['full1'], data['title']+data['full1'][1:]),
             (data['full1'], data['full2'], data['full1']+data['full2'][1:]),
             ]

    def test_csv_data_collection_exception(self):
        with pytest.raises(SystemExit):
            csv_data_collection(['test'])


    @pytest.mark.parametrize(
        'file_type1, file_type2, result',
        cases
    )
    def test_csv_data_collection(self, tmp_path, file_type1, file_type2, result):
        file1 = tmp_path / 'test1.csv'
        with open(file1, 'w', encoding='UTF-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(file_type1)

        file2 = tmp_path / 'test2.csv'
        with open(file2, 'w', encoding='UTF-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(file_type2)

        assert csv_data_collection([file1, file2]) == result


