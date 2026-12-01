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

    def take_damage(self, taking_dmg):
        new_hp = self.__hp - taking_dmg
        self.set_hp(new_hp)
        print(f"{self.__name} получает урон: {taking_dmg}. HP стало {self.__hp}")

    def attack_hunter(self, enemy):
        new_hunter_hp = enemy.get_hp() - self.__dmg
        enemy.set_hp(new_hunter_hp)
        if enemy.get_hp() <= 0:
            print(f"{enemy.get_name()} повержен.")
        else:
            print(f"{enemy.get_name()} получает урон {self.__dmg}.\nHP охотника теперь {enemy.get_hp()}")
        

class Zombie(Monster):
    def __init__(self, name="Зомби", hp=120, dmg=10):
        super().__init__(name, hp, dmg)

class Vampire(Monster):
    def __init__(self, name="Вампир", hp=80, dmg=15):
        super().__init__(name, hp, dmg)

class Ghost(Monster):
    def __init__(self, name="Призрак", hp=60, dmg=20):
        super().__init__(name, hp, dmg)

class Werewolf(Monster):
    def __init__(self, name="Оборотень", hp=100, dmg=25):
        super().__init__(name, hp, dmg)

class Hunter:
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


m = Monster("Zombie", 100, 10)
h = Hunter("Ohotnik", 100, 10)
m.attack_hunter(h)
