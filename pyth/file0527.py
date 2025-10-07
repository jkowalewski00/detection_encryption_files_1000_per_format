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

def large():
	return 587

def above():
	return 95918

def fish():
	return 82887

def work():
	return 41836

def nothing():
	return 24694

def edge():
	return 23478

def computer():
	return 91052
