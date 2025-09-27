def checks_valid_age_to_drive(age):
    if age < 0:
        print("You are not born yet!")
    elif age < 18:
        print("You are too young to drive.")
    elif age == 18:
        print("You just became eligible to drive!")
    else:
        print("You are old enough to drive.")


# Example usage:
checks_valid_age_to_drive(17)  # Output: You are too young to drive.
checks_valid_age_to_drive(18)  # Output: You just became eligible to drive!
checks_valid_age_to_drive(19)  # Output: You are old enough to drive.