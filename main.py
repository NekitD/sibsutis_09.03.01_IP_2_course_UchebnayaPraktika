import requests
from bs4 import BeautifulSoup

class Crypt:
    def __init__(self, Name, Symbol, Price, Market_cap, Circulating_supply):
        self.Name = Name
        self.Symbol = Symbol
        self.Price = Price
        self.Market_cap = Market_cap
        self.Circulating_supply = Circulating_supply


def Parse(numerous):
    cryptos = []
    page = 1
    while(len(cryptos) < numerous):
        site = requests.get(f"https://coinmarketcap.com/?page={page}")
        soup = BeautifulSoup(site.text, 'html.parser')
    
        table_rows = soup.find_all('tr')
    
        for row in table_rows[1:(numerous+1)]:
            columns = row.find_all('td')
            if len(columns) > 5:
                name = columns[2].find('p', class_='sc-65e7f566-0 iPbTJf coin-item-name').get_text()
                symbol = columns[2].find('p', class_='sc-65e7f566-0 byYAWx coin-item-symbol').get_text()
                price = columns[3].get_text()
                market_cap = columns[6].get_text()
                circulating_supply = columns[5].get_text()
                if len(cryptos) < numerous:
                    cryptos.append(Crypt(name, symbol, price, market_cap, circulating_supply))
                else:
                    break
        page+=1
    
    return cryptos

def PrintC(crypto):
    print("-------------------------------------\n")
    print("Название: ", crypto.Name)
    print("Символ: ", crypto.Symbol)
    print("Цена: ", crypto.Price)
    print("Рыночная капитализация: ", crypto.Market_cap)
    print("Объём токенов в обороте: ", crypto.Circulating_supply, "\n")
    print("-------------------------------------\n")

def PrintCryptos(Cryptos):
    for i in range(0, len(Cryptos)):
        print(i+1,") ", Cryptos[i].Name)
              

def CryptSort(Array, index, L, R):
    if L >= R:
        return
    x = Array[index[(L + R) // 2]]
    i = L
    j = R
    while i <= j:
        while Array[index[i]].Name < x.Name:  
            i += 1
        while Array[index[j]].Name > x.Name:  
            j -= 1
        if i <= j:  
            temp = index[i]
            index[i] = index[j]
            index[j] = temp 
            i += 1
            j -= 1  
    CryptSort(Array, index, L, j)  
    CryptSort(Array, index, i, R)


# def BinSearch(Array, index, k):
#     L = 0 
#     R = index.__len__() - 1
#     while L <= R:
#         m = (L + R) // 2
#         if Array[index[m]].Name == k:
#             return m
#         elif Array[index[m]].Name < k:
#             L = m + 1
#         else:
#             R = m - 1
#     return None

def BinSearch(Array, index, k):
    L = 0 
    R = len(index) - 1
    while L < R:
        m = (L + R) // 2
        if Array[index[m]].Name < k:
            L = m + 1
        else:
            R = m
    if Array[index[R]].Name == k:
        return index[R]
    else:
        return None

def main():
    num = (int)(input("Выберите количество валют: "))
    print("Загрузка данных...")
    Cryptos = Parse(num)
    indexes = []
    for i in range(0, len(Cryptos)):
        indexes.append(i)
    CryptSort(Cryptos, indexes, 0, len(Cryptos) - 1)
    print("Загрузка завершена!\n")
    while(1):
        print("Интерфейс:")
        print("\t1 - Поиск")
        print("\t2 - Вывести всё")
        print("\t0 - Выход")
        command = int(input("Введите команду: "))
        if command == 0 :
            print("\nЗавершение работы...")
            break
        elif command == 1:
            Name = input("\nВведите название криптовалюты: ")
            index = BinSearch(Cryptos, indexes, Name)
            if index is not None:
                PrintC(Cryptos[index])
            else:
                print("\nНет результатов...\n")
        elif command == 2:
            PrintCryptos(Cryptos)
        else:
            print("\nОшибка: такой команды нет\n")

main()