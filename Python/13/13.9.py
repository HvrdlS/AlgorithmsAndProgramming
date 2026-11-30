def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    except TypeError:
        return None


class InvalidGradeError(ValueError):
    """A score outside the 0-100 range"""


def check_score(score):
    if not 0 <= score <= 100:
        raise InvalidGradeError(f"Score {score} is outside 0-100")
    return f"Score {score} is inside 0-100"


try:
    a, b = map(int, input("Enter two numbers: ").split())
    score = int(input("Enter the score: "))
    result = check_score(score)

except InvalidGradeError as e:
    print(f"Invalid grade: {e}")

except ValueError:
    print("Input must contain integers")

else: print(f"Safe divide: {safe_divide(a, b)}, score: {result}")