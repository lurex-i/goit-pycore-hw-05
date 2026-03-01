from typing import Callable
from decimal import Decimal
import re

def generator_numbers(text:str):
    # find all numbers with floating point and without it
    for block in re.finditer(r"(\d+(\.\d+)?)", text):
        yield block.group()


def sum_profit(text:str, func:Callable):
    # use Decimal for correct floating operations and accurate result
    sum = Decimal()
    for text_val in func(text):
        sum += Decimal(text_val)
    return sum


def main():
    text = "Загальний дохід працівника складається з декількох частин: "\
        "1000.01 як основний дохід, доповнений додатковими надходженнями "\
            "27.45 і 324.00 доларів."
    empty_text = "Загальний дохід працівника складається з декількох частин: "

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")

    # check result for text without numbers
    print(sum_profit(empty_text, generator_numbers))


if __name__ == "__main__":
    main()
