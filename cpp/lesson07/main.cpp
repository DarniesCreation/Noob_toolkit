#include <iostream>

int main() {
    const unsigned int READ = 1;  //001
    const unsigned int WRITE = 2; //010
    const unsigned int EXEC = 4;  //100

    unsigned int permissions = 0;

    permissions = READ | WRITE; 
	permissions |= EXEC;

    permissions &= ~WRITE;
}
