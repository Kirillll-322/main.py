money = 0
percent = 0
current_year = 0
profit = 0

final_year = money = float(input("Введите сумму денег, которую вы кладете в банк: "))

percent = float(input("Введите процент, который вам назначил банк: "))

current_year = 0

final_year = int(input("Введите кол-во лет, на которую вы кладете сумму в банк: "))

start_money = money 

while current_year < final_year:
    current_year += 1
    money = money + money * percent / 100
    print(f"Прошел {current_year} год. Сумма на считу:{money:.2f}")

profit = money - start_money

print(f"В {start_money}. Вы заработали {profit:.2f}")







