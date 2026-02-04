# Словарь кинокритиков и выставленных ими оценок для небольшого набора
# данных о фильмах
critics={'Lisa Rose': {'Lady in the Water': 2.5, 'Snakes on a Plane': 3.5,
'Just My Luck': 3.0, 'Superman Returns': 3.5, 'You, Me and Dupree': 2.5,
'The Night Listener': 3.0},
'Gene Seymour': {'Lady in the Water': 3.0, 'Snakes on a Plane': 3.5,
'Just My Luck': 1.5, 'Superman Returns': 5.0, 'The Night Listener': 3.0,
'You, Me and Dupree': 3.5},
'Michael Phillips': {'Lady in the Water': 2.5, 'Snakes on a Plane': 3.0,
'Superman Returns': 3.5, 'The Night Listener': 4.0},
'Claudia Puig': {'Snakes on a Plane': 3.5, 'Just My Luck': 3.0,
'The Night Listener': 4.5, 'Superman Returns': 4.0,
'You, Me and Dupree': 2.5},
'Mick LaSalle': {'Lady in the Water': 3.0, 'Snakes on a Plane': 4.0,
'Just My Luck': 2.0, 'Superman Returns': 3.0, 'The Night Listener': 3.0,
'You, Me and Dupree': 2.0},
'Jack Matthews': {'Lady in the Water': 3.0, 'Snakes on a Plane': 4.0,
'The Night Listener': 3.0, 'Superman Returns': 5.0, 'You, Me and Dupree': 3.5},
'Toby': {'Snakes on a Plane':4.5,'You, Me and Dupree':1.0,'Superman Returns':4.0}
         }

myfamily={'me': {'1+1': 0.9,'interstellar': 0.8,'living steel': 0.7,'Charly and chocolate factory': 0.9,
                 'coraline in dark':0.6,'valli':0.9},
         'ded': {'1+1': 0.7,'interstellar': 0.8,'living steel': 0.9,'Charly and chocolate factory': 0.6},
          'ann':{'coraline in dark':1,'Charly and chocolate factory':1,'valli':0.7},
          'nadya':{'1+1': 1,'Charly and chocolate factory':1,'valli':1}}

characters={'ann': {'trud':0,'samouv':1,'spok':0.03,'lubozn':0.5,'kush':1,'dobr':0.5,'pisopt':0.5},
            'me':{'trud':0.9,'samouv':0.9,'spok':0.7,'lubozn':0.7,'kush':0.6,'dobr':0.3,'pisopt':0.75}}

eat={'ann':{'mango':0.05,'apple':0.8,'greshka':0.8,'chickenroll':0.95,'kokakola':0.2,
            'chikenburger':1,'kartofel free':1,'streeps':0.95,'nagets':1,'icecream':1,'borz':0.5,
            'bread':0.2,'kotletki':1,'zephir':0.5},
     'me': {'mango': 0.9, 'apple': 0.6, 'greshka': 0.5, 'chickenroll': 0.85, 'kokakola': 0.3,
             'chikenburger': 0.6, 'kartofel free': 0.55, 'streeps': 0.9, 'nagets': 0.8, 'icecream': 0.5, 'borz': 0.7,
             'bread': 0.4, 'kotletki': 0.9, 'zephir': 0.6},
     'nadya': {'mango': 1, 'apple': 0.5, 'greshka': 0.5, 'chickenroll': 1, 'kokakola': 0.7,
            'chikenburger': 0.7, 'kartofel free': 1, 'streeps': 1, 'nagets': 1, 'icecream': 0.8, 'borz': 1,
            'bread': 0.5, 'kotletki': 1, 'zephir': 1},
     'ded': {'mango': 1, 'apple': 0.1, 'greshka': 0.1, 'chickenroll': 0.3, 'kokakola': 0.5,
               'chikenburger': 0.5, 'kartofel free': 0.8, 'streeps': 0.6, 'nagets': 0.7, 'icecream': 1, 'borz': 0.95,
               'bread': 0.6, 'kotletki': 1, 'zephir': 0.5}}

personage={'ann':{'picachu':1,'sarventa':0.5,'ledibug':0.4,'busya':1,'nudavai':1,'hagivagi':0.9,'banana':1,
                  'shkila':0},
           'me': {'picachu': 0.8, 'sarventa': 0.4, 'ledibug': 1, 'busya': 1, 'nudavai': 0.6, 'hagivagi': 0.5,
                   'banana': 0.6,'shkila': 0.3}}

justi={'one': {'trud':0,'samouv':0,'spok':0,'lubozn':0,'kush':0,'dobr':0,'pisopt':1},
            'two':{'trud':1,'samouv':1,'spok':1,'lubozn':1,'kush':1,'dobr':1,'pisopt':1}}

from math import sqrt
# Возвращает оценку подобия person1 и person2 на основе расстояния
def sim_distance(prefs,person1,person2):
    # Получить список предметов, оцененных обоими
    si={}
    for item in prefs[person1]:
        if item in prefs[person2]:
            si[item]=1
    lensi=len(si)
    # Если нет ни одной общей оценки, вернуть 0
    if len(si)==0: return 0
    # Сложить квадраты разностей
    sum_of_squares=sum([(pow(prefs[person1][item]-prefs[person2][item],2))
    for item in prefs[person1] if item in prefs[person2]])
    return 1/(1+sum_of_squares)

def sim_my(prefs,pers1,pers2):
    si=0
    for item in prefs[pers1]:
        if item in prefs[pers2]:
            si+=1
    koef=1/si
    sum_of_squares = sum([sqrt(pow(prefs[pers1][item] - prefs[pers2][item],2))*koef
                          for item in prefs[pers1] if item in prefs[pers2]])
    return ((1 / (1 + sum_of_squares))-0.5)*2


# Возвращает коэффициент корреляции Пирсона между p1 и p2
def sim_pearson(prefs,p1,p2):
    # Получить список предметов, оцененных обоими
    si={}
    for item in prefs[p1]:
        if item in prefs[p2]: si[item]=1
        # Найти число элементов
    n=len(si)
    # Если нет ни одной общей оценки, вернуть 0
    if n==0: return 0
    # Вычислить сумму всех предпочтений
    sum1=sum([prefs[p1][it] for it in si])
    sum2=sum([prefs[p2][it] for it in si])
    # Вычислить сумму квадратов
    sum1Sq=sum([pow(prefs[p1][it],2) for it in si])
    sum2Sq=sum([pow(prefs[p2][it],2) for it in si])
    # Вычислить сумму произведений
    pSum=sum([prefs[p1][it]*prefs[p2][it] for it in si])
    # Вычислить коэффициент Пирсона
    num=pSum-(sum1*sum2/n)
    den=sqrt((sum1Sq-pow(sum1,2)/n)*(sum2Sq-pow(sum2,2)/n))
    if den==0: return 0
    r=num/den
    return r


# Возвращает список наилучших соответствий для человека из словаря prefs.
# Количество результатов в списке и функция подобия – необязательные
# параметры.
def topMatches(prefs,person,n=5,similarity=sim_my):
    scores=[(similarity(prefs,person,other),other) for other in prefs if other!=person]
    # Отсортировать список по убыванию оценок
    scores.sort( )
    scores.reverse( )
    return scores[0:n]


print(sim_my(justi,'one','two'))