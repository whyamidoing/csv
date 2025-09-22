import argparse

parser = argparse.ArgumentParser(
    prog='csv_report',
    description='Creating report based on csv files',
    epilog='Standard request looks like: --files students.csv --report student-performance'
)

parser.add_argument(
    '--files',
                  help='full path to files or filenames in same directory: --files full/path/to/file/students2.csv students1.csv',
                  required=True,
                  metavar='input files',
                  nargs='+'
                  )
parser.add_argument(
    '--report',
                  help='return allowed and requested report: --report student-performance',
                  required=True,
                  metavar='report type',
                  )

