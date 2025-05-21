import sys
from .core import aggregate

def main(argv=None):
    argv = argv or sys.argv[1:]
    return aggregate(argv)
