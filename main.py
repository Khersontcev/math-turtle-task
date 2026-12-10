import math
import turtle

# ==========================================
# 1. МАТЕМАТИЧЕСКАЯ ЧАСТЬ (Проверка sin и cos)
# ==========================================

# На доске написано: "sin и cos в радианах"
# Поэтому переводим 60 градусов в радианы
angle_deg = 60
angle_rad = math.radians(angle_deg)

# Вычисляем синус и косинус
sin_val = math.sin(angle_rad)
cos_val = math.cos(angle_rad)

print(f"--- Расчеты для угла {angle_deg}° ---")
# На доске: sin ≈ 0,84 = 60° (выводим с округлением до 2 знаков)
print(f"sin({angle_deg}°) = {sin_val:.2f} (в радианах: {sin_val:.5f})")
print(f"cos({angle_deg}°) = {cos_val:.2f}")

# Проверка основного тригонометрического тождества: sin²α + cos²α = 1
identity = sin_val**2 + cos_val**2
print(f"Проверка sin² + cos² = {identity} (должно быть 1.0)")

# Для сравнения (как на доске): sin 45°
sin_45 = math.sin(math.radians(45))
print(f"\nsin 45° = {sin_45:.4f}")


# ==========================================
# 2. ГРАФИЧЕСКАЯ ЧАСТЬ (Библиотека Turtle)
# ==========================================

print("\nЗапуск графики... (закройте окно, чтобы выйти)")

screen = turtle.Screen()
screen.title("Тригонометрия: sin и cos (60 градусов)")
t = turtle.Turtle()
t.speed(5)
t.width(2)

# --- Рисуем оси координат ---
t.penup()
t.goto(-250, 0)
t.pendown()
t.goto(250, 0) # Ось X
t.penup()
t.goto(0, -250)
t.pendown()
t.goto(0, 250) # Ось Y

# --- Рисуем окружность (радиус r) ---
radius = 200
t.penup()
t.goto(0, -radius)
t.pendown()
t.circle(radius)

# --- Рисуем треугольник (для 60 градусов) ---
t.penup()
t.goto(0, 0)
t.pendown()
t.setheading(60)      # Поворачиваем черепашку на 60 градусов
t.forward(radius)     # Рисуем гипотенузу (r)
point_x, point_y = t.pos() # Запоминаем координаты конца гипотенузы

# Рисуем катет sin (по оси Y)
t.setheading(-90)
t.forward(point_y)    # Спускаемся вниз до оси X

# Рисуем катет cos (по оси X)
t.setheading(180)
t.forward(point_x)    # Возвращаемся в центр

# Замыкаем треугольник (возвращаемся по гипотенузе)
t.setheading(90)
t.forward(point_y)

# --- Подписи (как на доске) ---
t.penup()
# Подпись r (гипотенуза)
t.goto(point_x / 2, point_y / 2 + 15)
t.write("r", font=("Arial", 16, "bold"))

# Подпись sin (катет Y)
t.goto(point_x + 10, point_y / 2)
t.write("y (sin)", font=("Arial", 12, "normal"))

# Подпись cos (катет X)
t.goto(point_x / 2, -25)
t.write("x (cos)", font=("Arial", 12, "normal"))

# Подпись угла 60 градусов
t.goto(30, 15)
t.write("60°", font=("Arial", 12, "normal"))

# Рисуем прямой угол (квадратик в правом нижнем углу треугольника)
t.goto(point_x - 10, 0)
t.setheading(90)
t.forward(10)
t.setheading(180)
t.forward(10)

# Скрываем черепашку
t.hideturtle()

# Держим окно открытым
screen.mainloop()