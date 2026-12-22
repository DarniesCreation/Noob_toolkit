#include <iostream> 

int main() {

	int n = 0;
	std::cout << "Сколько чисел хотиет ввести:";
	std::cin >> n;

	if (n <= 0) {
		std::cout << "Давай иди туда откуда твоя жизнь началась";
	} else{
	
		int* arr = new int[n];
	
		for(int i = 0; i < n; i++){
			std::cout << "Введите число " << i+1 << " :";
			std::cin >> arr[i];
		}

		for(int i = 0; i < n; i++){
			std::cout << arr[i] << "\n";
		}

		float sum = 0;
		float mid = 0;
		
		for(int i = 0; i < n; i++){
			sum += arr[i];

			mid = sum / n;
		}

		std::cout << "Сумма всех элементов: " << sum << "\n";
		std::cout << "Среднее арифметическое: " << mid << "\n";

		
		int min = arr[0];

		for(int i = 1; i < n; i++);
			



		
  		delete[] arr;
		
		}
}
