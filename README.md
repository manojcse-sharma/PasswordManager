# Password Manager

## Objective

Develop a custom password manager using Python.

## Domain

Security

## Description

Zara is developing a new version of a password manager. Earlier, she was using some third-party password manager but she figured out that it could not keep track of all the passwords which had been set for the respective account. As she is very concerned about security, she decided to develop her own version of the password manager.

## Design

### `BasePasswordManager`
- `old_passwords`: a list holding all the user's past passwords.
- `get_password()`: returns the current password as a string.
- `is_correct(password)`: returns `True` if the input string matches the current password; otherwise `False`.

### `PasswordManager` (inherits from `BasePasswordManager`)
- `set_password(password)`: sets a new password only if:
  - the password length is at least 6 characters,
  - the security level of the new password is greater than the current one.
  - if the current password is already at the highest security level, the new password must also be at the highest level.
- `get_level(password=None)`: returns the security level of the current password, or of a provided password string.

## Security Levels
- `0` - password consists of alphabets or numbers only.
- `1` - alphanumeric password.
- `2` - alphanumeric password with special characters.

## Files
- `PasswordManager.py`: contains the password manager implementation and built-in tests.
