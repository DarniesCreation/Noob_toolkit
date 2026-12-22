#include <iostream>
#include <fstream>
#include <iomanip>
#include <vector>
#include <string>

int main(){

	std::string file_name;
	std::cout << "Enter file name: ";
	std::getline(std::cin,file_name);
	
	std::ifstream file(file_name, std::ios::binary);
	char byte;
	int counter = 0;
	int offset = 0;
	std::vector<unsigned char> bytes;
	
	if(!file.is_open()){
		std::cout << "\nCannot open file~!~!~!\n";
		
	}else{
		while(file.get(byte)){
			bytes.push_back(static_cast<unsigned char>(byte));
			
			if(counter == 0){
				std::cout << std::setfill('0') << std::setw(8)
						  << std::hex << offset << ' ';
			}
			
			std::cout << std::setfill('0') << std::setw(2)
					  << std::uppercase << std::hex << int(static_cast<unsigned char>(byte)) << ' ';
								  
			counter++;
			offset++;

			
			
			if(counter > 7) {
			
				std::cout << ' ';
				for(unsigned char i : bytes) {
					if(i < 32 || i > 126){
						std::cout << '.';
					}else{
						std::cout << i;
					}
				}
				
				bytes.clear();
			
				std::cout << '\n';
				counter = 0;

				}
			}

		for (int i = 0; i < (8 - bytes.size()) * 3 + 1; i++){
			std::cout << ' '; 
		}

		if(!bytes.empty()){
			for(unsigned char i : bytes) {
				if(i < 32 || i > 126){
					std::cout << '.';
				}else{
					std::cout << i;
				}
			}
			
		std::cout << '\n';
		
		}	
	}
}
