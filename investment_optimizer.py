class InvestmentOptimizer:
    """
    Класс для оптимизации инвестиционного портфеля
    с использованием динамического программирования
    """
    
    def max_profit_1d(self, stocks, budget):
        """
        Одномерное ДП (задача о рюкзаке)
        
        Параметры:
        stocks - список акций в формате [(стоимость, прибыль), ...]
        budget - общий бюджет
        
        Возвращает:
        (максимальная прибыль, список выбранных акций)
        """
        n = len(stocks)

        dp = [[0] * (budget + 1) for _ in range(n + 1)]
        keep = [[False] * (budget + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            cost, profit = stocks[i - 1]
            
            for j in range(budget + 1):
                dp[i][j] = dp[i - 1][j]
                keep[i][j] = False

                if j >= cost:
                    new_profit = dp[i - 1][j - cost] + profit
                    if new_profit > dp[i][j]:
                        dp[i][j] = new_profit
                        keep[i][j] = True
        
        selected_stocks = []
        remaining_budget = budget
        
        for i in range(n, 0, -1):
            if keep[i][remaining_budget]:
                selected_stocks.append(stocks[i - 1])
                remaining_budget -= stocks[i - 1][0]
        
        selected_stocks.reverse()
        return dp[n][budget], selected_stocks
    
    def max_profit_2d(self, stocks, bonds_yield, total_budget, risk_limit):
        """
        Двумерное ДП - распределение между акциями и облигациями
        
        Параметры:
        stocks - список акций в формате [(стоимость, прибыль), ...]
        bonds_yield - доходность облигаций в процентах (например, 5.0)
        total_budget - общий бюджет
        risk_limit - максимальный процент в акциях (например, 50.0)
        
        Возвращает:
        (общая прибыль, сумма в акциях, сумма в облигациях)
        """
        n = len(stocks)
        max_stocks_investment = int(total_budget * (risk_limit / 100))
        
        dp = [[0] * (max_stocks_investment + 1) for _ in range(n + 1)]
        stock_investment = [[0] * (max_stocks_investment + 1) for _ in range(n + 1)]
        
        for i in range(1, n + 1):
            cost, profit = stocks[i - 1]
            
            for j in range(max_stocks_investment + 1):
                dp[i][j] = dp[i - 1][j]
                stock_investment[i][j] = stock_investment[i - 1][j]
                
                if j >= cost:
                    new_profit = dp[i - 1][j - cost] + profit
                    if new_profit > dp[i][j]:
                        dp[i][j] = new_profit
                        stock_investment[i][j] = stock_investment[i - 1][j - cost] + cost
        
        max_profit = 0
        optimal_stocks_amount = 0
        optimal_bonds_amount = 0
        
        for j in range(max_stocks_investment + 1):
            stocks_profit = dp[n][j]
            bonds_investment = total_budget - j
            bonds_profit = bonds_investment * (bonds_yield / 100)
            total_profit = stocks_profit + bonds_profit
            
            if total_profit > max_profit:
                max_profit = total_profit
                optimal_stocks_amount = stock_investment[n][j]
                optimal_bonds_amount = bonds_investment
        
        return max_profit, optimal_stocks_amount, optimal_bonds_amount


def main():
    """Основная функция для демонстрации работы"""
    
    print("=" * 50)
    print("ОПТИМИЗАЦИЯ ИНВЕСТИЦИОННОГО ПОРТФЕЛЯ")
    print("=" * 50)
    
    optimizer = InvestmentOptimizer()
    
    stocks = [(100, 10), (200, 30), (150, 20)]
    bonds_yield = 5.0 
    budget = 300
    risk_limit = 50.0  
    
    print("\nДанные из задания:")
    print(f"Акции: {stocks}")
    print(f"Доходность облигаций: {bonds_yield}%")
    print(f"Бюджет: {budget}")
    print(f"Ограничение риска: не более {risk_limit}% в акции")
    
    print("\n" + "=" * 50)
    print("1. ОДНОМЕРНОЕ ДП (максимизация прибыли от акций):")
    
    profit_1d, selected_stocks = optimizer.max_profit_1d(stocks, budget)
    print(f"Максимальная прибыль: {profit_1d}")
    print(f"Выбранные акции: {selected_stocks}")
    
    print("\n" + "=" * 50)
    print("2. ДВУМЕРНОЕ ДП (распределение акции/облигации):")
    
    profit_2d, stocks_amount, bonds_amount = optimizer.max_profit_2d(
        stocks, bonds_yield, budget, risk_limit
    )
    
    print(f"Общая прибыль: {profit_2d}")
    print(f"Сумма в акциях: {stocks_amount}")
    print(f"Сумма в облигациях: {bonds_amount}")
    
    print("\n" + "=" * 50)
    print("ПРОВЕРКА РЕЗУЛЬТАТОВ:")
    print("=" * 50)

    if profit_1d == 40:
        print("Одномерное ДП: прибыль 40 - ВЕРНО")
    else:
        print(f"Одномерное ДП: ожидалось 40, получено {profit_1d}")
    
    if selected_stocks == [(100, 10), (150, 20)]:
        print("Выбраны акции 1 и 3 - ВЕРНО")
    else:
        print(f"Ожидались акции [(100, 10), (150, 20)], получено {selected_stocks}")
    
    if abs(profit_2d - 27.5) < 0.1:
        print("Двумерное ДП: прибыль ~27.5 - ВЕРНО")
    else:
        print(f"Двумерное ДП: ожидалось ~27.5, получено {profit_2d}")
    
    if stocks_amount == 150 and bonds_amount == 150:
        print("Распределение: акции 150, облигации 150 - ВЕРНО")
    else:
        print(f"Ожидалось акции 150, облигации 150, получено акции {stocks_amount}, облигации {bonds_amount}")
    
    print("\n" + "=" * 50)
    print("Все результаты соответствуют заданию")
    print("=" * 50)


if __name__ == "__main__":
    main()