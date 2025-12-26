import random
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

crit_udar = 4

class Unit:
    name = "Неизвестно"
    hp = 100
    damage = 10
    protection = 5
    evasion = 2

    @staticmethod
    def alive(unit):
        return unit.hp > 0

    @staticmethod
    def evasion_check(unit):
        return random.randint(1, 10) <= unit.evasion

    @staticmethod
    def attacked(attacker, defender):
        raise NotImplementedError

    @staticmethod
    def protect(defending, attacking):
        raise NotImplementedError


class Hero(Unit):
    pass


class Knight(Hero):
    name = "Рыцарь"
    hp = 100
    damage = 15
    protection = 4
    evasion = 2

    @staticmethod
    def attacked(attacker, defender):
        defender.hp -= attacker.damage
        return attacker.name + " бьёт мечом"

    @staticmethod
    def protect(defending, attacking):
        if Unit.evasion_check(defending):
            return defending.name + " уклоняется от удара"
        reduced_damage = max(0, attacking.damage - defending.protection)
        defending.hp -= reduced_damage
        return defending.name + " блокирует удар щитом"


class Mage(Hero):
    name = "Маг"
    hp = 120
    damage = 30
    protection = 8
    evasion = 4

    @staticmethod
    def attacked(attacker, defender):
        defender.hp -= attacker.damage + 10
        return attacker.name + " кастует заклинание"

    @staticmethod
    def protect(defending, attacking):
        if Unit.evasion_check(defending):
            return defending.name + " уклоняется от удара с помощью телепорта"
        reduced_damage = max(0, attacking.damage - defending.protection)
        defending.hp -= reduced_damage
        return defending.name + " блокирует удар защитным шаром"


class Fairy(Hero):
    name = "Фея"
    hp = 70
    damage = 7
    protection = 2
    evasion = 1

    @staticmethod
    def attacked(attacker, defender):
        defender.hp -= attacker.damage
        return attacker.name + " удар пыльцой"

    @staticmethod
    def protect(defending, attacking):
        if Unit.evasion_check(defending):
            return defending.name + " уклоняется с помощью крыльев"
        reduced_damage = max(0, attacking.damage - defending.protection)
        defending.hp -= reduced_damage
        return defending.name + " блокирует удар цветами"


class Elf(Hero):
    name = "Эльф"
    hp = 50
    damage = 4
    protection = 14
    evasion = 4

    @staticmethod
    def attacked(attacker, defender):
        defender.hp -= attacker.damage
        return attacker.name + " выстрел из лука"

    @staticmethod
    def protect(defending, attacking):
        if Unit.evasion_check(defending):
            return defending.name + " уклоняется кувырком"
        reduced_damage = max(0, attacking.damage - defending.protection)
        defending.hp -= reduced_damage
        return defending.name + " блокирует удар луком"


class Enemy(Unit):
    pass


class Goblin(Enemy):
    name = "Гоблин"
    hp = 85
    damage = 9
    protection = 5
    evasion = 5

    @staticmethod
    def attacked(attacker, defender):
        defender.hp -= attacker.damage
        return attacker.name + " удар булавой"

    @staticmethod
    def protect(defending, attacking):
        if Unit.evasion_check(defending):
            return defending.name + " уклоняется прыжком"
        reduced_damage = max(0, attacking.damage - defending.protection)
        defending.hp -= reduced_damage
        return defending.name + " блокирует удар спиной"


class Demogorgon(Enemy):
    name = "Демогоргон"
    hp = 130
    damage = 30
    protection = 25
    evasion = 10

    @staticmethod
    def attacked(attacker, defender):
        defender.hp -= attacker.damage
        return attacker.name + " удар когтями"

    @staticmethod
    def protect(defending, attacking):
        if Unit.evasion_check(defending):
            return defending.name + " уклоняется с помощью бега"
        reduced_damage = max(0, attacking.damage - defending.protection)
        defending.hp -= reduced_damage
        return defending.name + " блокирует удар"


class Dragon(Enemy):
    name = "Дракон"
    hp = 180
    damage = 45
    protection = 30
    evasion = 5

    @staticmethod
    def attacked(attacker, defender):
        defender.hp -= attacker.damage
        return attacker.name + " удар огнём"

    @staticmethod
    def protect(defending, attacking):
        if Unit.evasion_check(defending):
            return defending.name + " уклоняется с помощью взлета"
        reduced_damage = max(0, attacking.damage - defending.protection)
        defending.hp -= reduced_damage
        return defending.name + " блокирует хвостом"


class HeroFactory:
    @staticmethod
    def create(hero_type):
        if hero_type == "Knight":
            return Knight()
        elif hero_type == "Mage":
            return Mage()
        elif hero_type == "Fairy":
            return Fairy()
        else:
            return Elf()


class EnemyFactory:
    @staticmethod
    def create():
        return random.choice([Goblin(), Demogorgon(), Dragon()])


def attack_with_effect(attacker, defender):
    crit = random.randint(1, 10) <= crit_udar

    damage = attacker.damage
    if crit:
        damage *= 2
        crit_text = " КРИТИЧЕСКИЙ УДАР! "
    else:
        crit_text = ' '
    defender.hp -= damage
    return attacker.name + " атакует" + crit_text + "нанося " + str(int(damage)) + " урона!"

class MainMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini RPG")
        # Сохраняем текущий размер окна или устанавливаем по умолчанию
        if not hasattr(root, 'saved_geometry'):
            self.root.geometry("900x500")
        else:
            self.root.geometry(root.saved_geometry)
        self.root.configure(bg="#0A2463")
        self.root.resizable(True, True)

        self.selected_hero = "Рыцарь"

        self.load_icons()
        self.create_ui()

    def load_icons(self):
        self.hero_icons = {}
        hero_files = {
            "Рыцарь": "icons/knit.png",
            "Маг": "icons/mag.webp",
            "Фея": "icons/Feya.png",
            "Эльф": "icons/elf.png"
        }

        for name, path in hero_files.items():
            try:
                img = Image.open(path).resize((90, 90))
            except FileNotFoundError:
                img = Image.new("RGB", (90, 90), "gray")
            self.hero_icons[name] = ImageTk.PhotoImage(img)

    def create_ui(self):
        # Главная панель
        self.main_frame = tk.Frame(self.root, bg="#0A2463")
        self.main_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Заголовок
        tk.Label(
            self.main_frame,
            text="ВЫБОР ПЕРСОНАЖА",
            font=("Arial", 26, "bold"),
            fg="white",
            bg="#0A2463"
        ).grid(row=0, column=0, columnspan=4, pady=(0, 30))

        # Герои
        self.buttons = {}

        for i, (name, icon) in enumerate(self.hero_icons.items()):
            frame = tk.Frame(
                self.main_frame,
                bg="#0A2463",
                highlightthickness=4,
                highlightbackground="#0A2463"  # по умолчанию
            )
            frame.grid(row=1, column=i, padx=15)

            btn = tk.Button(
                frame,
                image=icon,
                text=name,
                compound="top",
                font=("Arial", 12, "bold"),
                fg="black",
                bg="#CBD5E1",
                activebackground="#CBD5E1",
                width=130,
                height=140,
                relief=tk.FLAT,
                command=lambda n=name: self.select_hero(n)
            )
            btn.pack()

            self.buttons[name] = frame

        self.select_hero(self.selected_hero)

        # Кнопки снизу
        tk.Button(
            self.main_frame,
            text="НАЧАТЬ БОЙ",
            font=("Arial", 16, "bold"),
            fg="black",
            bg="#CBD5E1",
            width=18,
            height=2,
            command=self.start_game
        ).grid(row=2, column=0, columnspan=2, pady=35)

        tk.Button(
            self.main_frame,
            text="ВЫХОД",
            font=("Arial", 16, "bold"),
            fg="black",
            bg="#CBD5E1",
            width=18,
            height=2,
            command=self.root.destroy
        ).grid(row=2, column=2, columnspan=2, pady=35)

    def select_hero(self, name):
        self.selected_hero = name

        for frame in self.buttons.values():
            frame.config(highlightbackground="#0A2463")
            frame.winfo_children()[0].config(bg="#CBD5E1")

        # выбранный
        self.buttons[name].config(highlightbackground="#22C55E")  # зелёная рамка
        self.buttons[name].winfo_children()[0].config(bg="#A7F3D0")  # светло-зелёная кнопка

    def start_game(self):
        # Сохраняем текущий размер окна
        self.root.saved_geometry = self.root.geometry()
        self.main_frame.destroy()
        RPGGame(self.root, self.selected_hero)
class RPGGame:
    def __init__(self, root, hero_name):
        self.root = root
        self.root.title("Mini RPG")
        if hasattr(root, 'saved_geometry'):
            self.root.geometry(root.saved_geometry)
        else:
            self.root.geometry("900x500")

        # делаем окно масштабируемым и добавляем обработчик изменения размера
        self.root.resizable(True, True)
        self.root.bind("<Configure>", self.on_window_resize)

        self.log_messages = []
        self.hero_name = hero_name
        self.buttons_enabled = True
        # Получаем текущие размеры окна
        self.window_width = self.root.winfo_width()
        self.window_height = self.root.winfo_height()

        self.hero = HeroFactory.create(
            "Knight" if hero_name == "Рыцарь" else
            "Mage" if hero_name == "Маг" else
            "Fairy" if hero_name == "Фея" else
            "Elf"
        )

        self.enemy = EnemyFactory.create()

        self.load_images()
        self.create_ui()
        self.update_bars()
        self.add_log("Бой начался!")

    def load_images(self):
        try:
            original_bg = Image.open("0-780x439.jpg")
            self.bg_original = original_bg.copy()
            # Создаем фотоизображение для текущего размера
            self.bg_img = ImageTk.PhotoImage(original_bg.resize((self.window_width, self.window_height)))
        except FileNotFoundError:
            self.bg_original = Image.new('RGB', (self.window_width, self.window_height), color='darkgreen')
            self.bg_img = ImageTk.PhotoImage(self.bg_original)

        # изображение героя
        hero_image_files = {
            "Рыцарь": "icons/knit.png",
            "Маг": "icons/mag.webp",
            "Фея": "icons/Feya.png",
            "Эльф": "icons/elf.png"
        }

        hero_file = hero_image_files.get(self.hero.name, "icons/default.png")
        try:
            img = Image.open(hero_file)
            self.hero_original = img.copy()  # Сохраняем оригинал
            # Рассчитываем размер изображения в зависимости от высоты окна
            image_size = min(200, max(80, int(self.window_height * 0.24)))
            img = img.resize((image_size, image_size))
            self.hero_img = ImageTk.PhotoImage(img)
        except FileNotFoundError:
            color = {"Рыцарь": "silver", "Маг": "purple", "Фея": "pink", "Эльф": "green"}.get(self.hero.name, "blue")
            image_size = min(200, max(80, int(self.window_height * 0.24)))
            img = Image.new('RGB', (image_size, image_size), color=color)
            self.hero_original = img.copy()
            self.hero_img = ImageTk.PhotoImage(img)

        # изображение врага
        enemy_files = {
            "Гоблин": "icons/goblin.webp",
            "Демогоргон": "icons/demogorgon.png",
            "Дракон": "icons/dragon.png"
        }

        enemy_file = enemy_files.get(self.enemy.name, "icons/default.png")
        try:
            img = Image.open(enemy_file)
            self.enemy_original = img.copy()
            image_size = min(200, max(80, int(self.window_height * 0.24)))
            img = img.resize((image_size, image_size))
            self.enemy_img = ImageTk.PhotoImage(img)
        except FileNotFoundError:
            color = {"Гоблин": "green", "Демогоргон": "red", "Дракон": "orange"}.get(self.enemy.name, "gray")
            image_size = min(200, max(80, int(self.window_height * 0.24)))
            img = Image.new('RGB', (image_size, image_size), color=color)
            self.enemy_original = img.copy()
            self.enemy_img = ImageTk.PhotoImage(img)

    def create_ui(self):
        self.canvas = tk.Canvas(self.root, width=self.window_width, height=self.window_height, bg='#0A2463')
        self.canvas.pack(fill="both", expand=True)

        # Создаем фон с тегом для обновления
        self.bg_image_id = self.canvas.create_image(0, 0, image=self.bg_img, anchor="nw", tags="background")

        # Изображения персонажей - позиции зависят от размера окна
        hero_x = int(self.window_width * 0.17)
        enemy_x = int(self.window_width * 0.83)
        center_y = int(self.window_height * 0.4)

        self.hero_img_id = self.canvas.create_image(hero_x, center_y, image=self.hero_img, tags="hero_img")
        self.enemy_img_id = self.canvas.create_image(enemy_x, center_y, image=self.enemy_img, tags="enemy_img")

        # Подписи под персонажами
        image_size = min(200, max(80, int(self.window_height * 0.24)))
        name_y = center_y + image_size // 2 + 30

        self.hero_name_id = self.canvas.create_text(hero_x, name_y, text=self.hero.name,
                                                    font=("Arial", 16, "bold"), fill="white", tags="hero_name")
        self.enemy_name_id = self.canvas.create_text(enemy_x, name_y, text=self.enemy.name,
                                                     font=("Arial", 16, "bold"), fill="white", tags="enemy_name")

        # Стиль для красных ползунков HP
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("red.Horizontal.TProgressbar",
                        background='#EF4444',
                        troughcolor='#7F1D1D',
                        borderwidth=0,
                        lightcolor='#EF4444',
                        darkcolor='#DC2626')

        # Полоски HP
        hp_bar_length = int(self.window_width * 0.15)  # 15% от ширины окна
        self.hero_hp = ttk.Progressbar(self.root, length=hp_bar_length, maximum=self.hero.hp,
                                       style="red.Horizontal.TProgressbar")
        self.enemy_hp = ttk.Progressbar(self.root, length=hp_bar_length, maximum=self.enemy.hp,
                                        style="red.Horizontal.TProgressbar")

        hp_bar_y = center_y - image_size // 2 - 20

        self.hero_hp_id = self.canvas.create_window(hero_x, hp_bar_y, window=self.hero_hp, tags="hero_hp")
        self.enemy_hp_id = self.canvas.create_window(enemy_x, hp_bar_y, window=self.enemy_hp, tags="enemy_hp")

        # Текст HP над полосками
        hp_text_y = hp_bar_y - 20

        self.hero_hp_text_id = self.canvas.create_text(hero_x, hp_text_y, text=f"HP: {self.hero.hp}/{self.hero.hp}",
                                                       font=("Arial", 12, "bold"), fill="white", tags="hero_hp_text")
        self.enemy_hp_text_id = self.canvas.create_text(enemy_x, hp_text_y, text=f"HP: {self.enemy.hp}/{self.enemy.hp}",
                                                        font=("Arial", 12, "bold"), fill="white", tags="enemy_hp_text")

        log_y = int(self.window_height * 0.75)
        log_width = min(600, max(300, int(self.window_width * 0.45)))

        self.log_frame = tk.Frame(self.root, bg='#1E293B', relief=tk.SUNKEN, borderwidth=2)
        self.log_frame_id = self.canvas.create_window(self.window_width // 2, log_y,
                                                      window=self.log_frame, width=log_width, height=140)

        self.log_text = tk.Text(self.log_frame, height=6, width=int(log_width / 7), bg="#1E293B", fg="white",
                                font=("Courier", 10), wrap=tk.WORD, borderwidth=0)
        self.log_text.pack(fill="both", expand=True, padx=5, pady=5)
        self.log_text.config(state=tk.DISABLED)

        buttons_y = int(self.window_height * 0.92)

        self.button_frame = tk.Frame(self.root, bg='', bd=0, highlightthickness=0)  # Прозрачный фрейм
        self.button_frame_id = self.canvas.create_window(self.window_width // 2, buttons_y, window=self.button_frame)

        buttons = [
            ("Атака", self.attack),
            ("Защита", self.defend),
            ("Сменить врага", self.change_enemy),
            ("Сменить героя", self.change_hero)
        ]

        self.action_buttons = []

        for text, command in buttons:
            # Создаем кнопку с прозрачным фоном и ЧЕРНЫМ ТЕКСТОМ
            btn = tk.Button(self.button_frame, text=text, font=("Arial", 12, "bold"),
                            bg='#CBD5E1', fg="black",
                            activebackground="#A7F3D0",
                            activeforeground="black",
                            width=15, height=2,
                            relief="raised",
                            bd=2,
                            highlightthickness=0,
                            command=command)

            # Подсветка при наведении
            btn.bind("<Enter>", lambda e, b=btn: (
                b.config(bg="#A7F3D0", fg="black") if b["state"] == "normal" else None
            ))
            btn.bind("<Leave>", lambda e, b=btn: (
                b.config(bg="#CBD5E1", fg="black") if b["state"] == "normal" else None
            ))

            btn.pack(side=tk.LEFT, padx=10)
            self.action_buttons.append(btn)

    def on_window_resize(self, event):
        if event.widget == self.root and event.width > 100 and event.height > 100:
            self.window_width = event.width
            self.window_height = event.height

            self.root.saved_geometry = self.root.geometry()
            self.canvas.config(width=self.window_width, height=self.window_height)
            self.update_background()
            self.update_character_images()
            self.update_positions()

    def update_background(self):
        try:
            # масштабируем изображение под новый размер
            resized_bg = self.bg_original.resize((self.window_width, self.window_height), Image.Resampling.LANCZOS)
            self.bg_img = ImageTk.PhotoImage(resized_bg)
            self.canvas.itemconfig(self.bg_image_id, image=self.bg_img)
        except:
            self.canvas.config(bg='#0A2463')

    def update_character_images(self):
        image_size = min(200, max(80, int(self.window_height * 0.24)))
        # Масштабируем изображение героя
        try:
            resized_hero = self.hero_original.resize((image_size, image_size), Image.Resampling.LANCZOS)
            self.hero_img = ImageTk.PhotoImage(resized_hero)
            self.canvas.itemconfig(self.hero_img_id, image=self.hero_img)
        except:
            color = {"Рыцарь": "silver", "Маг": "purple", "Фея": "pink", "Эльф": "green"}.get(self.hero.name, "blue")
            img = Image.new('RGB', (image_size, image_size), color=color)
            self.hero_img = ImageTk.PhotoImage(img)
            self.canvas.itemconfig(self.hero_img_id, image=self.hero_img)
        # Масштабируем изображение врага
        try:
            resized_enemy = self.enemy_original.resize((image_size, image_size), Image.Resampling.LANCZOS)
            self.enemy_img = ImageTk.PhotoImage(resized_enemy)
            self.canvas.itemconfig(self.enemy_img_id, image=self.enemy_img)
        except:
            # Если ошибка, создаем цветной квадрат
            color = {"Гоблин": "green", "Демогоргон": "red", "Дракон": "orange"}.get(self.enemy.name, "gray")
            img = Image.new('RGB', (image_size, image_size), color=color)
            self.enemy_img = ImageTk.PhotoImage(img)
            self.canvas.itemconfig(self.enemy_img_id, image=self.enemy_img)

    def update_positions(self):
        if self.window_width < 400 or self.window_height < 300:
            return
        image_size = min(200, max(80, int(self.window_height * 0.24)))

        hero_x = int(self.window_width * 0.17)
        enemy_x = int(self.window_width * 0.83)
        center_y = int(self.window_height * 0.4)

        # Отступ между логом и кнопками
        log_y = int(self.window_height * 0.75)
        buttons_y = int(self.window_height * 0.92)

        # Корректируем позиции для изображений с учетом их нового размера
        image_offset = image_size // 2

        hero_x = max(50 + image_offset, hero_x)
        enemy_x = min(self.window_width - 50 - image_offset, enemy_x)

        # Обновляем позиции изображений
        self.canvas.coords(self.hero_img_id, hero_x, center_y)
        self.canvas.coords(self.enemy_img_id, enemy_x, center_y)

        # Обновляем позиции подписей
        name_y = center_y + image_offset + 30
        self.canvas.coords(self.hero_name_id, hero_x, name_y)
        self.canvas.coords(self.enemy_name_id, enemy_x, name_y)

        # Обновляем позиции HP баров
        hp_bar_y = center_y - image_offset - 20
        self.canvas.coords(self.hero_hp_id, hero_x, hp_bar_y)
        self.canvas.coords(self.enemy_hp_id, enemy_x, hp_bar_y)

        # Обновляем длину HP баров
        hp_bar_length = int(self.window_width * 0.15)
        self.hero_hp.config(length=hp_bar_length)
        self.enemy_hp.config(length=hp_bar_length)

        # Обновляем позиции текста HP
        hp_text_y = hp_bar_y - 20
        self.canvas.coords(self.hero_hp_text_id, hero_x, hp_text_y)
        self.canvas.coords(self.enemy_hp_text_id, enemy_x, hp_text_y)

        # Обновляем позицию лога
        center_x = self.window_width // 2
        self.canvas.coords(self.log_frame_id, center_x, log_y)

        # Обновляем позицию кнопок
        self.canvas.coords(self.button_frame_id, center_x, buttons_y)

        # Обновляем ширину лога в зависимости от размера окна
        log_width = min(600, max(300, int(self.window_width * 0.45)))
        self.log_frame.config(width=log_width)
        self.log_text.config(width=min(55, int(log_width / 7)))

    def toggle_buttons(self, enabled=True):
        self.buttons_enabled = enabled
        state = "normal" if enabled else "disabled"

        for btn in self.action_buttons:
            btn.config(state=state)
            if enabled:
                btn.config(bg="#CBD5E1", fg="black")
            else:
                btn.config(bg="#94A3B8", fg="gray")

    def add_log(self, message):
        self.log_messages.append(message)
        if len(self.log_messages) > 10:
            self.log_messages.pop(0)

        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        for msg in self.log_messages:
            self.log_text.insert(tk.END, msg + "\n")
        self.log_text.config(state=tk.DISABLED)
        self.log_text.see(tk.END)

    def update_bars(self):
        self.hero.hp = max(0, self.hero.hp)
        self.enemy.hp = max(0, self.enemy.hp)
        self.hero_hp["value"] = self.hero.hp
        self.enemy_hp["value"] = self.enemy.hp

        self.canvas.itemconfig(self.hero_hp_text_id, text=f"HP: {self.hero.hp}/{self.hero.__class__.hp}")
        self.canvas.itemconfig(self.enemy_hp_text_id, text=f"HP: {self.enemy.hp}/{self.enemy.__class__.hp}")

    def animate_attack(self, attacker_type="hero"):
        if attacker_type == "hero":
            img_id = self.hero_img_id
            coords = self.canvas.coords(img_id)
            original_x = coords[0]
        else:
            img_id = self.enemy_img_id
            coords = self.canvas.coords(img_id)
            original_x = coords[0]

        move_distance = int(self.window_width * 0.03)
        move_distance = max(20, min(50, move_distance))

        for i in range(3):
            if attacker_type == "hero":
                self.canvas.move(img_id, move_distance, 0)
            else:
                self.canvas.move(img_id, -move_distance, 0)
            self.root.update()
            self.root.after(50)

        self.root.after(100)

        # Возвращаем назад
        for i in range(3):
            if attacker_type == "hero":
                self.canvas.move(img_id, -move_distance, 0)
            else:
                self.canvas.move(img_id, move_distance, 0)
            self.root.update()
            self.root.after(50)

        # Возвращаем точно на исходную позицию
        self.canvas.coords(img_id, original_x, coords[1])

    def attack(self):
        if not self.buttons_enabled or not Unit.alive(self.hero) or not Unit.alive(self.enemy):
            return

        self.toggle_buttons(False)
        self.animate_attack("hero")

        hero_attack_msg = attack_with_effect(self.hero, self.enemy)
        self.add_log(f"> {hero_attack_msg}")

        if Unit.alive(self.enemy):
            self.animate_attack("enemy")
            enemy_attack_msg = self.enemy.attacked(self.enemy, self.hero)
            self.add_log(f"< {enemy_attack_msg}")
        else:
            self.add_log(f"{self.enemy.name} повержен!")

        self.update_bars()

        if not Unit.alive(self.hero) or not Unit.alive(self.enemy):
            self.root.after(500, self.end_game)
        else:
            self.root.after(600, lambda: self.toggle_buttons(True))

    def defend(self):
        if not self.buttons_enabled or not Unit.alive(self.hero) or not Unit.alive(self.enemy):
            return

        self.toggle_buttons(False)

        defend_msg = self.hero.protect(self.hero, self.enemy)
        self.add_log(f"> {defend_msg}")

        if Unit.alive(self.enemy):
            self.animate_attack("enemy")
            enemy_attack_msg = self.enemy.attacked(self.enemy, self.hero)
            self.add_log(f"< {enemy_attack_msg}")
        else:
            self.add_log(f"{self.enemy.name} повержен!")

        self.update_bars()

        if not Unit.alive(self.hero) or not Unit.alive(self.enemy):
            self.root.after(500, self.end_game)
        else:
            self.root.after(600, lambda: self.toggle_buttons(True))

    def change_enemy(self):
        if not self.buttons_enabled:
            return

        self.toggle_buttons(False)

        old_enemy_name = self.enemy.name
        self.enemy = EnemyFactory.create()
        self.add_log(f"Враг сменился: {old_enemy_name} -> {self.enemy.name}")

        enemy_files = {
            "Гоблин": "icons/goblin.webp",
            "Демогоргон": "icons/demogorgon.png",
            "Дракон": "icons/dragon.png"
        }

        enemy_file = enemy_files.get(self.enemy.name, "icons/default.png")
        try:
            img = Image.open(enemy_file)
            self.enemy_original = img.copy()  # Сохраняем оригинал для масштабирования
            image_size = min(200, max(80, int(self.window_height * 0.24)))
            img = img.resize((image_size, image_size))
            self.enemy_img = ImageTk.PhotoImage(img)

            self.update_character_images()
        except FileNotFoundError:
            color = {"Гоблин": "green", "Демогоргон": "red", "Дракон": "orange"}.get(self.enemy.name, "gray")
            image_size = min(200, max(80, int(self.window_height * 0.24)))
            img = Image.new('RGB', (image_size, image_size), color=color)
            self.enemy_original = img.copy()
            self.enemy_img = ImageTk.PhotoImage(img)
            self.update_character_images()

        self.canvas.itemconfig(self.enemy_img_id, image=self.enemy_img)
        self.canvas.itemconfig(self.enemy_name_id, text=self.enemy.name)

        self.enemy_hp.config(maximum=self.enemy.hp)
        self.update_bars()

        self.root.after(300, lambda: self.toggle_buttons(True))

    def change_hero(self):
        if not self.buttons_enabled:
            return

        # Сохраняем текущий размер окна
        self.root.saved_geometry = self.root.geometry()
        self.canvas.destroy()
        MainMenu(self.root)

    def end_game(self):
        self.toggle_buttons(False)

        if Unit.alive(self.hero):
            result = "ПОБЕДА!"
            self.add_log(result)
        else:
            result = "ПОРАЖЕНИЕ"
            self.add_log(result)

        win = tk.Toplevel(self.root)
        win.title(result)
        win.geometry("350x200")
        win.configure(bg="#0A2463")
        win.resizable(False, False)

        if result == "ПОБЕДА!":
            text_color = "#22C55E"
        else:
            text_color = "#EF4444"

        tk.Label(win, text=result, font=("Arial", 28, "bold"),
                 fg=text_color, bg="#0A2463").pack(pady=30)

        button_frame = tk.Frame(win, bg="#0A2463", bd=0, highlightthickness=0)
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="Заново", font=("Arial", 14, "bold"),
                  bg="#CBD5E1", fg="black", activebackground="#A7F3D0",
                  activeforeground="black", padx=20, pady=10,
                  command=lambda: self.restart(win)).pack(side=tk.LEFT, padx=10)

        tk.Button(button_frame, text="Выйти", font=("Arial", 14, "bold"),
                  bg="#CBD5E1", fg="black", activebackground="#A7F3D0",
                  activeforeground="black", padx=20, pady=10,
                  command=self.root.destroy).pack(side=tk.LEFT, padx=10)

    def restart(self, win):
        # Сохраняем текущий размер окна
        self.root.saved_geometry = self.root.geometry()
        win.destroy()
        self.canvas.destroy()
        MainMenu(self.root)

if __name__ == "__main__":
    root = tk.Tk()
    MainMenu(root)
    root.mainloop()