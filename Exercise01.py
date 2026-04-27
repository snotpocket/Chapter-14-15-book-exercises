class Time:
    def __init__(self, hour, minute, second):
        self.hour = hour
        self.minute = minute
        self.second = second
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day
def make_date(year, month, day):
    return Date(year, month, day)
def print_date(date):
    print(f"{date.year}-{date.month}-{date.day}")
def increment_date(date, year, month, day):
    date.year += year
    date.month += month
    date.day += day
    carry, date.day = divmod(date.day, 30)
    carry, date.month = divmod(date.month + carry, 12)
lunch = Time(11, 59, 59)
def print_time(time):
    print(f"{time.hour:02d}:{time.minute:02d}:{time.second:02d}")
def make_time(hour, minute, second):
    return Time(hour, minute, second)
def increment_time(time, hour, minute, second):
    time.hour += hour
    time.minute += minute
    time.second += second
    carry, time.second = divmod(time.second, 60)
    carry, time.minute = divmod(time.minute + carry, 60)
    carry, time.hour = divmod(time.hour + carry, 24)


def is_after(t1, t2):
    """Checks whether `t1` is after `t2`.

    >>> is_after(make_time(3, 2, 1), make_time(3, 2, 0))
    True
    >>> is_after(make_time(3, 2, 1), make_time(3, 2, 1))
    False
    >>> is_after(make_time(11, 12, 0), make_time(9, 40, 0))
    True
    """
    if t1.second > t2.second:
        return True
    if t1.minute > t2.minute:
        return True
    if t1.hour > t2.hour:
        return True
    return False

if __name__ == "__main__":
    print(is_after(make_time(12, 50, 1), make_time(9, 40, 0)))
    print_date(make_date(2000, 1, 1))
    set_date = make_date(2000, 1, 1)
    increment_date(set_date, 26, 3, 25)
    print_date(set_date)