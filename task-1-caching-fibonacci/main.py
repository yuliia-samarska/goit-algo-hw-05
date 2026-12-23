def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n <= 0:
            return 0

        if n == 1:
            return 1

        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        return cache[n]

    return fibonacci

fib = caching_fibonacci()

assert fib(0) == 0
assert fib(1) == 1
assert fib(10) == 55
assert fib(15) == 610

print("Усі перевірки пройдено!")