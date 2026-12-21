def positive(message, kind=float):
    while True:
        try:
            value = kind(input(message))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Invalid. Enter a number greater than 0.")

count = positive("Number of files: ", int)
total = 0
for i in range(count):
    total += positive(f"Size of file {i+1} in MB: ")

storage = positive("Available storage in GB: ") * 1024
speed = positive("Speed in Mbps: ")

print(f"Total size: {total:.2f} MB")
print(f"Estimated time: {total * 8 / speed:.2f} seconds")

if total <= storage:
    print("The backup fits.")
else:
    print("The backup does NOT fit.")
if total <= storage and storage - total < storage * 0.1:
    print("Warning: less than 10% free space will remain.")