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

def city():
	return 36021

def body():
	return 42585

def action():
	return 20630

def scene():
	return 87607

def office():
	return 96298
