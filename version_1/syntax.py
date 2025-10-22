
COR_WORDS = ['компьютер', 'динозавр', 'холодильник', 'телевизор', 'машина', 'дерево', 'дом', 'автобус', 'хлеб', 'цветок', 'лошка',
             'телефон', 'кошка', 'кот', 'собака', 'здания', 'загадка', 'гитара', 'стол', 'ручка', 'пенал', 'аист', 'генератор',
             'трава', 'рыба', 'рыби', 'диван', 'кресло', 'кровать', 'шкаф', 'ковер', 'табуретка', 'кастлюля', 'самолет', 'вертолет',]

def main():  
    while True:
        word = input('Введите слово: '); new_word = check_word(word)
        if  word in COR_WORDS:
            print(f"Слово '{word}' написано правильно.")
            
        elif revere_word(new_word) in COR_WORDS:
            print(f"Правильное слово будет '{revere_word(new_word)}'.")
        
        elif new_word in COR_WORDS:
            print(f"Правильное слово будет '{new_word}'")
        
        elif new_word not in COR_WORDS:  
            scores_1 = {}; scores_2 = {}
            for cor_word in COR_WORDS:
                if len(new_word) == len(cor_word):
                    index = 0; count = 0
                    for el in cor_word:
                        if el == new_word[index]:
                            count += 1
                        index += 1  
                    scores_1[round((count/len(cor_word)), 2)*100] = cor_word
                else:
                    index = 0; count = 0
                    for el in cor_word[:len(new_word)-1]:
                        if el == new_word[index]:
                            count += 1
                        index += 1  
                    scores_2[round((count/len(cor_word)), 2)*100] = cor_word
            
            for k,v in scores_1.items():
                if k > 40:
                    print(f"\t{k}% - {v}")
            for k,v in scores_2.items():
                if k > 40:
                    print(f"\t{k}% - {v}")
            
            for k,v in scores_2.items():
                scores_1[k] = v
            print(f"{max(scores_1)}% - {scores_1.get(max(scores_1))}")
                                  
        else:
            print('Не удалось определить правильное слово.')
        
                    
        answer = input('\nХотите продолжить: (да/нет) ')
        if ('не' in answer.lower()) or ('нет' in answer.lower()):
            break
        elif ('да' in answer.lower()) or ('хочу' in answer.lower()):
            continue
        
def check_word(word: str) -> str:
    """Функция check_word выполняет проверку слова на правильность."""
    new_word = word.strip().lower()
    
    symbols = [',', '.', '?', '!', '@', '#', '$', '%', '^', '&', '*',
    '/', '\\', '|', '~', '`', '-', '+', '=', '"', "'", '№', ';', ':',
    '(', ')', '()', '<', '>', '0', '1', '2', '3', '4', '5', '6', '7',
    '8', '9',]
    for symbol in symbols:
            while symbol in new_word:
                new_word = new_word.replace(symbol, '') if symbol in new_word else new_word
                 
    return new_word

def revere_word(word: str) -> str:
    """Перевернуть слово наоборот."""
    lst = list(word); lst.reverse(); rv_word = ''.join(lst)
    return rv_word
    
if __name__ == '__main__':
    main()
