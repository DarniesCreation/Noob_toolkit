#include <iostream>

struct Player {
	int health;
	int damage;
};

void heal(Player& p, int amount) {
	int a = p.health + amount;
	if(a>100){
		std::cout << "Max amount of heal is 100";
		p.health = 100;
	}else{
		p.health += amount;
		std::cout << "Now you have " << p.health << " hp";
	}
}

int main(){

	int amount = 0;
	std::cout << "Enter amount of health you wanna add: ";
	std::cin >> amount;

	if(amount<0){
		std::cout << "you can hurt your character using heal lol";
	}else{
		Player p1 = {20, 12};

		heal(p1, amount);
	}
}
