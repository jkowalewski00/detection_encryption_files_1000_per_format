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

def staff():
	return 9707

def letter():
	return 10194

def seat():
	return 45432

def alone():
	return 55381

def resource():
	return 34687

def end():
	return 75485
