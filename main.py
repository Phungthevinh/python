import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "--target",
    default="example.com",
    help="Tên miền cần kiểm tra"
)

args = parser.parse_args()

print(args.target)