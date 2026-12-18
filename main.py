from collections import Counter


def factorial(n):
    if n < 0:
        raise ValueError('Enter a non-negative number')
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n):
    return n > 1 and all(n % i for i in range(2, int(n ** 0.5) + 1))


def fibonacci(n):
    if n < 0:
        raise ValueError('Enter a non-negative count')
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


def palindrome(text):
    clean = ''.join(c.lower() for c in text if c.isalnum())
    return clean == clean[::-1]


def word_counts(text):
    return dict(Counter(text.lower().split()))


def binary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def gcd(a, b):
    return abs(a) if b == 0 else gcd(b, a % b)


if __name__ == '__main__':
    print('5! =', factorial(5))
    print('Primes:', [n for n in range(30) if is_prime(n)])
    print('Fibonacci:', fibonacci(10))
    print('Palindrome:', palindrome('Never odd or even'))
    print('Word counts:', word_counts('hello world hello'))
    print('Binary search:', binary_search([1, 4, 7, 9], 7))
    print('GCD:', gcd(24, 36))
