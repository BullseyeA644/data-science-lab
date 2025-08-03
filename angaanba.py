from datetime import datetime
import csv

input1 = input("What is your name? ").strip().title()
print("Your name is", input1)

filename = f"{input1.replace(' ', '_')}_log.csv"
with open(filename, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Timestamp", "Time Delay (s)", "Number Entered"])

    input_count = 0
    prev_datetime = None

    while True:
        user_input = input("Enter a number between 0 and 9 (or type 'quit' to exit): ").strip().lower()

        if user_input == 'quit':
            print("Session ended. Your data has been saved to", filename)
            break

        try:
            input2 = float(user_input)
            input2_int = int(input2)

            if (input2 > 0 and input2 < 9) and (input2 == input2_int):
                current_datetime = datetime.now()
                timestamp = current_datetime.strftime("%Y-%m-%d %H:%M:%S")

                if input_count == 0:
                    time_delay = ""
                else:
                    time_delay = round((current_datetime - prev_datetime).total_seconds(), 3)

                writer.writerow([input1, timestamp, time_delay, input2_int])

                prev_datetime = current_datetime
                input_count += 1

            else:
                print("Invalid input. Number should be an integer between 1 and 8 (excluding 0 and 9).")

        except ValueError:
            print("Invalid input. Please enter a number or 'quit'.")

print("Goodbye!")
