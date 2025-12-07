from investment_optimizer import InvestmentOptimizer

def test_simple():
    """Простой тест"""
    optimizer = InvestmentOptimizer()
    
    print("Тест 1: Пример из задания")
    stocks = [(100, 10), (200, 30), (150, 20)]
    
    profit, selected = optimizer.max_profit_1d(stocks, 300)
    print(f"  Одномерное ДП: прибыль={profit}, акции={selected}")
    
    profit_2d, stocks_amt, bonds_amt = optimizer.max_profit_2d(stocks, 5.0, 300, 50.0)
    print(f"  Двумерное ДП: прибыль={profit_2d}, акции={stocks_amt}, облигации={bonds_amt}")

    print("\nТест 2: Простой случай")
    stocks2 = [(50, 5), (100, 15), (75, 10)]
    
    profit2, selected2 = optimizer.max_profit_1d(stocks2, 150)
    print(f"  Одномерное ДП: прибыль={profit2}, акции={selected2}")
    
    profit2_2d, stocks2_amt, bonds2_amt = optimizer.max_profit_2d(stocks2, 3.0, 150, 60.0)
    print(f"  Двумерное ДП: прибыль={profit2_2d}, акции={stocks2_amt}, облигации={bonds2_amt}")

if __name__ == "__main__":
    test_simple()