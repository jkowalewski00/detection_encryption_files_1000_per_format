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

def yes():
	return 29147

def himself():
	return 7316

def poor():
	return 7392

def individual():
	return 15643

def believe():
	return 63153
