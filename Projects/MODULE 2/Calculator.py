import ArrayStack


class Calculator:
    def __init__(self):
        self.dict = None

    def balanced_parens(self, s: str) -> bool:
        """
        This function checks if the string s contains balanced parentheses
        :param s: str type; the string to be checked
        :return: bool type; True if the string s contains balanced parentheses
        """

        stack = []
        mapping = {")": "(", "}": "{", "]": "["}

        for character in s:
            if character in mapping.values():
                stack.append(character)
            elif character in mapping.keys():
                if not stack or stack.pop() != mapping[character]:
                    return False

        return not stack