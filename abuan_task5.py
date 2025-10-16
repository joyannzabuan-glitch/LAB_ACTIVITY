# 1. Set the correct username, password, and 2FA status
correct_username = "Joyann"
correct_password = "success"
is_2fa_enabled = True  # This user account has 2FA enabled in the system
correct_2fa_code = "123456"

# 2. Prompt the user to enter their credentials and 2FA code
input_username = input("Enter username: ")
input_password = input("Enter password: ")

# Since is_2fa_enabled is set to True, we always prompt for the 2FA code.
# The previous example output also shows prompting for 2FA status,
# but the current problem statement simplified by explicitly setting is_2fa_enabled to True.
# To match the example output's structure, we'll still ask "Is 2FA enabled?"
# but effectively ignore the user's 'y'/'n' and always expect a code.
# For a more direct interpretation of "is_2fa_enabled = True", we would only ask for the code.
# Let's align with the example output's prompt structure while adhering to the rule that
# is_2fa_enabled is True for this account.

# To strictly imitate the example output's prompt for "Is 2FA enabled? (y/n):"
# we'll include it, but the internal logic will assume 2FA is required due to `is_2fa_enabled = True`.
_ = input("Is 2FA enabled? (y/n): ") # This input is consumed but not used in the logic due to `is_2fa_enabled = True`

input_2fa_code = input("Enter 2FA code: ")


# 4. The login is successful only if all conditions are met
#    - Username is correct
#    - Password is correct
#    - 2FA is enabled (which it is, by `is_2fa_enabled = True`) AND the entered 2FA code is correct.
#    The condition "Either the user does not have 2FA enabled" becomes `False` because `is_2fa_enabled` is `True`.
#    So, the 2FA part simplifies to "the entered 2FA code is correct".

if (input_username == correct_username and
    input_password == correct_password and
    input_2fa_code == correct_2fa_code):
    print("Login successful!")
else:
    print("Login failed!")
