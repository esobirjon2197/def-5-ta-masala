# 1-m
def index(i):
    natija = i
    return natija

x = index([1, 2, 3, 4, 5])
print(index(x[2]))


# 2-m
def bosh_harf(i):
    natija = i
    return natija

x = bosh_harf("salom dunyo")
print(x.upper())


# 3-m
def kvadrat(i):
    natija = i ** i
    return natija

x = kvadrat(2)
print(x)


# 4-m
import random

def tasodifiy_element(royxat):
    return random.choice(royxat)

sonlar = [10, 20, 30, 40, 50]
print(tasodifiy_element(sonlar))


# 5-m
def teskari(i):
    natija = i[::-1]
    return natija

x = teskari("Salom dunyo")
print(x)


