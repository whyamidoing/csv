import sys
import csv
import pytest

from src.main import main


class TestIntegration:
    def test_main(self, monkeypatch, tmp_path, capsys):

        file1 = tmp_path / 'test1.csv'
        with open(file1, 'w', encoding='UTF-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerows([['student_name','subject','teacher_name','date','grade'],
                  ['Семенова Елена', 'Английский язык', 'Ковалева Анна', '2023-10-10', '5'],
                ])

        file2 = tmp_path / 'test2.csv'
        with open(file2, 'w', encoding='UTF-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerows([['student_name', 'subject', 'teacher_name', 'date', 'grade'],
                              ['Титов Владислав', 'География', 'Орлов Сергей', '2023-10-12', '4'],
                              ['Титов Владислав', 'Алгебра', 'Орлов Сергей', '2023-10-12', '3'],
                              ])


        monkeypatch.setattr(
            sys, 'argv',[
                'main.py',
                '--files',
                str(file1),
                str(file2),
                '--report',
                'student-performance'
            ]
        )

        main()

        captured = capsys.readouterr().out
        assert 'student_name' in captured
        assert 'grade' in captured
        assert '3.5' in captured

    def test_main_exception(self, monkeypatch):
        monkeypatch.setattr(sys, 'argv', ['main.py'])
        with pytest.raises(SystemExit):
            main()