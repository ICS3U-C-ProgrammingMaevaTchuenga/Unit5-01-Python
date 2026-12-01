#!/usr/bin/env python3
# Created By: Maeva Tchuenga
# Date: 11, 24 2026
# This program is to convert temperature from Celsius to Fahrenheit.


def main():
    # process the numbers in a loop.
    try:
        user_temp_c = float(input("Enter the temperature in Celsius: "))
        fahrenheit = (user_temp_c * 9 / 5) + 32
        print(f"The temperature in Fahrenheit is: {fahrenheit:.2f}°F")
    except ValueError:
        print("Sorry! user_temp_c is not a valid number.")


if __name__ == "__main__":
    main()
