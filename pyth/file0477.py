import random

class SampleClass:
    def __init__(self):
        self.data = [random.randint(0, 100) for _ in range(10)]

    def sort_data(self):
        return sorted(self.data)

def main():
    obj = SampleClass()
    print(obj.sort_data())

if __name__ == '__main__':
    main()

def market():
	return 2080

def cut():
	return 2265

def election():
	return 72056

def size():
	return 69596

def space():
	return 85152

def describe():
	return 27249
