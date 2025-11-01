import time
import platform


def collatz_conjecture(n):
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence


def process_input(input_str):
    numbers = []
    parts = input_str.split(',')

    for part in parts:
        if '-' in part:
            start, end = map(int, part.split('-'))
            numbers.extend(range(start, end + 1))
        else:
            numbers.append(int(part))

    return numbers


# Main
if __name__ == "__main__":
    # Get user input
    try:
        input_numbers_str = input("Enter one or more positive integers (e.g., 22,23 or 1-100): ")
        input_numbers = process_input(input_numbers_str)

        # Record start time
        start_time = time.time()

        # Calculate and print the Collatz sequence for each input number
        for num in input_numbers:
            result_sequence = collatz_conjecture(num)
            print(f"Collatz sequence for {num}: {result_sequence}")

        # Record end time
        end_time = time.time()

        # Display performance and machine info
        elapsed_time = end_time - start_time
        machine_info = f"Machine Info: {platform.system()} {platform.version()} on {platform.machine()} ({platform.architecture()})"
        machine_info_detail = f"({platform.processor()}, {platform.node()})"
        machine_python_info = f"Python {platform.python_version()}"
        performance_info = f"Performance: Time taken - {elapsed_time:.16f} seconds"

        print("\n=== Summary ===")
        print(machine_info)
        print(machine_info_detail)
        print(machine_python_info)
        print(performance_info)

    except ValueError as e:
        print(f"Error: {e}")
