#include <iostream>
#include <string>

int main(){

	std::cout << "==== BYTE INSPECTOR ====\n\n";
	std::cout << "Enter value (0-255): ";
	
	int n;
	std::cin >> n;
		
	while(true){

		int ones = 0;
		int zeros = 0;
		std::string binary = "";
		
		if(std::cin.fail()){
		
			std::cout << "Something wronge change your number";
			std::cin.clear();
			std::cin.ignore(10000, '\n');
			std::cout << "Enter new value: ";
			std::cin >> n;
			continue;
		}
			
		if(n <= 255 && n >= 0){
			unsigned char a = n;
					
			for(int i = 7; i >= 0; i--){

				if(a & (1u << i)){
					ones += 1;
					binary += '1';
					
					}else{

						zeros += 1;
						binary += '0';
						
					}	
			}

	//=================ВЫВОД\OUTPUT======================

			std::cout << "\nBinary: " << binary << '\n';
			std::cout << "Hex: " << std::uppercase << std::hex << n << '\n';
			std::cout << "Deciminal: " << std::dec << n << '\n';
			std::cout << "Ones: " << ones << '\n';
			std::cout << "Zeros: " << zeros << '\n';

			std::cout << "\n==== OPERATIONS ====\n\n";
			
			std::cout << "1. Set bit" << '\n';
			std::cout << "2. Clear bit" << '\n';
			std::cout << "3. Togle bit" << '\n';
			std::cout << "4. Enter new value" << '\n';
			std::cout << "5. Exit" << '\n';

	//============Operations===============
			int operation_number = 0;
			int bit_number = 0 ;

			while(true){
				std::cout << "Choose operation: ";
				std::cin >> operation_number;

				if(std::cin.fail()){
					std::cout << "Something wronge change your number\n";
					std::cin.clear();
					std::cin.ignore(10000, '\n');
					continue;
				}

				if (operation_number <= 0 || operation_number > 5 ){
					std::cout << "You can only choose between 1 -> 5\n";
					continue;
				}
				break;
			}

			

			if (operation_number == 1){
				while(true){
					std::cout << "Enter bit number: ";
					std::cin >> bit_number;
				
					if(std::cin.fail()){
						std::cout << "Something wronge change your number\n";
						std::cin.clear();
						std::cin.ignore(10000, '\n');
						continue;
					}
				
				if(bit_number < 8 && bit_number >= 0){
					n |= (1u << bit_number);
					break;
					
				}else{
					std::cout << "\nWrong bit!!!\n";
					continue;
				}
				}
			}
			if (operation_number == 2){
				while(true){
					std::cout << "Enter bit number: ";
					std::cin >> bit_number;
				
					if(std::cin.fail()){
						std::cout << "Something wronge change your number\n";
						std::cin.clear();
						std::cin.ignore(10000, '\n');
						continue;
					}
				
				if(bit_number < 8 && bit_number >= 0){
					n &= ~(1u << bit_number);
					break;
					
				}else{
					std::cout << "\nWrong bit!!!\n";
					continue;
				}
				}
			}

			if (operation_number == 3){
				while(true){
					std::cout << "Enter bit number: ";
					std::cin >> bit_number;
				
					if(std::cin.fail()){
						std::cout << "Something wronge change your number\n";
						std::cin.clear();
						std::cin.ignore(10000, '\n');
						continue;
					}
				
				if(bit_number < 8 && bit_number >= 0){
					n ^= (1u << bit_number); 
					break;
					
				}else{
					std::cout << "\nWrong bit!!!\n";
					continue;
				}
				}
			}

			if (operation_number == 4){
				while(true){
				std::cout << "Enter new value: ";
				int new_value = 0;
				std::cin >> new_value;

				if(std::cin.fail()){
					std::cout << "Something wronge change your number\n";
					std::cin.clear();
					std::cin.ignore(10000, '\n');
					continue;
				}
				
				if(new_value < 256 && new_value >= 0){
					n = new_value;
					std::cout << "New value: " << n << "\n";
					break;
					
				}else{
					std::cout << "\nWrong number blyat\n";
				}
				}
			}

			if (operation_number == 5) {
				std::cout << "\nGoodbye!\n";
				break;
			}
				
		}else{
			std::cout << "Your value out of range, enter new: ";
			std::cin >> n;
			
		}	
	}
}
