FIRST_BAD = 4   # the tests change this


def is_bad_version(version):
    # Given: True if this version is bad.
    return version >= FIRST_BAD


def first_bad_version(n):
    left = 1
    right = n

    while left < right:
        mid = left + (right - left) // 2

        if is_bad_version(mid):
            # mid is bad, so the first bad version is mid or earlier
            right = mid
        else:
            # mid is good, so the first bad version must be after mid
            left = mid + 1

    # When left == right, we have narrowed it down to the first bad version
    return left


print(first_bad_version(5))
