#include <iostream>

struct Player{
	int health;
	int damage;
	int armor;
};

void takeDamage(Player& p1, Player& p2){

	Player* ptr1 = &p1;
	Player* ptr2 = &p2;
	int& h1 = p1.health;
	int d = p1.damage;
	int& a = p2.armor;
	int& h2 = p2.health;

	if(ptr1 == ptr2){
		std::cout << "Мы осуждаем self harm\n";
		return;
	}

	//Checking attacker health
	if(h1 <= 0){
		std::cout << "You are дед how ты блять пытаешся do attack" << "\n";
		return;
	}
			//Checking enemy
			if(h2 <= 0){
				std::cout << "Do you садист or че метрвого attack \n";
				return;
			}
				//Damage system
			if(d < a){
				a -= d;
		
				std::cout << "Armor: " << a << "\n";
			}else{
				d -= a;
				a = 0;
				h2 -= d;

				//Dead enemy checker
				if(h2<= 0){
					h2 = 0;
					std::cout << "Dead ;(" << "\n";
				}
	
				std::cout << "Health: " << h2 << "\n";
	}
}	

int main(){

	Player hero = {40, 10, 10};
	Player enemy = {80, 20, 50};

	while(hero.health > 0 && enemy.health > 0){
		takeDamage(hero, enemy);
		if(enemy.health <= 0){
			break;
		}	
		takeDamage(enemy, hero);	
	}

	if(enemy.health <= 0){
		std::cout << "You win\n";
	}else{
		std::cout << "You lose\n";
	}

}
