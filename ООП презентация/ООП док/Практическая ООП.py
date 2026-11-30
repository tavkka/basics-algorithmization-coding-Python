class Monster:
    def __init__(self, name, hp, dmg):
        self.__name = name
        self.__hp = hp
        self.__dmg = dmg

    def get_name(self):
        return self.__name
    
    def get_hp(self):
        return self.__hp

    def get_dmg(self):
        return self.__dmg

    def set_hp(self, value):
        if value < 0:
            self.__hp = 0
        else:
            self.__hp = value

    def is_alive(self):
        return self.__hp > 0

    def show_status(self):
        print(f"Монстр: {self.__name}\nHP: {self.__hp}")

    def take_damage(self, damage):
        new_hp -= self.__hp - damage
        self.set_hp(new_hp)
        print(f"{self.__name} получает урон: {damage}. HP: {self.__hp}")

    def attack_hunter(self, hunter):
        print(f"{self.__name} атакует {hunter.get_name()} на {self.__dmg} урона.")
        hunter.set_hp(hunter.get_hp() - self.__dmg)

class Zombie(Monster):
    def __init__(name, hp, dmg):
        super().__init__(name, hp=120, dmg=10)