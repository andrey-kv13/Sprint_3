import datetime

@staticmethod
def get_date_and_time():
    date_and_time = []
    now  = datetime.datetime.now()
    date = [['Часы: ', lambda x: x.hour],
            ['Минуты: ', lambda x: x.minute],
            ['День: ', lambda x: x.day],
            ['Месяц ', lambda x: x.month],
            ['Год ', lambda x: x.year]]  

    for part in date:
        key = part[0]
        value = part[1](now)
        date_and_time.append(f'{key}{value}')
    
    return date_and_time

print(get_date_and_time())

