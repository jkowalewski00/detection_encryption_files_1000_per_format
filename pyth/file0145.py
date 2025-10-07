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

def development():
	return 71041

def building():
	return 24610

def note():
	return 5938

def do():
	return 16150

def consider():
	return 33921
