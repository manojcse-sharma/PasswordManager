import unittest

class BasePasswordManager:
    def __init__(self):
        self.old_passwords = []

    def get_password(self):
        if not self.old_passwords:
            print('[DEBUG] get_password: no password set')
            return None
        current = self.old_passwords[-1]
        print(f'[DEBUG] get_password: current password = {current}')
        return current

    def is_correct(self, password):
        current = self.get_password()
        result = password == current
        print(f'[DEBUG] is_correct: comparing {password} to current password -> {result}')
        return result


class PasswordManager(BasePasswordManager):
    HIGHEST_LEVEL = 2

    def __init__(self):
        super().__init__()

    def set_password(self, password):
        print(f'[DEBUG] set_password: attempt to set password = {password}')
        if not isinstance(password, str):
            print('[DEBUG] set_password: failed because password is not a string')
            return False

        if len(password) < 6:
            print('[DEBUG] set_password: failed because password length < 6')
            return False

        current_password = self.get_password()
        new_level = self.get_level(password)
        print(f'[DEBUG] set_password: new password level = {new_level}')

        if current_password is None:
            self.old_passwords.append(password)
            print('[DEBUG] set_password: first password set successfully')
            return True

        current_level = self.get_level(current_password)
        print(f'[DEBUG] set_password: current password level = {current_level}')

        if current_level == self.HIGHEST_LEVEL:
            if new_level == self.HIGHEST_LEVEL:
                self.old_passwords.append(password)
                print('[DEBUG] set_password: replaced highest-level password with another highest-level password')
                return True
            print('[DEBUG] set_password: failed because current password is highest level and new one is not')
            return False

        if new_level > current_level:
            self.old_passwords.append(password)
            print('[DEBUG] set_password: password upgraded successfully')
            return True

        print('[DEBUG] set_password: failed because new level is not greater than current level')
        return False

    def get_level(self, password=None):
        if password is None:
            password = self.get_password()
        if password is None:
            print('[DEBUG] get_level: no password available to evaluate')
            return None
        level = self._security_level(password)
        print(f'[DEBUG] get_level: password = {password}, level = {level}')
        return level

    def _security_level(self, password):
        has_alpha = any(char.isalpha() for char in password)
        has_digit = any(char.isdigit() for char in password)
        has_special = any(not char.isalnum() for char in password)

        if has_special and has_alpha and has_digit:
            return 2
        if has_alpha and has_digit and not has_special:
            return 1
        return 0


class TestPasswordManager(unittest.TestCase):
    def setUp(self):
        self.manager = PasswordManager()

    def test_initial_password_none(self):
        self.assertIsNone(self.manager.get_password())
        self.assertIsNone(self.manager.get_level())

    def test_first_password_sets_any_valid_password(self):
        self.assertTrue(self.manager.set_password('abc123'))
        self.assertEqual(self.manager.get_password(), 'abc123')
        self.assertEqual(self.manager.get_level(), 1)

    def test_password_change_requires_higher_security(self):
        self.manager.set_password('abc123')
        self.assertFalse(self.manager.set_password('abcdef'))
        self.assertTrue(self.manager.set_password('abc123!'))

    def test_level_two_requires_level_two_after_max(self):
        self.manager.set_password('abc123!')
        self.assertFalse(self.manager.set_password('abc4567'))
        self.assertTrue(self.manager.set_password('A1$bcd'))
        self.assertEqual(self.manager.get_level(), 2)

    def test_old_passwords_history(self):
        self.manager.set_password('abc123')
        self.manager.set_password('abc123!')
        self.manager.set_password('A1$bcd')
        self.assertEqual(self.manager.old_passwords, ['abc123', 'abc123!', 'A1$bcd'])

    def test_is_correct(self):
        self.manager.set_password('abc123')
        self.assertTrue(self.manager.is_correct('abc123'))
        self.assertFalse(self.manager.is_correct('wrong'))


if __name__ == '__main__':
    unittest.main()
