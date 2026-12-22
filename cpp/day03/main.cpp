#include <iostream>

int main() {
	int a = 10;
	int& b = a;
	
	std::cout << "a: " << a << '\n';
	std::cout << "b: " << b << '\n';

	std::cout << "Adress a: " << &a << '\n';
	std::cout << "Adress b: " << &b << '\n';

	b = 100;

	std::cout << "New a: " << a << '\n';

	return 0; 

	
	
}
