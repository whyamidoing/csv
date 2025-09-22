import pytest
from src.parser import parser



class TestParser:

    @pytest.mark.parametrize(
        'args',
        [
            ([]),
            (['--report', 'test']),
            (['--files', 'file1'])
        ]
    )
    def test_parser_required_args_exception(self, args):
        with pytest.raises(SystemExit):
            parser.parse_args(args=args)


    @pytest.mark.parametrize(
        'report, files, report_result, files_result',
        [
            ('test', ['file1', 'file2', 'file3'], 'test', ['file1', 'file2', 'file3']),
            ('test', ['file1'], 'test', ['file1']),
        ]
    )
    def test_parse(self, report, files, report_result, files_result):
        args = parser.parse_args(args=('--report', report, '--files', *files))
        assert args.report == report_result
        assert args.files== files_result

