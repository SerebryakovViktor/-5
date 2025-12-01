def build_bad_char_table(pattern):
    """Строит таблицу плохих символов для алгоритма Бойера-Мура"""
    table = {}
    pattern_len = len(pattern)
    
    for i in range(pattern_len - 1):
        table[pattern[i]] = pattern_len - 1 - i
    
    return table

def boyer_moore_search(text, pattern, case_sensitive=True):
    """
    Упрощенная версия алгоритма Бойера-Мура
    
    Args:
        text: строка, в которой выполняется поиск
        pattern: искомая подстрока
        case_sensitive: чувствительность к регистру
    
    Returns:
        Список позиций, где найдена подстрока
    """
    if not case_sensitive:
        text = text.lower()
        pattern = pattern.lower()
    
    n = len(text)
    m = len(pattern)
    
    if m == 0:
        return []
    
    # Строим таблицу плохих символов
    bad_char_table = build_bad_char_table(pattern)
    
    positions = []
    i = 0
    
    while i <= n - m:
        j = m - 1
        
        # Сравниваем с конца
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
        
        if j < 0:
            # Найдено совпадение
            positions.append(i)
            i += 1  # Сдвигаем на 1 для следующего поиска
        else:
            # Получаем сдвиг из таблицы плохих символов
            bad_char_shift = bad_char_table.get(text[i + j], m)
            i += max(1, bad_char_shift)
    
    return positions

def text_search_system():
    """Система поиска подстрок с поддержкой пробелов и регистра"""
    texts = []
    
    while True:
        print("\n" + "="*60)
        print("СИСТЕМА ПОИСКА ПОДСТРОК (Бойер-Мур)")
        print("="*60)
        print("1. Добавить текст")
        print("2. Поиск подстроки")
        print("3. Показать все тексты")
        print("4. Настройки поиска")
        print("5. Выход")
        
        choice = input("\nВыберите действие: ")
        
        if choice == "1":
            text = input("Введите текст: ")
            texts.append(text)
            print(f"Текст добавлен. Всего текстов: {len(texts)}")
        
        elif choice == "2":
            if not texts:
                print("Сначала добавьте тексты!")
                continue
            
            pattern = input("Введите подстроку для поиска: ")
            case_sensitive = input("Чувствительность к регистру? (y/n): ").lower() == 'y'
            include_spaces = input("Учитывать пробелы? (y/n): ").lower() == 'y'
            
            if not include_spaces:
                # Убираем пробелы из подстроки
                pattern = pattern.replace(" ", "")
            
            for idx, text in enumerate(texts, 1):
                search_text = text if include_spaces else text.replace(" ", "")
                positions = boyer_moore_search(search_text, pattern, case_sensitive)
                
                print(f"\nТекст #{idx}:")
                print(f"Длина: {len(text)} символов")
                print(f"Подстрока: '{pattern}'")
                print(f"Чувствительность к регистру: {'Да' if case_sensitive else 'Нет'}")
                print(f"Пробелы: {'Учитываются' if include_spaces else 'Игнорируются'}")
                
                if positions:
                    print(f"Найдено вхождений: {len(positions)}")
                    print(f"Позиции: {positions}")
                    
                    # Показываем контекст
                    print("\nКонтекст найденных вхождений:")
                    for pos in positions[:3]:  # Показываем первые 3
                        start = max(0, pos - 20)
                        end = min(len(search_text), pos + len(pattern) + 20)
                        context = search_text[start:end]
                        print(f"  ...{context}...")
                    if len(positions) > 3:
                        print(f"  ... и еще {len(positions) - 3} вхождений")
                else:
                    print("Вхождений не найдено")
        
        elif choice == "3":
            print("\nВсе тексты:")
            for idx, text in enumerate(texts, 1):
                print(f"\nТекст #{idx} ({len(text)} символов):")
                preview = text[:100] + ("..." if len(text) > 100 else "")
                print(preview)
        
        elif choice == "4":
            print("\nТекущие настройки:")
            print(f"1. Количество текстов: {len(texts)}")
        
        elif choice == "5":
            print("Выход из системы поиска")
            break
        
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    text_search_system()
